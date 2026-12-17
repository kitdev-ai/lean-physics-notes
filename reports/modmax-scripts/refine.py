"""Mesh refinement of the four collision cases (gamma = 0.3 and 0.05) with independent schemes.
Writes one JSON line per run to the file given as argv[1] (default: refine.jsonl in the system temp
directory, so that no data file lands next to the scripts).  make_tables.py turns it into markdown.
The full plan takes about 75 minutes on 20 cores; the two largest grids dominate.

  muscl : minmod MUSCL + Rusanov + Heun, CFL 0.4        (the scheme of the original report)
  lf    : first-order Rusanov/Lax-Friedrichs, CFL 0.45  (much more diffusive)
  lf1   : Lax-Friedrichs at CFL 1 = staggered Godunov   (exact inside each linear phase)
  lw    : Richtmyer Lax-Wendroff, CFL 0.8               (no explicit viscosity; dispersive)
"""
import sys, os, json, time, tempfile
import numpy as np
from multiprocessing import Pool
import mm1d


def cases(g):
    eg = np.exp(g)
    return (("same,k=1", 1.0, 1.0, 1), ("opp,k=e^g", eg, eg, -1),
            ("same,k=e^g", eg, eg, 1), ("opp,k=e^-g", 1 / eg, 1 / eg, -1))


def job(args):
    g, lab, kr, kl, sl, scheme, cfl, N = args
    t0 = time.time()
    sch = "lf" if scheme == "lf1" else scheme
    res = mm1d.run(g, kr, kl, sl, N=N, scheme=sch, cfl=cfl)
    d = mm1d.diagnostics(res, g)
    ex = mm1d.exact_collision(g, kr, kl, sl, z=res["z"])
    num = (np.abs(res["D"] - ex["D"]).sum() + np.abs(res["B"] - ex["B"]).sum())
    den = (np.abs(ex["D"]).sum() + np.abs(ex["B"]).sum())
    out = dict(g=g, case=lab, scheme=scheme, cfl=cfl, N=N, loss_pct=d["loss_pct"], exact_loss_pct=ex["loss_pct"],
               kappa_left=d["kappa_left"], kappa_right=d["kappa_right"], peakB_right=d["peakB_right"],
               L1_rel=num / den, dD=d["Dint1"] - d["Dint0"], dB=d["Bint1"] - d["Bint0"],
               P0=d["P0"], P1=d["P1"], Emax_over_E0=d["Emax"] / d["E0"], secs=time.time() - t0)
    return out


if __name__ == "__main__":
    outfile = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), "refine.jsonl")
    quick = len(sys.argv) > 2 and sys.argv[2] == "quick"
    plan = {"muscl": (0.4, [3000, 6000, 12000, 24000, 48000, 96000]),
            "lf": (0.45, [6000, 12000, 24000, 48000, 96000]),
            "lf1": (1.0, [3000, 6000, 12000, 24000, 48000, 96000, 192000]),
            "lw": (0.8, [3000, 6000, 12000, 24000, 48000])}
    if quick:
        plan = {k: (v[0], v[1][:2]) for k, v in plan.items()}
    jobs = []
    for g in (0.3, 0.05):
        for lab, kr, kl, sl in cases(g):
            for scheme, (cfl, Ns) in plan.items():
                for N in Ns:
                    if lab in ("same,k=e^g", "opp,k=e^-g") and N > 48000:
                        continue          # matched (lossless) controls: no need for the biggest grids
                    jobs.append((g, lab, kr, kl, sl, scheme, cfl, N))
    jobs.sort(key=lambda a: -a[-1] ** 2 * (4 if a[5] == "muscl" else 1) / a[6])
    with Pool(int(os.environ.get("NPROC", "26"))) as pool, open(outfile, "a") as f:
        for r in pool.imap_unordered(job, jobs, chunksize=1):
            f.write(json.dumps(r) + "\n")
            f.flush()
