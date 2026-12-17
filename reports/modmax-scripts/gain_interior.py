"""Energy gain of the Lax solution also occurs for strictly INTERIOR null pulses (no band-edge state
involved): strong right-mover kappa_r meets weak left-mover kappa_l (amplitude a), same-sign E.
Closed form versus Lax-Friedrichs at CFL 1."""
import numpy as np, mm1d

if __name__ == "__main__":
    g = 0.3
    for kr, kl in ((0.80, 1.30), (0.90, 1.20), (1.00, 1.00)):
        amps = np.linspace(0.005, 1.0, 400)
        loss = np.array([mm1d.exact_collision(g, kr, kl, 1, amp_l=a)["loss_pct"] for a in amps])
        a = float(round(amps[loss.argmin()], 4))
        ex = mm1d.exact_collision(g, kr, kl, 1, amp_l=a)
        r = mm1d.run(g, kr, kl, 1, N=12000, scheme="lf", cfl=1.0, amp_l=a)
        d = mm1d.diagnostics(r, g)
        print(f"gamma={g} kappa_r={kr} kappa_l={kl} (band {np.exp(-g):.4f}..{np.exp(g):.4f}), weak amplitude a={a}: "
              f"closed form {ex['loss_pct']:+.4f}% | LF(CFL1, N=12000) {d['loss_pct']:+.4f}%   (negative = gain)")
