"""What happens if one uses the PUBLISHED ModMax Hamiltonian H = cosh(g) s - sinh(g) sqrt(s^2-p^2)
everywhere (i.e. also inside the region s < p cosh g where it is not convex), instead of its convex hull?
In the linear-polarisation sector this is  E = e^-g D, H = e^g B for |D|>|B| ;  E = e^g D, H = e^-g B for |D|<|B|
(flux discontinuous on |D| = |B|)."""
import numpy as np, mm1d

def EH_pub(D, B, g):
    eg = np.exp(g)
    I = np.abs(D) >= np.abs(B)
    return np.where(I, D / eg, D * eg), np.where(I, B * eg, B / eg)

def en_pub(D, B, g):
    eg = np.exp(g)
    I = np.abs(D) >= np.abs(B)
    return np.where(I, (D * D / eg + B * B * eg) / 2, (D * D * eg + B * B / eg) / 2)

if __name__ == "__main__":
    EH_conv, en_conv = mm1d.EH, mm1d.energy_density
    for g in (0.3, 0.05):
        eg = np.exp(g)
        for lab, kr, kl, sl in (("opp,k=e^g", eg, eg, -1), ("same,k=e^g", eg, eg, 1), ("same,k=e^-g", 1/eg, 1/eg, 1)):
            for sch, cfl in (("lf", 1.0), ("muscl", 0.4)):
                row = f"g={g:4.2f} {lab:12s} {sch:5s}"
                for N in (6000, 24000):
                    out = []
                    for name, (fEH, fen) in (("convex hull", (EH_conv, en_conv)), ("published", (EH_pub, en_pub))):
                        mm1d.EH, mm1d.energy_density = fEH, fen
                        r = mm1d.run(g, kr, kl, sl, N=N, scheme=sch, cfl=cfl)
                        e0 = fen(r["D0"], r["B0"], g).sum() * r["dz"]; e1 = fen(r["D"], r["B"], g).sum() * r["dz"]
                        aB = np.abs(r["B"]); m = aB > 0.05
                        out.append(f"{name}: loss {100*(1-e1/e0):8.4f}% kappa_out {np.median(np.abs(r['D'][m])/aB[m]):.4f}")
                    row += f" | N={N}: " + " ; ".join(out)
                print(row, flush=True)
    mm1d.EH, mm1d.energy_density = EH_conv, en_conv
