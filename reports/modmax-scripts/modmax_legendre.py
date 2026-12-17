import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def L(E,B,g):
    S=(E@E-B@B)/2; P=E@B
    return np.cosh(g)*S+np.sinh(g)*np.sqrt(S*S+P*P)
def Hconj(D,B,g):
    # sup_E (D.E - L): L is convex in E for g>0, so maximise with several starts
    best=-np.inf
    for s in range(12):
        x0=rng.normal(size=3)*np.linalg.norm(B)*(0.5+s/4)
        r=minimize(lambda E:-(D@E-L(E,B,g)),x0,method='Nelder-Mead',options=dict(xatol=1e-11,fatol=1e-13,maxiter=20000,maxfev=20000))
        best=max(best,-r.fun)
    return best
def Hformula(D,B,g):
    s=(D@D+B@B)/2; p=np.linalg.norm(np.cross(D,B))
    if s<=np.cosh(g)*p: return p,'null phase  H=|DxB|'
    return np.cosh(g)*s-np.sinh(g)*np.sqrt(s*s-p*p),'ModMax branch     '
g=0.4; worst=0; nn=0
for i in range(40):
    B=rng.normal(size=3); 
    if i%2==0:   # force samples near/inside the gap: D ~ perpendicular to B with |D|~|B|
        n=np.cross(B,rng.normal(size=3)); n/=np.linalg.norm(n)
        D=np.linalg.norm(B)*n*np.exp(rng.uniform(-1.3*g,1.3*g))+0.15*rng.normal(size=3)*np.linalg.norm(B)*rng.uniform(0,1)
    else: D=rng.normal(size=3)
    hn=Hconj(D,B,g); hf,lab=Hformula(D,B,g); nn+= lab.startswith('null')
    worst=max(worst,abs(hn-hf)/max(1,abs(hf)))
    if i<8: print(f"  {lab}: numeric sup = {hn:.8f}  formula = {hf:.8f}")
print(f"gamma={g}: 40 random (D,B), {nn} in null phase; max relative mismatch = {worst:.2e}")
