"""Is the open null region (e^-g < |D|/|B| < e^g, i.e. s < p cosh g) ever ENTERED when the initial data
lie in the 'convex domain' of the published Hamiltonian (electric phase I, magnetic phase II, or the
band edges = published plane waves)?

Random piecewise-constant data with all states in I u II u edges, evolved with Lax-Friedrichs at CFL 1
(= vanishing-viscosity / Lax dynamics).  We measure the LENGTH of the set of cells strictly inside the
null region.  A genuine null plateau has N-independent length; a numerical shock layer has length ~ 1/N.
"""
import numpy as np, mm1d
from multiprocessing import Pool

L, T = 20.0, 8.0

def rand_state(rng, g):
    """random state in the closed convex domain; 25% exactly on a band edge"""
    eg = np.exp(g)
    r = rng.uniform(0.2, 2.0)
    t = rng.integers(4)
    q = rng.uniform(0, 1)
    if t == 0:   k = eg * (1 + 3 * q * q)            # phase I
    elif t == 1: k = (1 - q * q) / eg                # phase II (k may be 0)
    elif t == 2: k = eg                              # electric band edge
    else:        k = 1 / eg                          # magnetic band edge
    a = np.arctan(k)
    D, B = r * np.sin(a), r * np.cos(a)
    return rng.choice([-1, 1]) * D, rng.choice([-1, 1]) * B

def null_length(D, B, g, dz, tol=1e-6):
    eg = np.exp(g)
    aD, aB = np.abs(D), np.abs(B)
    inside = (aD < eg * aB * (1 - tol)) & (aD > aB / eg * (1 + tol)) & (aD * aB > 1e-12)
    return inside.sum() * dz

def job(a):
    g, seed, nstates, N = a
    rng = np.random.default_rng(seed)
    states = [rand_state(rng, g) for _ in range(nstates)]
    dz = L / N
    z = -L / 2 + (np.arange(N) + 0.5) * dz
    edges = np.linspace(-1.0, 1.0, nstates + 1)[1:-1] if nstates > 2 else np.array([0.0])
    idx = np.searchsorted(edges, z)
    D = np.array([s[0] for s in states])[idx].astype(float)
    B = np.array([s[1] for s in states])[idx].astype(float)
    worst = 0.0
    n = int(round(T / dz))
    for i in range(n):
        D, B = mm1d.step_lf(D, B, g, dz, dz)
        if i % max(1, n // 40) == 0 or i == n - 1:
            worst = max(worst, null_length(D, B, g, dz))
    return worst

if __name__ == "__main__":
    for g in (0.3, 1.0):
        for nstates, nseeds in ((2, 300), (8, 100)):
            out = {}
            for N in (1000, 4000, 16000):
                with Pool(12) as p:
                    out[N] = np.array(p.map(job, [(g, 1000 + s, nstates, N) for s in range(nseeds)], chunksize=4))
            print(f"gamma={g}  {nstates}-state random data in the convex domain, {nseeds} samples: "
                  "max over samples and time of the null-interior length (in units of dz)")
            for N in out:
                print(f"   N={N:6d}: max length {out[N].max():.5f} = {out[N].max() * N / L:7.1f} cells ; mean {out[N].mean():.5f} = {out[N].mean() * N / L:6.2f} cells")
