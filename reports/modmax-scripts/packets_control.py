"""Control for packets.py: a SINGLE oscillating packet (no collision) must keep its energy.
Lax-Friedrichs at CFL 1 does (exact advection in the null phase); the MUSCL scheme of the report does not."""
import numpy as np, mm1d
from multiprocessing import Pool

def job(a):
    g, k, lam, sch, cfl, N, both = a
    L, T = 120.0, 50.0
    dz = L / N; z = (np.arange(N) + 0.5) * dz
    pr = np.exp(-((z - 35) / 3.0) ** 2) * np.sin(2 * np.pi * (z - 35) / lam)
    pl = both * np.exp(-((z - 85) / 3.0) ** 2) * np.sin(2 * np.pi * (z - 85) / lam)
    D, B = k * pr + k * pl, pr - pl
    e0 = mm1d.energy_density(D, B, g).sum() * dz
    dt = cfl * dz; n = int(round(T / dt)); dt = T / n
    for _ in range(n):
        D, B = (mm1d.step_lf(D, B, g, dz, dt) if sch == "lf" else mm1d.step_muscl(D, B, g, dz, dt))
    en = mm1d.energy_density(D, B, g)
    e1 = en.sum() * dz
    right = z > 60
    return 100 * (1 - e1 / e0), en[right].sum() * dz / e0, en[~right].sum() * dz / e0

if __name__ == "__main__":
    jobs = []
    for g in (0.3, 0.05):
        for k in (np.exp(g), 1.0):
            for lam in (4.0, 2.0):
                for sch, cfl, N in (("lf", 1.0, 12000), ("muscl", 0.4, 12000), ("muscl", 0.4, 24000)):
                    jobs.append((g, k, lam, sch, cfl, N, 0.0))
    with Pool(8) as p:
        res = p.map(job, jobs, chunksize=1)
    print("single oscillating packet (control): energy loss in %")
    for a, r in zip(jobs, res):
        print(f"gamma={a[0]:4.2f} kappa={a[1]:.4f} wavelength={a[2]} {a[3]:5s} N={a[5]:6d}: loss {r[0]:9.5f}")
