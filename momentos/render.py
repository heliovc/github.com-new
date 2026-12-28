"""Série "Na Pele da História" — usa o motor do canal5 SEM alterá-lo. As cenas desta série ficam em momentos/cenas/.

Uso (na raiz do repositório), mesmas opções do motor:
  python3 -I momentos/render.py momentos/m01-laika --cover | --sheet | --stills 0,12.5 | (sem opção = render completo)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "canal5", "pipeline"))
import scenes
_c = os.path.join(HERE, "cenas")
if _c not in scenes.__path__: scenes.__path__.insert(0, _c)   # também vale nos processos filhos (spawn reimporta este arquivo)
import engine

if __name__ == "__main__":
    engine.main()
