"""Collision of two OSCILLATING wave packets (Gaussian envelope of width 3 times a sine of wavelength lam).
The sign of E1*E2 alternates in space-time, so the overlap region alternates between the electric and
the magnetic phase and no choice of kappa makes the collision lossless.  LF at CFL 1 and MUSCL, refinement."""
import numpy as np, mm1d
from multiprocessing import Pool

def job(a):
    g, k, lam, sch, cfl, N = a
    L, T = 120.0, 50.0
    dz = L / N; z = (np.arange(N) + 0.5) * dz
    pr = np.exp(-((z - 35) / 3.0) ** 2) * np.sin(2 * np.pi * (z - 35) / lam)
    pl = np.exp(-((z - 85) / 3.0) ** 2) * np.sin(2 * np.pi * (z - 85) / lam)
    D, B = k * pr + k * pl, pr - pl
    e0 = mm1d.energy_density(D, B, g).sum() * dz
    dt = cfl * dz; n = int(round(T / dt)); dt = T / n
    for _ in range(n):
        D, B = (mm1d.step_lf(D, B, g, dz, dt) if sch == "lf" else mm1d.step_muscl(D, B, g, dz, dt))
    e1 = mm1d.energy_density(D, B, g).sum() * dz
    return 100 * (1 - e1 / e0)

if __name__ == "__main__":
    jobs, meta = [], []
    for g in (0.3, 0.05):
        eg = np.exp(g)
        for lab, k in (("kappa=e^g (published plane waves)", eg), ("kappa=1", 1.0), ("kappa=e^-g", 1 / eg)):
            for lam in (4.0, 2.0):
                for sch, cfl, N in (("lf", 1.0, 12000), ("lf", 1.0, 48000), ("muscl", 0.4, 12000)):
                    jobs.append((g, k, lam, sch, cfl, N)); meta.append((g, lab, lam, sch, N))
    with Pool(8) as p:
        res = p.map(job, jobs, chunksize=1)
    print("oscillating packets, both with the same kappa; energy loss in % (Lax/viscous dynamics)")
    for i in range(0, len(res), 3):
        g, lab, lam, _, _ = meta[i]
        print(f"gamma={g:4.2f} {lab:34s} wavelength {lam}: LF(CFL1) N=12000 {res[i]:8.4f}  N=48000 {res[i+1]:8.4f} | MUSCL N=12000 {res[i+2]:8.4f}")
