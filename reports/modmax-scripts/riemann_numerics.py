"""Which Riemann solution do the numerical regularisations select?
Step data at z=0, domain [-10,10], run to T=8.  We report the plateau state at z=0 and the positions
(= speeds * T) of the largest jumps, and compare with (a) the Lax two-shock solution and (b), for
band-edge data, the energy-momentum conserving solution of riemann.py."""
import numpy as np, mm1d, riemann
from multiprocessing import Pool

L, T = 20.0, 8.0

def evolve(args):
    g, UL, UR, scheme, N, extra = args
    dz = L / N
    z = -L / 2 + (np.arange(N) + 0.5) * dz
    if isinstance(extra, dict) and "init" in extra:           # start from a prescribed self-similar solution at t0
        D, B = extra["init"](z)
    else:
        D = np.where(z < 0, UL[0], UR[0]).astype(float)
        B = np.where(z < 0, UL[1], UR[1]).astype(float)
    if scheme == "lf1":
        dt = dz; step = lambda D, B: mm1d.step_lf(D, B, g, dz, dt)
    elif scheme == "muscl":
        dt = 0.4 * dz; step = lambda D, B: mm1d.step_muscl(D, B, g, dz, dt)
    elif scheme == "lw":
        dt = 0.8 * dz; step = lambda D, B: mm1d.step_lw(D, B, g, dz, dt)
    elif scheme == "visc":
        eps, V = extra["eps"], np.array(extra["V"], float)
        dt = min(0.4 * dz, 0.2 * dz * dz / (eps * abs(np.linalg.eigvals(V)).max()))
        step = lambda D, B: mm1d.step_visc(D, B, g, dz, dt, eps, V)
    Tend = extra.get("T", T) if isinstance(extra, dict) else T
    n = int(round(Tend / dt))
    for _ in range(n):
        D, B = step(D, B)
    return z, D, B

def describe(z, D, B, g, Tend=T):
    j0 = np.argmin(np.abs(z))
    mid = (D[j0 - 5:j0 + 5].mean(), B[j0 - 5:j0 + 5].mean())
    # jump locations: centroids of |dU| clusters on the left half
    w = np.abs(np.diff(D)) + np.abs(np.diff(B))
    zc = 0.5 * (z[1:] + z[:-1])
    left = zc < -1e-9
    out = []
    ww = w * left
    tot = ww.sum()
    # split the left half into clusters separated by quiet gaps
    idx = np.where(ww > 1e-4 * ww.max())[0]
    if len(idx):
        groups = np.split(idx, np.where(np.diff(idx) > max(5, len(z) // 400))[0] + 1)
        for gr in groups:
            if ww[gr].sum() > 0.01 * tot:
                out.append((float((zc[gr] * ww[gr]).sum() / ww[gr].sum() / Tend), float(ww[gr].sum())))
    return mid, out

if __name__ == "__main__":
    g = 0.3; eg = np.exp(g)
    probs = {"same sign, kappa=1": (np.array([1.0, 1.0]), np.array([1.0, -1.0]), 1, 1.0, 1.0),
             "opposite sign, kappa=e^g (band edge)": (np.array([eg, 1.0]), np.array([-eg, 1.0]), -1, eg, eg),
             "asymmetric: e^-g (b=1) vs e^g (a=0.1), same sign": (np.array([1 / eg, 1.0]), np.array([0.1 * eg, -0.1]), 1, 1 / eg, eg)}
    runs = [("lf1", 8000, {}), ("lf1", 32000, {}), ("muscl", 8000, {}), ("lw", 8000, {}), ("lw", 32000, {}),
            ("visc", 8000, dict(eps=0.02, V=[[1, 0], [0, 1]])), ("visc", 8000, dict(eps=0.02, V=[[1, 0], [0, 0.1]])),
            ("visc", 8000, dict(eps=0.02, V=[[0.1, 0], [0, 1]])), ("visc", 8000, dict(eps=0.02, V=[[1, 0.6], [0.6, 1]])),
            ("visc", 16000, dict(eps=0.01, V=[[1, 0], [0, 0.1]])), ("visc", 16000, dict(eps=0.01, V=[[0.1, 0], [0, 1]]))]
    jobs, meta = [], []
    for name, (UL, UR, sl, kr, kl) in probs.items():
        for sch, N, ex in runs:
            jobs.append((g, UL, UR, sch, N, ex)); meta.append((name, sch, N, ex))
    with Pool(11) as p:
        res = p.map(evolve, jobs)
    cur = None
    for (name, sch, N, ex), (z, D, B) in zip(meta, res):
        if name != cur:
            cur = name
            UL, UR, sl, kr, kl = probs[name]
            amp_b, amp_a = UL[1], abs(UR[1])
            lx = riemann.lax_collision(g, kr, kl, sl, amp_b, amp_a)
            UMl = lx["UM"] if lx["UM"] is not None else lx["UM_from_right"]
            print(f"\n=== {name}:  Lax solution: s1={lx['s1']:+.5f}, s2={lx['s2']:+.5f}, middle state (D,B)=({UMl[0]:.5f},{UMl[1]:.5f})")
            if "band edge" in name:
                print(f"    conserving solution: contact at -1, phase boundary at {-np.exp(-g):+.5f}, X=({2*eg:.5f},0), middle state (0,{2*eg:.5f})")
        mid, jumps = describe(z, D, B, g)
        tag = sch + (f"[eps={ex['eps']},V={ex['V']}]" if ex else "")
        print(f"   {tag:44s} N={N:6d}: state at z=0 ({mid[0]:+.5f},{mid[1]:+.5f}); left-half jumps (speed, size): " + ", ".join(f"({s:+.4f},{a:.3f})" for s, a in jumps))

    # ---- is the energy-momentum conserving solution stable under a dissipative scheme?
    UL, UR = np.array([eg, 1.0]), np.array([-eg, 1.0])
    t0 = 2.0
    def init(z, t0=t0):
        xi = z / t0
        sb = np.exp(-g)
        D = np.where(xi < -1, eg, np.where(xi < -sb, 2 * eg, np.where(xi < sb, 0.0, np.where(xi < 1, -2 * eg, -eg))))
        B = np.where(xi < -1, 1.0, np.where(xi < -sb, 0.0, np.where(xi < sb, 2 * eg, np.where(xi < 1, 0.0, 1.0))))
        return D, B
    print("\n=== stability of the energy-momentum conserving solution (band-edge, opposite sign): start from it at t0=2, evolve 6 more")
    for sch, N in (("lf1", 8000), ("lf1", 32000), ("muscl", 8000)):
        z, D, B = evolve((g, UL, UR, sch, N, dict(init=init, T=6.0)))
        j0 = np.argmin(np.abs(z))
        # sample plateau values at a few rays xi = z/t (t = 8)
        vals = []
        for xi in (-0.95, -0.85, -0.65, -0.3, 0.0):
            j = np.argmin(np.abs(z - xi * 8.0)); vals.append(f"xi={xi:+.2f}:({D[j]:+.3f},{B[j]:+.3f})")
        print(f"   {sch:5s} N={N:6d}: " + "  ".join(vals))
    print("   conserving solution would read: xi=-0.95,-0.85:(+2.700,+0.000)  xi=-0.65,-0.3,0:(+0.000,+2.700);  Lax: xi<-0.549:(+1.350,+1.000), else (0,+2.822)")
