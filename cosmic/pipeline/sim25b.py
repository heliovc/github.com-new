import math
G=6.674e-20; Me=5.972e24
mu=G*Me*(0.02028+0.0123); Om=2*math.pi/(365.25*86400)
def run(r0, ph, years=5, dt=300.0):
    c,s_=math.cos(ph),math.sin(ph); v=math.sqrt(mu/r0)
    x,y=r0*c,r0*s_; vx,vy=-v*s_+Om*y, v*c-Om*x
    s=(x,y,vx,vy)
    def f(s):
        x,y,vx,vy=s; r3=(x*x+y*y)**1.5
        return (vx,vy,2*Om*vy+3*Om*Om*x-mu*x/r3,-2*Om*vx-mu*y/r3)
    t=0
    while t<years*365.25*86400:
        k1=f(s);k2=f(tuple(s[i]+dt/2*k1[i] for i in range(4)));k3=f(tuple(s[i]+dt/2*k2[i] for i in range(4)));k4=f(tuple(s[i]+dt*k3[i] for i in range(4)))
        s=tuple(s[i]+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in range(4)); t+=dt
        r=math.hypot(s[0],s[1])
        if r<3475: return "crash", round(t/86400)
        if r>1.5e6: return "escape", round(t/86400)
    return "bound", None
for k in range(8):
    print(k*45, run(384400, math.radians(k*45)))
