"""Canal 5 — longo COMPILAÇÃO de domingo (plano.md seção 14): junta os Shorts da semana num vídeo 16:9 (1920x1080).

O que entra de NOVO (para não ser "conteúdo reutilizado"):
  - abertura de 15–20 s narrada (fato mais forte da semana + "hoje você vai ser N bichos"), com as capas passando;
  - ponte narrada de 5–10 s antes de cada Short (mesma voz), ligando um bicho ao próximo, com a capa do próximo;
  - final com o ranking da semana (top 3 com as capas) + pergunta para comentários (sem despedida).
Cada Short entra inteiro no centro (608x1080), com painéis da marca nas laterais (fundo teal/azul do canal): à esquerda
"NA PELE DE", número do capítulo e nome do animal; à direita "E SE VOCÊ FOSSE…" e o HUD de escala do Short. Sem faixas
pretas.

Uso (de qualquer pasta):
  python3 -I canal5/pipeline/compilacao.py canal5/longo-AAAAMMDD            render completo
  python3 -I canal5/pipeline/compilacao.py canal5/longo-AAAAMMDD --sheet    só a voz + quadros de revisão em .cache/

comp.json (na pasta do longo):
  key, tts {engine: "edge", voice, rate}, music {bpm, root, prog, seed, inst, density},
  intro: {text: ["frase", ...]}            (*palavra* = destaque amarelo na legenda)
  items: [{dir: "d07b-mariposa", name: "MARIPOSA", chapter: "Mariposa na lâmpada", bridge: ["frase", ...]}]
         (na ordem do vídeo; o 1º deve ser o Short com maior "continaram assistindo")
  outro: {ranking: [{dir, line}] (3º, 2º, 1º), text: ["frase", ...]}
  publish: {title, description (com {CAPITULOS}), tags, publish_at, pinned_comment, channel_id, thumbnail?: true}
Saída: video.mp4 (ou video.part00… se passar de ~95 MB), publish.draft.json ("kind": "long", capítulos mm:ss),
legendas.srt (só das partes narradas novas), timeline.json.
"""
import os, sys, json, re, subprocess, argparse, time, math

os.environ["CANAL5_LONG"] = "1"  # art.py/engine em 1920x1080
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import art as A
import audio as AU
import engine as E

W, H, FPS, SR = 1920, 1080, 30, AU.SR
TEAL0 = (10, 92, 110); TEAL1 = (8, 40, 70); YEL = A.YELLOW
VW, VH, VX = 608, 1080, (1920 - 608) // 2
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "4M", "-bufsize", "8M", "-pix_fmt", "yuv420p",
       "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-ar", str(SR), "-ac", "2"]


def ff(args):
    r = subprocess.run([E.ffmpeg_bin(), "-y", "-loglevel", "error"] + args, capture_output=True, text=True)
    if r.returncode != 0: raise RuntimeError("ffmpeg: " + r.stderr[-800:])


def probe_dur(path):
    r = subprocess.run([E.ffmpeg_bin(), "-i", path], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


# ------------------------------------------------------------------ narração (mesma voz dos Shorts)
def narrate(sentences, tts, cache, gap=0.28, lead=0.35):
    """sintetiza frase a frase; devolve (áudio, palavras [{w, t0, t1, key}])"""
    parts, words, t = [np.zeros(int(lead * SR), np.float32)], [], lead
    for s in sentences:
        clean = s.replace("*", "")
        a, wb = E.synth_edge(clean, tts.get("voice", "pt-BR-ThalitaMultilingualNeural"), tts.get("rate", "+0%"), cache)
        i0, i1 = E.trim_idx(a)
        a = a[i0:i1]; off = i0 / SR
        toks = s.split()
        k = 0
        for (o, d, txt) in (wb or []):
            n = max(1, len(txt.split()))
            grp = toks[k:k + n]; k += n
            for j, tk in enumerate(grp):
                dd = d / len(grp)
                words.append(dict(w=tk.replace("*", ""), key="*" in tk, t0=t + o - off + j * dd, t1=t + o - off + (j + 1) * dd))
        for tk in toks[k:]:  # sobras (raro): encaixa no fim
            words.append(dict(w=tk.replace("*", ""), key="*" in tk, t0=t + len(a) / SR - 0.2, t1=t + len(a) / SR))
        parts.append(a.astype(np.float32)); parts.append(np.zeros(int(gap * SR), np.float32))
        t += len(a) / SR + gap
    return np.concatenate(parts), words


def chunks(words):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        L = sum(len(words[j]["w"]) for j in cur)
        if re.search(r"[,.;:!?…]$", w["w"]) or len(cur) == 3 or L >= 14 or i == len(words) - 1:
            out.append(cur); cur = []
    res = []
    for k, g in enumerate(out):
        t0 = words[g[0]]["t0"]
        t1 = words[out[k + 1][0]]["t0"] if k + 1 < len(out) else words[g[-1]]["t1"] + 0.5
        res.append(dict(ix=g, t0=t0, t1=min(t1, words[g[-1]]["t1"] + 0.45)))
    return res


def draw_caption(img, words, chs, t, y=990, base=74):
    ch = next((c for c in chs if c["t0"] - 0.03 <= t < c["t1"]), None)
    if ch is None: return
    parts = []
    for i in ch["ix"]:
        w = words[i]
        if not (w["t0"] <= t + 0.03 or i == ch["ix"][0]): continue
        num = bool(re.search(r"\d", w["w"]))
        size = int(base * 1.3) if num else base
        col = YEL if (w["key"] or num) else (255, 255, 255)
        parts.append((w, *E.word_img(E.cap_text(w["w"]), size, col)))
    sp = 22
    tot = sum(p[3] for p in parts) + sp * (len(parts) - 1)
    x = W / 2 - tot / 2
    for (w, im, by, wd) in parts:
        age = t - w["t0"]; s = 1 + 0.18 * max(0.0, 1 - age / 0.11)
        im2 = im if abs(s - 1) < 1e-3 else im.resize((int(im.width * s), int(im.height * s)), Image.BICUBIC)
        A.paste(img, im2, x + wd / 2 - (12 + (wd - 24) / 2) * s, y - by * s)
        x += wd + sp


# ------------------------------------------------------------------ peças visuais
_BG = {}


def brand_bg():
    if "bg" not in _BG:
        img = A.vgrad(W, H, [(0, TEAL0), (1, TEAL1)])
        ss = A.SS(W, H, s=1)
        for k in range(14):  # anéis suaves da marca
            ss.line(A.ell_pts(W / 2, H * 0.55, 200 + k * 90, 200 + k * 90, 0, 90), (255, 255, 255, 14), 3)
        img.alpha_composite(ss.get())
        _BG["bg"] = img
    return _BG["bg"].copy()


def cover_img(ep_dir, h):
    key = (ep_dir, h)
    if key not in _BG:
        p = os.path.join(ep_dir, "capa.jpg")
        im = Image.open(p).convert("RGBA") if os.path.exists(p) else Image.new("RGBA", (1080, 1920), (40, 40, 60, 255))
        im = im.resize((int(h * 9 / 16), h), Image.LANCZOS)
        fr = Image.new("RGBA", (im.width + 16, im.height + 16), (255, 255, 255, 255))
        fr.alpha_composite(im, (8, 8))
        _BG[key] = fr
    return _BG[key]


def panel_png(path, n, name, hud, accent, total):
    """fundo 16:9 do capítulo: painéis da marca dos dois lados do Short"""
    img = brand_bg()
    ss = A.SS(W, H, s=2)
    # moldura do vídeo
    ss.rrect(VX - 14, -10, VX + VW + 14, H + 10, 10, fill=(255, 255, 255), ink=None)
    # esquerda: marca, capítulo, animal
    lx = VX / 2
    ss.text((lx, 120), "NA PELE DE", 54, "mont-Black", fill=(255, 255, 255))
    ss.rrect(lx - 170, 260, lx + 170, 330, 20, fill=(*accent, 255), ink=A.INK, w=5)
    ss.text((lx, 295), f"CAPÍTULO {n}/{total}", 40, "mont-Black", fill=(255, 255, 255))
    f = 120 if len(name) <= 8 else 96 if len(name) <= 11 else 78
    ss.text((lx, 470), name, f, "anton", fill=YEL, stroke=8)
    # bolinhas de progresso
    for k in range(total):
        cx = lx - (total - 1) * 22 + k * 44
        ss.circle(cx, 640, 12 if k + 1 == n else 9, fill=(255, 255, 255) if k + 1 <= n else (255, 255, 255, 80))
    ss.text((lx, 980), "#esevocefosse", 40, "mont-ExtraBold", fill=(255, 255, 255, 200))
    # direita: série + HUD de escala
    rx = VX + VW + (W - VX - VW) / 2
    ss.rrect(rx - 280, 90, rx + 280, 170, 18, fill=YEL, ink=A.INK, w=6)
    ss.text((rx, 130), "E SE VOCÊ FOSSE…", 46, "mont-Black", fill=(0, 0, 0))
    lines = [l.strip() for l in (hud or "").split("·") if l.strip()]
    y = 330
    for l in lines:
        if ":" in l:
            a, b = l.split(":", 1)
            ss.text((rx, y), a.strip(), 40, "mont-ExtraBold", fill=(255, 255, 255, 220))
            ss.text((rx, y + 80), b.strip(), 84, "anton", fill=(255, 255, 255), stroke=6)
            y += 230
        else:
            ss.text((rx, y), l, 60, "anton", fill=(255, 255, 255), stroke=6); y += 120
    # régua de escala
    ss.line([(rx - 220, 880), (rx + 220, 880)], (255, 255, 255, 200), 5)
    for k in range(9):
        x = rx - 220 + k * 55
        ss.line([(x, 880), (x, 860 if k % 2 else 845)], (255, 255, 255, 200), 4)
    img.alpha_composite(ss.get())
    img.convert("RGB").save(path)


def card_frame(kind, t, dur, data, words, chs):
    img = brand_bg()
    if kind == "intro":
        covers = data["covers"]
        # duas fileiras de capas deslizando
        for row in range(2):
            hh = 430; wcov = int(hh * 9 / 16) + 16 + 30
            off = (t * (60 if row == 0 else -60)) % (wcov * len(covers))
            for k in range(len(covers) * 2 + 2):
                c = covers[(k + row * 3) % len(covers)]
                x = -wcov + k * wcov - off + (0 if row == 0 else -wcov * len(covers) + W)
                x = ((x + wcov) % (wcov * len(covers))) - wcov
                if -wcov < x < W:
                    A.paste(img, cover_img(c, hh), x, 40 + row * 470)
        img.alpha_composite(Image.new("RGBA", (W, H), (6, 30, 50, 140)))
        ss = A.SS(W, H, s=2)
        u = A.ease(A.clamp01(t / 0.6))
        ss.rrect(W / 2 - 520, 300, W / 2 + 520, 420, 24, fill=YEL, ink=A.INK, w=8)
        ss.text((W / 2, 360), "E SE VOCÊ FOSSE…", 84, "mont-Black", fill=(0, 0, 0))
        ss.text((W / 2, 560), data["headline"], int(150 * (0.85 + 0.15 * u)), "anton", fill=(255, 255, 255), stroke=10)
        img.alpha_composite(ss.get())
    elif kind == "bridge":
        # capa do próximo bicho entrando + capítulo
        c = cover_img(data["dir"], 860)
        u = A.ease(A.clamp01(t / 0.5))
        A.paste(img, c, int(A.lerp(-500, 330, u)), 60)
        ss = A.SS(W, H, s=2)
        rx = 1260
        ss.rrect(rx - 230, 230, rx + 230, 310, 20, fill=(*data["accent"], 255), ink=A.INK, w=6)
        ss.text((rx, 270), f"CAPÍTULO {data['n']}", 52, "mont-Black", fill=(255, 255, 255))
        f = 190 if len(data["name"]) <= 8 else 150 if len(data["name"]) <= 11 else 120
        ss.text((rx, 470), data["name"], int(f * (0.9 + 0.1 * u)), "anton", fill=YEL, stroke=10)
        ss.text((rx, 640), data.get("hud", ""), 44, "mont-ExtraBold", fill=(255, 255, 255))
        img.alpha_composite(ss.get())
    elif kind == "outro":
        rk = data["ranking"]
        ss = A.SS(W, H, s=2)
        ss.text((W / 2, 90), "O BICHO MAIS EXTREMO DA SEMANA", 70, "anton", fill=(255, 255, 255), stroke=8)
        img.alpha_composite(ss.get())
        for k, r in enumerate(rk):  # 3º, 2º, 1º aparecem quando a narração chega neles
            ta = r.get("t", 0.0)
            v = A.ease(A.clamp01((t - ta) / 0.4))
            if v <= 0: continue
            place = len(rk) - k  # 3, 2, 1
            x = [1440, 360, 900][k] if len(rk) == 3 else 300 + k * 500
            hh = 600 if place == 1 else 500
            c = cover_img(r["dir"], hh)
            y = 170 + (0 if place == 1 else 80) + int(40 * (1 - v))
            A.paste(img, c, x - c.width / 2, y, alpha=v)
            ss = A.SS(W, H, s=2)
            ss.circle(x - c.width / 2 + 10, y + 10, 62, fill=YEL if place == 1 else (230, 230, 240), ink=A.INK, w=6)
            ss.text((x - c.width / 2 + 10, y + 12), f"{place}º", 60, "anton", fill=(0, 0, 0))
            img.alpha_composite(ss.get())
    draw_caption(img, words, chs, t)
    return img.convert("RGB")


def render_card(path, kind, data, voice, words, total, music, seed):
    chs = chunks(words)
    mus = AU.music(total, **dict(music, seed=seed))
    events = [("whoosh", 0.0, -14.0, {"seed": seed})]
    au = AU.mix(voice, mus, events, total, None, -20.0)
    wav = path + ".wav"; sf.write(wav, au, SR)
    n = int(round(total * FPS))
    p = subprocess.Popen([E.ffmpeg_bin(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                          f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav, "-shortest"] + ENC + [path],
                         stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(card_frame(kind, i / FPS, total, data, words, chs).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode != 0: raise RuntimeError(f"ffmpeg falhou no card {path}")


def render_short(path, panel, src):
    ff(["-loop", "1", "-framerate", str(FPS), "-i", panel, "-i", src, "-filter_complex",
        f"[1:v]scale={VW}:{VH},setsar=1,fps={FPS}[v];[0:v][v]overlay={VX}:0:shortest=1,format=yuv420p[o];"
        f"[1:a]aresample={SR}[a]", "-map", "[o]", "-map", "[a]"] + ENC + [path])


# ------------------------------------------------------------------ principal
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep"); ap.add_argument("--sheet", action="store_true")
    a = ap.parse_args()
    ep = os.path.abspath(a.ep); root = os.path.dirname(ep)
    C = json.load(open(os.path.join(ep, "comp.json"), encoding="utf-8"))
    cache = os.path.join(ep, ".cache"); os.makedirs(cache, exist_ok=True)
    tts, music = C.get("tts", {}), C.get("music", {})
    items = C["items"]
    for it in items:
        it["path"] = os.path.join(root, it["dir"])
        S = json.load(open(os.path.join(it["path"], "script.json"), encoding="utf-8"))
        it["hud"] = S.get("hud", ""); it["accent"] = tuple(S.get("accent", (230, 60, 80)))
        it["src"] = os.path.join(it["path"], "video.mp4")
        if not os.path.exists(it["src"]): raise FileNotFoundError(it["src"])
    # vozes
    segs = []
    v, w = narrate(C["intro"]["text"], tts, cache)
    segs.append(dict(kind="intro", voice=v, words=w, data=dict(covers=[it["path"] for it in items],
                                                              headline=C["intro"].get("headline", f"{len(items)} BICHOS"))))
    for n, it in enumerate(items, 1):
        v, w = narrate(it["bridge"], tts, cache)
        segs.append(dict(kind="bridge", voice=v, words=w, data=dict(dir=it["path"], n=n, name=it["name"], hud=it["hud"],
                                                                    accent=it["accent"])))
        segs.append(dict(kind="short", item=it, n=n))
    v, w = narrate(C["outro"]["text"], tts, cache)
    rk = [dict(r, dir=os.path.join(root, r["dir"])) for r in C["outro"]["ranking"]]
    for r in rk:  # a capa aparece quando a narração fala a palavra-gatilho
        trig = r.get("at", "").lower()
        r["t"] = next((x["t0"] for x in w if trig and trig in x["w"].lower()), 0.0)
    segs.append(dict(kind="outro", voice=v, words=w, data=dict(ranking=rk)))
    # durações e capítulos
    t = 0.0; chap = []; srt = []
    for s in segs:
        if s["kind"] == "short":
            s["dur"] = probe_dur(s["item"]["src"])
        else:
            s["dur"] = len(s["voice"]) / SR + 0.5
            for x in s["words"]: srt.append((t + x["t0"], t + x["t1"], x["w"]))
        if s["kind"] == "intro": chap.append((0.0, "Abertura"))
        if s["kind"] == "bridge": chap.append((t, s["data"]["n"]))
        if s["kind"] == "outro": chap.append((t, "Ranking da semana"))
        s["t0"] = t; t += s["dur"]
    total = t
    lines = []
    for (tt, ttl) in chap:
        if isinstance(ttl, int): ttl = f"{ttl}. {items[ttl - 1]['chapter']}"
        ti = int(tt); lines.append(f"{ti // 60:02d}:{ti % 60:02d} {ttl}")
    print(f"[compilação] {len(items)} Shorts, {total / 60:.1f} min ({int(total) // 60}:{int(total) % 60:02d})")
    json.dump(dict(total=total, segments=[dict(kind=s["kind"], t0=s["t0"], dur=s["dur"],
                                               dir=(s.get("item") or {}).get("dir")) for s in segs], chapters=lines),
              open(os.path.join(ep, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if a.sheet:
        for k, s in enumerate(segs):
            if s["kind"] == "short":
                pp = os.path.join(cache, f"panel_{s['n']:02d}.png")
                panel_png(pp, s["n"], s["item"]["name"], s["item"]["hud"], s["item"]["accent"], len(items)); continue
            fr = card_frame(s["kind"], min(s["dur"] - 0.6, 3.0 if s["kind"] != "outro" else s["dur"] - 1),
                            s["dur"], s["data"], s["words"], chunks(s["words"]))
            fr.save(os.path.join(cache, f"card_{k:02d}_{s['kind']}.png"))
        print("\n".join(lines)); return
    # render das partes
    parts = []
    for k, s in enumerate(segs):
        out = os.path.join(cache, f"seg_{k:02d}.mp4")
        if s["kind"] == "short":
            pp = os.path.join(cache, f"panel_{s['n']:02d}.png")
            panel_png(pp, s["n"], s["item"]["name"], s["item"]["hud"], s["item"]["accent"], len(items))
            render_short(out, pp, s["item"]["src"])
        else:
            render_card(out, s["kind"], s["data"], s["voice"], s["words"], s["dur"], music, music.get("seed", 1) + k)
        parts.append(out); print(f"  parte {k + 1}/{len(segs)} ok", flush=True)
    lst = os.path.join(cache, "concat.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    ff(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", os.path.join(ep, "video.mp4")])
    # legendas das partes narradas
    def ts(x):
        ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    with open(os.path.join(ep, "legendas.srt"), "w", encoding="utf-8") as fh:
        for i, (a0, a1, wd) in enumerate(srt, 1): fh.write(f"{i}\n{ts(a0)} --> {ts(a1)}\n{wd}\n\n")
    video = E.split_parts(ep)
    pub = C["publish"]
    item = dict(key=C["key"], kind="long", video=video if len(video) > 1 else video[0], title=pub["title"],
                description=pub["description"].replace("{CAPITULOS}", "\n".join(lines)), tags=pub.get("tags", []),
                publish_at=pub.get("publish_at"), if_late="public_now", made_for_kids=False, altered_content=True,
                pinned_comment=pub.get("pinned_comment"))
    if pub.get("thumbnail"): item["thumbnail"] = "thumbnail.jpg"
    doc = dict(version=1, channel_id=pub["channel_id"],
               created_at=time.strftime("%Y-%m-%dT%H:%M:%S-03:00", time.gmtime(time.time() - 3 * 3600)), items=[item])
    json.dump(doc, open(os.path.join(ep, "publish.draft.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"[compilação] pronto: {ep} ({int(total) // 60}:{int(total) % 60:02d}, {video})")


if __name__ == "__main__":
    main()
