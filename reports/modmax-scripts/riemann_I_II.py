"""Riemann data with an electric-phase state on the left and a magnetic-phase state on the right
(this is what the interior of a collision of OSCILLATING wave trains looks like).
No solution made only of Lax shocks and contacts exists for generic data of this type; solutions with
an undercompressive I|II phase boundary form a one-parameter family.  Question: do different
viscosity matrices select the same member?"""
import numpy as np, mm1d, riemann
from riemann_numerics import evolve, L, T
from multiprocessing import Pool

def plateaus(z, D, B, g, T=T, tol=2e-3):
    """return list of (xi_from, xi_to, D, B, phase) for constant stretches"""
    xi = z / T
    out = []
    i = 0
    n = len(z)
    dU = np.abs(np.diff(D)) + np.abs(np.diff(B))
    flat = np.concatenate([[True], dU < tol * (np.abs(D).max() + np.abs(B).max()) * (z[1] - z[0]) / 0.0025 * 0.05 + 1e-7])
    while i < n:
        if not flat[i]:
            i += 1; continue
        j = i
        while j + 1 < n and flat[j + 1]:
            j += 1
        if xi[j] - xi[i] > 0.04:
            m = (i + j) // 2
            out.append((xi[i], xi[j], D[m], B[m], riemann.phase_of((D[m], B[m]), g)))
        i = j + 1
    return out

if __name__ == "__main__":
    g = 0.3
    cases = {"UL=(2,0.3) [I], UR=(0.3,2) [II]": (np.array([2.0, 0.3]), np.array([0.3, 2.0])),
             "UL=(2,-0.3) [I], UR=(0.3,2) [II]": (np.array([2.0, -0.3]), np.array([0.3, 2.0])),
             "UL=(0.3,2) [II], UR=(2,0.3) [I]": (np.array([0.3, 2.0]), np.array([2.0, 0.3]))}
    runs = [("lf1", 16000, {}), ("muscl", 8000, {}),
            ("visc", 16000, dict(eps=0.01, V=[[1, 0], [0, 1]])), ("visc", 16000, dict(eps=0.01, V=[[1, 0], [0, 0.05]])),
            ("visc", 16000, dict(eps=0.01, V=[[0.05, 0], [0, 1]])), ("lw", 16000, {})]
    jobs, meta = [], []
    for name, (UL, UR) in cases.items():
        for sch, N, ex in runs:
            jobs.append((g, UL, UR, sch, N, ex)); meta.append((name, sch, N, ex))
    with Pool(9) as p:
        res = p.map(evolve, jobs)
    cur = None
    for (name, sch, N, ex), (z, D, B) in zip(meta, res):
        if name != cur:
            cur = name; print("\n=== " + name)
        tag = sch + (f"[V=diag({ex['V'][0][0]},{ex['V'][1][1]})]" if ex else "")
        dz = z[1] - z[0]
        en = mm1d.energy_density(D, B, g).sum() * dz
        print(f" {tag:26s} total energy at T: {en:.5f}; plateaus (xi range: D, B, phase): " +
              " | ".join(f"[{a:+.3f},{b:+.3f}]: ({d:+.4f},{bb:+.4f}) {ph}" for a, b, d, bb, ph in plateaus(z, D, B, g)))
