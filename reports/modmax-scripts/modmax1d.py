import numpy as np
# 1+1D ModMax, linear polarisation (D along x, B along y, propagation z), convexified Hamiltonian:
#   |D| >= e^g |B| : H = (e^-g D^2 + e^g B^2)/2      (electric phase I)
#   |D| <= e^-g|B| : H = (e^g D^2 + e^-g B^2)/2      (magnetic phase II)
#   otherwise      : H = |D||B|                      (null phase III)
# Field equations: dB/dt = -dE/dz, dD/dt = -dHm/dz with E = dH/dD, Hm = dH/dB.
def EH(D,B,g):
    aD,aB=np.abs(D),np.abs(B); eg=np.exp(g)
    I = aD>=eg*aB; II = aD<=aB/eg; III = ~(I|II)
    E = np.where(I, D/eg, np.where(II, D*eg, aB*np.sign(D)))
    Hm= np.where(I, B*eg, np.where(II, B/eg, aD*np.sign(B)))
    en= np.where(I,(D*D/eg+B*B*eg)/2, np.where(II,(D*D*eg+B*B/eg)/2, aD*aB))
    return E,Hm,en,I,II,III
def run(g, kr=1.0, kl=1.0, sl=1.0, N=6000, L=120.0, T=50.0, amp_l=1.0, bip=False):
    dz=L/N; z=(np.arange(N)+0.5)*dz; dt=0.45*dz
    pr=np.exp(-((z-35)/3.0)**2)
    if bip: pr=pr*np.sin(2*np.pi*(z-35)/4.0)
    pl=sl*amp_l*np.exp(-((z-85)/3.0)**2)
    D = kr*pr + kl*pl; B = pr - pl          # right-mover: D/B=kr ; left-mover: D/B=-kl
    def stats(D,B):
        E,Hm,en,*_=EH(D,B,g); left=z<60
        return en[left].sum()*dz, en[~left].sum()*dz, (E*B).sum()*dz
    s0=stats(D,B); nst=int(T/dt)
    for n in range(nst):
        E,Hm,en,*_=EH(D,B,g)
        # Rusanov flux, max speed 1, outflow boundaries
        def flux(U,F):
            Ul,Ur=U[:-1],U[1:]; Fl,Fr=F[:-1],F[1:]
            return 0.5*(Fl+Fr)-0.5*(Ur-Ul)
        FB=flux(B,E); FD=flux(D,Hm)
        B[1:-1]-=dt/dz*(FB[1:]-FB[:-1]); D[1:-1]-=dt/dz*(FD[1:]-FD[:-1])
    s1=stats(D,B)
    return z,D,B,s0,s1
for g in (0.0,0.3):
  for (kr,kl,sl,bip,lab) in ((1,1,1,False,"kappa=1 both, same sign"),
                         (np.exp(g),np.exp(g),1,False,"kappa=e^g both, same sign (predicted exact superposition)"),
                         (np.exp(g),np.exp(g),-1,False,"kappa=e^g both, opposite sign"),
                         (1,1,1,True,"bipolar right pulse, kappa=1")):
    z,D,B,s0,s1=run(g,kr,kl,sl,bip=bip)
    # after collision: right-mover now at z~85 (right half), left-mover at z~35 (left half)
    print(f"g={g:.1f} {lab:58s} E_left,E_right before=({s0[0]:.4f},{s0[1]:.4f}) after=({s1[0]:.4f},{s1[1]:.4f})  total {s0[0]+s0[1]:.4f}->{s1[0]+s1[1]:.4f}  momentum {s0[2]:.4f}->{s1[2]:.4f}")
