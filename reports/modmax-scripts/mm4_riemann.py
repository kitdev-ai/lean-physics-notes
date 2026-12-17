"""4-component Riemann problem for two band-edge (published) plane-wave states with relative polarisation
angle alpha:  U_L = (k, 0, 0, 1) (right-mover),  U_R = (k cos a, k sin a, sin a, -cos a) (left-mover), k = e^g.
alpha = pi is the 2-component 'opposite-sign' case, whose Lax solution is a single phase-I->II shock at
speed -e^{-2g} (-0.5488 for g=0.3) to (D,B) = (0, 2.822), losing energy, and whose energy-momentum
conserving solution is  U_L |-1| (2k,0;0,0) |-e^-g| (0,0;0,2k) |+e^-g| (-2k,0;0,0) |+1| U_R.
Which one does the 4-component system pick when alpha != pi ?   Lax-Friedrichs at CFL 1 and MUSCL."""
import sys, numpy as np, mm4
from multiprocessing import Pool

L, T = 20.0, 8.0

def evolve(a):
    g, alpha, N, sch = a
    k = np.exp(g)
    dz = L / N
    z = -L / 2 + (np.arange(N) + 0.5) * dz
    UL = np.array([k, 0.0, 0.0, 1.0]); UR = np.array([k * np.cos(alpha), k * np.sin(alpha), np.sin(alpha), -np.cos(alpha)])
    U = np.where(z[None, :] < 0, UL[:, None], UR[:, None]).astype(float)
    e0 = mm4.consti(U, g)[1].sum() * dz
    if sch == "lf1":
        n = int(round(T / dz))
        for _ in range(n):
            F = mm4.flux(U, g)
            Un = U.copy()
            Un[:, 1:-1] = 0.5 * (U[:, 2:] + U[:, :-2]) - 0.5 * (F[:, 2:] - F[:, :-2])
            U = Un
    else:
        dt = 0.4 * dz; n = int(round(T / dt)); dt = T / n
        for _ in range(n):
            U1 = U + dt * mm4.rhs(U, g, dz)
            U = 0.5 * (U + U1 + dt * mm4.rhs(U1, g, dz))
    en = mm4.consti(U, g)[1]
    # energy balance: for exact conservation the energy inside the domain changes only by boundary fluxes;
    # boundary states are the untouched U_L, U_R (waves have not reached the boundary), flux = Dx*By - Dy*Bx.
    fl = lambda V: V[0] * V[3] - V[1] * V[2]
    e_expected = e0 + T * (fl(UL) - fl(UR))
    return z, U, en, 100 * (1 - en.sum() * dz / e_expected)

def describe(z, U, en, loss, g):
    xs = [-0.95, -0.85, -0.78, -0.70, -0.62, -0.50, -0.30, 0.0, 0.30, 0.62, 0.85]
    s = f"   energy deficit {loss:8.4f}% | states (Dx,Dy,Bx,By) at z/t = "
    rows = []
    for x in xs:
        j = np.argmin(np.abs(z - x * T))
        rows.append(f"{x:+.2f}:(" + ",".join(f"{v:+.3f}" for v in U[:, j]) + ")")
    return s + "\n      " + "\n      ".join(rows)

if __name__ == "__main__":
    g = 0.3
    al = [1.0, 0.99, 0.9, 0.5]
    jobs = [(g, a * np.pi, N, sch) for a in al for sch, N in (("lf1", 4000), ("lf1", 32000), ("muscl", 8000))]
    with Pool(12) as p:
        res = p.map(evolve, jobs, chunksize=1)
    print(f"gamma={g}: e^g={np.exp(g):.4f}, 2e^g={2*np.exp(g):.4f}, e^-g={np.exp(-g):.4f}, e^-2g={np.exp(-2*g):.4f}; Lax (alpha=pi) middle B = 2.8221")
    for a, r in zip(jobs, res):
        print(f"alpha/pi={a[1]/np.pi:.3f} {a[3]:5s} N={a[2]}")
        print(describe(*r, g))
