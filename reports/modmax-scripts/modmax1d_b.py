import numpy as np
def EH(D,B,g):
    aD,aB=np.abs(D),np.abs(B); eg=np.exp(g)
    I = aD>=eg*aB; II = aD<=aB/eg
    E = np.where(I, D/eg, np.where(II, D*eg, aB*np.sign(D)))
    Hm= np.where(I, B*eg, np.where(II, B/eg, aD*np.sign(B)))
    en= np.where(I,(D*D/eg+B*B*eg)/2, np.where(II,(D*D*eg+B*B/eg)/2, aD*aB))
    return E,Hm,en
def minmod(a,b): return np.where(a*b>0, np.where(np.abs(a)<np.abs(b),a,b), 0.0)
def rhs(D,B,g,dz):
    def rec(U):
        s=np.zeros_like(U); s[1:-1]=minmod(U[1:-1]-U[:-2],U[2:]-U[1:-1])
        return U[:-1]+0.5*s[:-1], U[1:]-0.5*s[1:]     # left/right states at interfaces
    Dl,Dr=rec(D); Bl,Br=rec(B)
    El,Hl,_=EH(Dl,Bl,g); Er,Hr,_=EH(Dr,Br,g)
    FB=0.5*(El+Er)-0.5*(Br-Bl); FD=0.5*(Hl+Hr)-0.5*(Dr-Dl)
    dB=np.zeros_like(B); dD=np.zeros_like(D)
    dB[1:-1]=-(FB[1:]-FB[:-1])/dz; dD[1:-1]=-(FD[1:]-FD[:-1])/dz
    return dD,dB
def run(g, kr, kl, sl, N=12000, L=120.0, T=50.0, bip=False):
    dz=L/N; z=(np.arange(N)+0.5)*dz; dt=0.4*dz
    pr=np.exp(-((z-35)/3.0)**2)
    if bip: pr=pr*np.sin(2*np.pi*(z-35)/6.0)
    pl=sl*np.exp(-((z-85)/3.0)**2)
    D = kr*pr + kl*pl; B = pr - pl
    def stats(D,B):
        E,Hm,en=EH(D,B,g); left=z<60
        kap = lambda m: np.abs(D[m]).sum()/max(np.abs(B[m]).sum(),1e-300)
        return en[left].sum()*dz, en[~left].sum()*dz, (E*B).sum()*dz, kap(left), kap(~left), np.abs(B[left]).max(), np.abs(B[~left]).max()
    s0=stats(D,B)
    for n in range(int(round(T/dt))):
        dD,dB=rhs(D,B,g,dz); D1=D+dt*dD; B1=B+dt*dB
        dD,dB=rhs(D1,B1,g,dz); D=0.5*(D+D1+dt*dD); B=0.5*(B+B1+dt*dB)
    return s0,stats(D,B)
print("columns: energy(left,right) before -> after | total loss % | kappa=<|D|>/<|B|> (left,right) after | peak |B| (left,right) after")
for g in (0.0,0.3,0.05):
  eg=np.exp(g)
  for (kr,kl,sl,bip,lab) in ((1,1,1,False,"k=1,  same sign"),
                         (eg,eg,1,False,"k=e^g, same sign  [predicted exact]"),
                         (1/eg,1/eg,-1,False,"k=e^-g, opposite sign [predicted exact]"),
                         (eg,eg,-1,False,"k=e^g, opposite sign"),
                         (1,1,1,True,"bipolar R pulse, k=1"),
                         (1,0,0,False,"single R pulse, k=1 (control)")):
    s0,s1=run(g,kr,kl,sl,bip=bip)
    loss=100*(1-(s1[0]+s1[1])/(s0[0]+s0[1]))
    print(f"g={g:4.2f} {lab:40s} ({s0[0]:.4f},{s0[1]:.4f})->({s1[0]:.4f},{s1[1]:.4f}) | loss {loss:6.3f}% | kappa ({s1[3]:.3f},{s1[4]:.3f}) | peak ({s1[5]:.4f},{s1[6]:.4f})")
