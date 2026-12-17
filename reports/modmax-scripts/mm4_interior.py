"""4-component collisions of INTERIOR null pulses (e^-g < kappa < e^g) that are not related by the
duality symmetry (kappa != 1 or kappa_r != kappa_l), at several relative polarisation angles.
Question: does the loss of interior-kappa pulses survive in the 4-component system and converge?
(For band-edge pulses it does not: see mm4.py / mm4_riemann.py.)  Lax-Friedrichs at CFL 1."""
import numpy as np, mm4
from multiprocessing import Pool

def job(a):
    g, kr, kl, al, N = a
    r = mm4.run(g, kr, kl, al * np.pi, N=N, scheme="lf1")
    return r["loss"], r["kappa_right"]

if __name__ == "__main__":
    g = 0.3
    sets = [(1.2, 1.2), (1.0, 1.2), (0.9, 1.3)]
    alphas = [0.0, 0.3, 0.5, 0.8, 1.0]
    Ns = (6000, 24000, 96000)
    jobs = [(g, kr, kl, al, N) for kr, kl in sets for al in alphas for N in Ns]
    with Pool(15) as p:
        res = p.map(job, jobs, chunksize=1)
    print(f"gamma={g}, band = ({np.exp(-g):.4f}, {np.exp(g):.4f}); loss % with LF(CFL1) at N = {Ns}")
    i = 0
    for kr, kl in sets:
        for al in alphas:
            print(f"kappa_r={kr} kappa_l={kl} alpha/pi={al:.1f}: " + "  ".join(f"{res[i + j][0]:8.4f}" for j in range(len(Ns))) + f"   kappa_out(right)={res[i + len(Ns) - 1][1]:.4f}")
            i += len(Ns)
