"""Transverse 4-component ModMax in 1+1D:  U = (Dx, Dy, Bx, By)(t, z),  convex-hull Hamiltonian
     H = cosh(g) s - sinh(g) sqrt(s^2 - p^2)   if s >= p cosh(g)     (ModMax branch)
     H = p = |Dx By - Dy Bx|                    otherwise             (null phase)
  dDx/dt + dHy/dz = 0, dDy/dt - dHx/dz = 0, dBx/dt - dEy/dz = 0, dBy/dt + dEx/dz = 0.
Purpose: is the linear-polarisation result (D || x, B || y) robust when the two colliding pulses
have a relative polarisation angle alpha?  alpha = 0 is the 'same-sign' case, alpha = pi the
'opposite-sign' case of the 2-component model."""
import sys, numpy as np
from multiprocessing import Pool

def consti(U, g):
    Dx, Dy, Bx, By = U
    D2, B2 = Dx * Dx + Dy * Dy, Bx * Bx + By * By
    s = 0.5 * (D2 + B2)
    pz = Dx * By - Dy * Bx
    p = np.abs(pz)
    ch, sh = np.cosh(g), np.sinh(g)
    mm = s >= p * ch
    P, Q = D2 - B2, Dx * Bx + Dy * By
    R = np.sqrt(P * P + 4 * Q * Q)
    Rs = np.where(R > 0, R, 1.0)
    Ex = ch * Dx - sh * (P * Dx + 2 * Q * Bx) / Rs
    Ey = ch * Dy - sh * (P * Dy + 2 * Q * By) / Rs
    Hx = ch * Bx + sh * (P * Bx - 2 * Q * Dx) / Rs
    Hy = ch * By + sh * (P * By - 2 * Q * Dy) / Rs
    tau = np.sign(pz)
    Ex = np.where(mm, Ex, tau * By); Ey = np.where(mm, Ey, -tau * Bx)
    Hx = np.where(mm, Hx, -tau * Dy); Hy = np.where(mm, Hy, tau * Dx)
    en = np.where(mm, ch * s - sh * 0.5 * R, p)
    return (Ex, Ey, Hx, Hy), en, mm

def flux(U, g):
    (Ex, Ey, Hx, Hy), en, mm = consti(U, g)
    return np.array([Hy, -Hx, -Ey, Ex])

def minmod(a, b):
    return np.where(a * b > 0, np.where(np.abs(a) < np.abs(b), a, b), 0.0)

def rhs(U, g, dz):
    s = np.zeros_like(U)
    s[:, 1:-1] = minmod(U[:, 1:-1] - U[:, :-2], U[:, 2:] - U[:, 1:-1])
    Ul = U[:, :-1] + 0.5 * s[:, :-1]
    Ur = U[:, 1:] - 0.5 * s[:, 1:]
    F = 0.5 * (flux(Ul, g) + flux(Ur, g)) - 0.5 * (Ur - Ul)
    d = np.zeros_like(U)
    d[:, 1:-1] = -(F[:, 1:] - F[:, :-1]) / dz
    return d

def run(g, kr, kl, alpha, N=12000, L=120.0, T=50.0, scheme="muscl", amp_l=1.0, w=3.0):
    dz = L / N
    z = (np.arange(N) + 0.5) * dz
    pr = np.exp(-((z - 35) / w) ** 2)
    pl = amp_l * np.exp(-((z - 85) / w) ** 2)
    ca, sa = np.cos(alpha), np.sin(alpha)
    U = np.array([kr * pr + kl * pl * ca, kl * pl * sa, pl * sa, pr - pl * ca])
    e0 = consti(U, g)[1].sum() * dz
    if scheme == "muscl":
        dt = 0.4 * dz
        n = int(round(T / dt)); dt = T / n
        for _ in range(n):
            U1 = U + dt * rhs(U, g, dz)
            U = 0.5 * (U + U1 + dt * rhs(U1, g, dz))
    else:  # Lax-Friedrichs at CFL 1
        dt = dz
        n = int(round(T / dt))
        for _ in range(n):
            F = flux(U, g)
            Un = U.copy()
            Un[:, 1:-1] = 0.5 * (U[:, 2:] + U[:, :-2]) - 0.5 * (F[:, 2:] - F[:, :-2])
            U = Un
    (Ex, Ey, Hx, Hy), en, mm = consti(U, g)
    e1 = en.sum() * dz
    right = z > 60
    # outgoing right pulse: energy-weighted |D|/|B| and null-ness (s/p)
    Dn, Bn = np.hypot(U[0], U[1]), np.hypot(U[2], U[3])
    wgt = en * right
    ok = (Bn > 1e-6) & right
    kap = (wgt[ok] * Dn[ok] / Bn[ok]).sum() / wgt[ok].sum()
    return dict(loss=100 * (1 - e1 / e0), kappa_right=kap, null_frac=float((~mm & (en > 1e-8)).sum() / max(1, (en > 1e-8).sum())), U=U, z=z)

def job(a):
    g, kr, kl, alpha, N, sch = a
    r = run(g, kr, kl, alpha, N=N, scheme=sch)
    return (g, kr, kl, alpha, N, sch, r["loss"], r["kappa_right"], r["null_frac"])

if __name__ == "__main__":
    g = 0.3; eg = np.exp(g)
    alphas = [0.0, 0.25, 0.5, 0.75, 0.9, 0.97, 0.99, 0.999, 1.0]
    jobs = []
    for kr, kl in ((eg, eg), (1.0, 1.0)):
        for al in alphas:
            for N in (6000, 12000, 24000):
                jobs.append((g, kr, kl, al * np.pi, N, "muscl"))
            for N in (12000, 48000):
                jobs.append((g, kr, kl, al * np.pi, N, "lf1"))
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 10) as p:
        res = p.map(job, jobs, chunksize=1)
    print("gamma=0.3; relative polarisation angle alpha between the two colliding pulses (4-component transverse system)")
    print("kappa   alpha/pi |  MUSCL loss% N=6000  12000  24000 | LF(CFL1) loss% N=12000  48000 | kappa_out (energy weighted), fraction of cells in null phase")
    tab = {}
    for g_, kr, kl, al, N, sch, loss, kap, nf in res:
        tab.setdefault((round(kr, 6), round(al / np.pi, 4)), {})[(sch, N)] = (loss, kap, nf)
    for (kr, al), d in sorted(tab.items(), key=lambda kv: (-kv[0][0], kv[0][1])):
        print(f"{kr:7.4f} {al:6.3f}   | " + "  ".join(f"{d[('muscl', N)][0]:8.4f}" for N in (6000, 12000, 24000)) + "  | "
              + "  ".join(f"{d[('lf1', N)][0]:8.4f}" for N in (12000, 48000)) + f"  | {d[('lf1', 48000)][1]:.4f}  {d[('lf1', 48000)][2]:.3f}")
