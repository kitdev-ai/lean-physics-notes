"""Non-dissipative regularisation: Hamiltonian lattice (centred differences + RK4).
Total lattice energy is conserved; we ask how much of it is still in the coherent outgoing pulses
(fields box-filtered over a width 0.5, pulse width is 3) and how much sits in grid-scale oscillations."""
import sys, numpy as np, mm1d
from multiprocessing import Pool

def job(a):
    g, lab, kr, kl, sl, N = a
    r = mm1d.run(g, kr, kl, sl, N=N, scheme="cen", cfl=0.5)
    d = mm1d.diagnostics(r, g)
    Dc, Bc = mm1d.coarse(r["D"], r["dz"], 0.5), mm1d.coarse(r["B"], r["dz"], 0.5)
    D0c, B0c = mm1d.coarse(r["D0"], r["dz"], 0.5), mm1d.coarse(r["B0"], r["dz"], 0.5)
    Ecoh = mm1d.energy_density(Dc, Bc, g).sum() * r["dz"]
    Ecoh0 = mm1d.energy_density(D0c, B0c, g).sum() * r["dz"]
    tv = np.abs(np.diff(r["B"])).sum()
    return (g, lab, N, d["loss_pct"], 100 * (1 - Ecoh / Ecoh0), tv, mm1d.exact_collision(g, kr, kl, sl)["loss_pct"], np.abs(r["B"]).max(), d["Emax"]/d["E0"])

if __name__ == "__main__":
    jobs = []
    for g in (0.3, 0.05):
        eg = np.exp(g)
        for lab, kr, kl, sl in (("same,k=1", 1, 1, 1), ("opp,k=e^g", eg, eg, -1), ("same,k=e^g", eg, eg, 1)):
            for N in (3000, 6000, 12000, 24000):
                jobs.append((g, lab, kr, kl, sl, N))
    with Pool(10) as p:
        res = p.map(job, jobs)
    print("Hamiltonian lattice (centred + RK4, CFL 0.5).  'total' = change of lattice energy (should be ~0);")
    print("'coherent' = energy missing from the box-filtered (width 0.5) fields; Lax = closed-form viscous value")
    for g, lab, N, lt, lc, tv, ex, pk, em in res:
        print(f"g={g:4.2f} {lab:11s} N={N:6d} total loss {lt:9.5f}%  coherent loss {lc:8.4f}%  (Lax {ex:7.4f}%)  TV(B)={tv:9.2f} max|B|={pk:.3f} Emax/E0={em:.6f}")
