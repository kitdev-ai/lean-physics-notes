"""Energy is not monotone in the vanishing-viscosity (Lax) solution: a weak pulse on one band edge
meeting a strong pulse on the other band edge is swallowed and the total field energy INCREASES.
Closed form (mm1d.exact_collision) versus two dissipative schemes."""
import numpy as np, mm1d
from multiprocessing import Pool

def job(a):
    g, kr, kl, sl, amp, sch, cfl, N = a
    r = mm1d.run(g, kr, kl, sl, N=N, scheme=sch, cfl=cfl, amp_l=amp)
    d = mm1d.diagnostics(r, g)
    return d["loss_pct"], d["E1_left"], d["kappa_right"]

if __name__ == "__main__":
    rows = []
    for g in (0.05, 0.3, 1.0):
        eg = np.exp(g)
        # scan the weak amplitude for the largest gain according to the closed form
        amps = np.linspace(0.005, 1.0, 400)
        loss = np.array([mm1d.exact_collision(g, 1 / eg, eg, 1, amp_l=a)["loss_pct"] for a in amps])
        abest = amps[loss.argmin()]
        for amp in sorted({round(abest, 4), 0.1, 1.0}):
            rows.append((g, 1 / eg, eg, 1, amp))
    jobs = []
    for g, kr, kl, sl, amp in rows:
        jobs += [(g, kr, kl, sl, amp, "lf", 1.0, 24000), (g, kr, kl, sl, amp, "muscl", 0.4, 12000)]
    with Pool(9) as p:
        res = p.map(job, jobs)
    print("strong right-mover kappa=e^-g (amplitude 1) meets weak left-mover kappa=e^g (amplitude a), same-sign E, Gaussian pulses of equal width")
    print("negative loss = net energy GAIN.  E_left = energy of the surviving left-mover after the collision")
    for i, (g, kr, kl, sl, amp) in enumerate(rows):
        ex = mm1d.exact_collision(g, kr, kl, sl, amp_l=amp)
        (l1, el1, k1), (l2, el2, k2) = res[2 * i], res[2 * i + 1]
        print(f"gamma={g:4.2f} a={amp:6.4f}: closed form {ex['loss_pct']:+9.4f}% | LF(CFL1,N=24000) {l1:+9.4f}% (E_left={el1:.5f}) | MUSCL(N=12000) {l2:+9.4f}% (E_left={el2:.5f}) | closed-form E_left={ex['detail']['left']['E_out']:.5f}")
