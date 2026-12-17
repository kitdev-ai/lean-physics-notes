"""
1+1D ModMax, linear polarisation (D along x, B along y, propagation along z), with the
convexified (Legendre-Fenchel) Hamiltonian:

    |D| >= e^g |B| : H = (e^-g D^2 + e^g B^2)/2      electric phase  (I)
    |D| <= e^-g|B| : H = (e^g D^2 + e^-g B^2)/2      magnetic phase  (II)
    otherwise      : H = |D||B|                      null phase      (III)

Field equations   dD/dt + dHm/dz = 0 ,  dB/dt + dE/dz = 0 ,  E = dH/dD , Hm = dH/dB.

This module holds
  * the constitutive law,
  * several independent numerical schemes,
  * the closed-form ("shock-curve") solution of a head-on collision of two single-signed
    null pulses, derived in verdict.md, used as a reference solution.
"""
import numpy as np
from scipy.special import erf, erfc, erfcinv, erfinv


# ----------------------------------------------------------------------------- physics
def EH(D, B, g):
    aD, aB = np.abs(D), np.abs(B)
    eg = np.exp(g)
    I = aD >= eg * aB
    II = aD <= aB / eg
    E = np.where(I, D / eg, np.where(II, D * eg, aB * np.sign(D)))
    Hm = np.where(I, B * eg, np.where(II, B / eg, aD * np.sign(B)))
    return E, Hm


def energy_density(D, B, g):
    aD, aB = np.abs(D), np.abs(B)
    eg = np.exp(g)
    I = aD >= eg * aB
    II = aD <= aB / eg
    return np.where(I, (D * D / eg + B * B * eg) / 2, np.where(II, (D * D * eg + B * B / eg) / 2, aD * aB))


def phase(D, B, g):
    """1 = electric, 2 = magnetic, 3 = null with D*B>0 (right-moving), -3 = null with D*B<0."""
    aD, aB = np.abs(D), np.abs(B)
    eg = np.exp(g)
    return np.where(aD >= eg * aB, 1, np.where(aD <= aB / eg, 2, np.where(D * B > 0, 3, -3)))


# ----------------------------------------------------------------------------- schemes
def minmod(a, b):
    return np.where(a * b > 0, np.where(np.abs(a) < np.abs(b), a, b), 0.0)


def _rhs_muscl(D, B, g, dz, vD=1.0, vB=1.0):
    """minmod-limited MUSCL reconstruction + Rusanov flux with dissipation matrix diag(vD, vB)."""
    def rec(U):
        s = np.zeros_like(U)
        s[1:-1] = minmod(U[1:-1] - U[:-2], U[2:] - U[1:-1])
        return U[:-1] + 0.5 * s[:-1], U[1:] - 0.5 * s[1:]
    Dl, Dr = rec(D)
    Bl, Br = rec(B)
    El, Hl = EH(Dl, Bl, g)
    Er, Hr = EH(Dr, Br, g)
    FB = 0.5 * (El + Er) - 0.5 * vB * (Br - Bl)
    FD = 0.5 * (Hl + Hr) - 0.5 * vD * (Dr - Dl)
    dB = np.zeros_like(B)
    dD = np.zeros_like(D)
    dB[1:-1] = -(FB[1:] - FB[:-1]) / dz
    dD[1:-1] = -(FD[1:] - FD[:-1]) / dz
    return dD, dB


def step_muscl(D, B, g, dz, dt, vD=1.0, vB=1.0):
    """The scheme of the original report (Heun / SSP-RK2 in time)."""
    dD, dB = _rhs_muscl(D, B, g, dz, vD, vB)
    D1 = D + dt * dD
    B1 = B + dt * dB
    dD, dB = _rhs_muscl(D1, B1, g, dz, vD, vB)
    return 0.5 * (D + D1 + dt * dD), 0.5 * (B + B1 + dt * dB)


def step_lf(D, B, g, dz, dt):
    """First-order Rusanov / Lax-Friedrichs (unit max speed).  With dt = dz this is the staggered
    Godunov scheme and is exact wherever the solution stays inside one linear phase."""
    E, Hm = EH(D, B, g)
    FB = 0.5 * (E[:-1] + E[1:]) - 0.5 * (B[1:] - B[:-1])
    FD = 0.5 * (Hm[:-1] + Hm[1:]) - 0.5 * (D[1:] - D[:-1])
    Dn = D.copy()
    Bn = B.copy()
    Dn[1:-1] -= dt / dz * (FD[1:] - FD[:-1])
    Bn[1:-1] -= dt / dz * (FB[1:] - FB[:-1])
    return Dn, Bn


def step_lw(D, B, g, dz, dt):
    """Richtmyer two-step Lax-Wendroff: second order, NO explicit dissipation (dispersive)."""
    E, Hm = EH(D, B, g)
    Dh = 0.5 * (D[:-1] + D[1:]) - 0.5 * dt / dz * (Hm[1:] - Hm[:-1])
    Bh = 0.5 * (B[:-1] + B[1:]) - 0.5 * dt / dz * (E[1:] - E[:-1])
    Eh, Hh = EH(Dh, Bh, g)
    Dn = D.copy()
    Bn = B.copy()
    Dn[1:-1] -= dt / dz * (Hh[1:] - Hh[:-1])
    Bn[1:-1] -= dt / dz * (Eh[1:] - Eh[:-1])
    return Dn, Bn


def _rhs_visc(D, B, g, dz, eps, V):
    """centred flux differences + explicit resolved viscosity eps * V * U_zz, V a 2x2 matrix
    acting on (D, B)."""
    E, Hm = EH(D, B, g)
    dD = np.zeros_like(D)
    dB = np.zeros_like(B)
    lapD = (D[2:] - 2 * D[1:-1] + D[:-2]) / dz**2
    lapB = (B[2:] - 2 * B[1:-1] + B[:-2]) / dz**2
    dD[1:-1] = -(Hm[2:] - Hm[:-2]) / (2 * dz) + eps * (V[0, 0] * lapD + V[0, 1] * lapB)
    dB[1:-1] = -(E[2:] - E[:-2]) / (2 * dz) + eps * (V[1, 0] * lapD + V[1, 1] * lapB)
    return dD, dB


def step_visc(D, B, g, dz, dt, eps, V):
    """SSP-RK3 on the resolved viscous system."""
    k = _rhs_visc(D, B, g, dz, eps, V)
    D1, B1 = D + dt * k[0], B + dt * k[1]
    k = _rhs_visc(D1, B1, g, dz, eps, V)
    D2, B2 = 0.75 * D + 0.25 * (D1 + dt * k[0]), 0.75 * B + 0.25 * (B1 + dt * k[1])
    k = _rhs_visc(D2, B2, g, dz, eps, V)
    return D / 3 + 2 / 3 * (D2 + dt * k[0]), B / 3 + 2 / 3 * (B2 + dt * k[1])



def _rhs_cen(D, B, g, dz):
    E, Hm = EH(D, B, g)
    dD = np.zeros_like(D)
    dB = np.zeros_like(B)
    dD[1:-1] = -(Hm[2:] - Hm[:-2]) / (2 * dz)
    dB[1:-1] = -(E[2:] - E[:-2]) / (2 * dz)
    return dD, dB


def step_cen(D, B, g, dz, dt):
    """Centred differences + classical RK4.  The semi-discrete system is a Hamiltonian lattice:
    sum_j H(D_j,B_j) dz is conserved exactly in continuous time (no numerical viscosity at all)."""
    k1 = _rhs_cen(D, B, g, dz)
    k2 = _rhs_cen(D + 0.5 * dt * k1[0], B + 0.5 * dt * k1[1], g, dz)
    k3 = _rhs_cen(D + 0.5 * dt * k2[0], B + 0.5 * dt * k2[1], g, dz)
    k4 = _rhs_cen(D + dt * k3[0], B + dt * k3[1], g, dz)
    return (D + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
            B + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))


def coarse(U, dz, width):
    """box filter of the given physical width (used to separate coherent pulses from grid-scale noise)."""
    n = max(1, int(round(width / dz)))
    ker = np.ones(n) / n
    return np.convolve(U, ker, mode="same")


# ----------------------------------------------------------------------------- set-up
def gauss(z, c, w):
    return np.exp(-((z - c) / w) ** 2)


def initial(z, g, kr, kl, sl, amp_r=1.0, amp_l=1.0, cr=35.0, cl=85.0, w=3.0, shape="gauss"):
    """Right-mover: B = +pr, D = kr*pr.  Left-mover: B = -pl, D = kl*pl with pl = sl*amp_l*profile.
    sl=+1: the two electric fields have the same sign; sl=-1: opposite sign."""
    if shape == "gauss":
        pr = amp_r * gauss(z, cr, w)
        pl = sl * amp_l * gauss(z, cl, w)
    else:  # square pulses of full width 2w (for comparison with the Riemann-problem formulas)
        pr = amp_r * (np.abs(z - cr) < w)
        pl = sl * amp_l * (np.abs(z - cl) < w)
    return kr * pr + kl * pl, pr - pl


def run(g, kr, kl, sl, N=12000, scheme="muscl", cfl=0.4, L=120.0, T=50.0, amp_r=1.0, amp_l=1.0,
        shape="gauss", eps=None, V=None, vD=1.0, vB=1.0, w=3.0, snapshots=None):
    dz = L / N
    z = (np.arange(N) + 0.5) * dz
    D, B = initial(z, g, kr, kl, sl, amp_r, amp_l, shape=shape, w=w)
    if scheme == "visc":
        dt = min(cfl * dz, 0.2 * dz * dz / (eps * max(abs(np.linalg.eigvals(V)).max(), 1e-12)))
    else:
        dt = cfl * dz
    nst = int(round(T / dt))
    dt = T / nst
    D0, B0 = D.copy(), B.copy()
    hist = []
    snaps = {}
    for n in range(nst):
        if scheme == "muscl":
            D, B = step_muscl(D, B, g, dz, dt, vD, vB)
        elif scheme == "lf":
            D, B = step_lf(D, B, g, dz, dt)
        elif scheme == "lw":
            D, B = step_lw(D, B, g, dz, dt)
        elif scheme == "visc":
            D, B = step_visc(D, B, g, dz, dt, eps, V)
        elif scheme == "cen":
            D, B = step_cen(D, B, g, dz, dt)
        else:
            raise ValueError(scheme)
        if n % max(1, nst // 200) == 0:
            hist.append(((n + 1) * dt, energy_density(D, B, g).sum() * dz))
        if snapshots is not None:
            for ts in snapshots:
                if abs((n + 1) * dt - ts) < 0.5 * dt:
                    snaps[ts] = (D.copy(), B.copy())
    return dict(z=z, dz=dz, D0=D0, B0=B0, D=D, B=B, hist=np.array(hist), snaps=snaps, T=T)


def diagnostics(res, g):
    z, dz = res["z"], res["dz"]
    e0 = energy_density(res["D0"], res["B0"], g)
    e1 = energy_density(res["D"], res["B"], g)
    E0, E1 = e0.sum() * dz, e1.sum() * dz
    left = z < 60
    out = dict(E0=E0, E1=E1, loss_pct=100 * (1 - E1 / E0), E1_left=e1[left].sum() * dz, E1_right=e1[~left].sum() * dz,
               Dint0=res["D0"].sum() * dz, Dint1=res["D"].sum() * dz, Bint0=res["B0"].sum() * dz, Bint1=res["B"].sum() * dz,
               P0=(res["D0"] * res["B0"]).sum() * dz, P1=(res["D"] * res["B"]).sum() * dz,
               Emax=res["hist"][:, 1].max() if len(res["hist"]) else np.nan)
    for name, m in (("left", left), ("right", ~left)):
        # energy-weighted kappa = |D|/|B| of the outgoing pulse on that side
        wgt = e1[m]
        aB = np.abs(res["B"][m])
        aD = np.abs(res["D"][m])
        ok = aB > 1e-6 * max(aB.max(), 1e-300)
        out["kappa_" + name] = (np.sum(wgt[ok] * aD[ok] / aB[ok]) / np.sum(wgt[ok])) if ok.any() and wgt[ok].sum() > 0 else np.nan
        out["peakB_" + name] = aB.max()
    return out


# ----------------------------------------------------------------------------- reference solution
def exact_collision(g, kr, kl, sl, amp_r=1.0, amp_l=1.0, cr=35.0, cl=85.0, w=3.0, T=50.0, z=None):
    """Closed-form outgoing state of the Lax-shock (= vanishing-viscosity) solution for the head-on
    collision of two single-signed Gaussian null pulses (see verdict.md, section 3).

    Variables: in the middle (electric for sl=+1, magnetic for sl=-1) phase the system is the linear
    wave system u_t + v_z = 0, v_t + u_z = 0 with
        sl=+1 : u = e^{-g/2}|D| , v = e^{g/2}|B| ;   x = u/v = kappa e^{-g}
        sl=-1 : u = e^{-g/2}|B| , v = e^{g/2}|D| ;   x = u/v = e^{-g}/kappa
    Null pulse = (x V, V) with V(zeta) its v-profile.  Shock 1 (in the right-mover) follows
        (1+x_l) A(eta) = (1-x_r) Bc(zeta),
    shock 2 (in the left-mover) follows (1-x_l) A(eta) = (1+x_r) Bc(zeta), where
    A(eta) = int_{-inf}^{eta} V_l,  Bc(zeta) = int_{zeta}^{inf} V_r.
    Returns energies and, if z is given, the outgoing D,B profiles at time T.
    """
    eg = np.exp(g)
    if sl > 0:
        xr, xl = kr / eg, kl / eg
        Vr0, Vl0 = np.sqrt(eg) * amp_r, np.sqrt(eg) * amp_l
    else:
        xr, xl = 1 / (eg * kr), 1 / (eg * kl)
        Vr0, Vl0 = np.sqrt(eg) * kr * amp_r, np.sqrt(eg) * kl * amp_l
    c = w * np.sqrt(np.pi)                       # integral of unit gaussian
    Bt, At = Vr0 * c, Vl0 * c                    # total "v-mass" of right / left mover
    # helper: fraction f of the v-mass lying AHEAD of a point  ->  coordinate, and energy fractions
    def lead_coord(f):                           # coordinate s (in units of w, relative to centre) with mass fraction f ahead
        f = np.clip(f, 0.0, 1.0)
        return erfcinv(2 * f)                    # 0.5*erfc(s) = f
    def e_frac_between(s1, s2):                  # fraction of int V^2 between s1<s2 (units of w)
        return 0.5 * (erf(np.sqrt(2) * s2) - erf(np.sqrt(2) * s1))
    out = {}
    res = {}
    for tag, (xa, xb, Ma, Mb) in (("right", (xr, xl, Bt, At)), ("left", (xl, xr, At, Bt))):
        # pulse "a" with ratio xa and mass Ma meets pulse "b" (xb, Mb).  s = distance from centre of
        # pulse a measured in ITS OWN direction of motion, in units of w.
        f1 = min(1.0, (1 + xb) * Mb / ((1 - xa) * Ma)) if xa < 1 else 1.0   # leading fraction converted by its own shock
        f2 = min(1.0, (1 - xb) * Mb / ((1 + xa) * Ma))                      # leading fraction absorbed by the other shock
        s1 = lead_coord(f1) if f1 < 1 else -np.inf     # behind s1: untouched (original kappa)
        s2 = lead_coord(f2) if f2 > 0 else np.inf      # ahead of s2: absorbed
        if xa >= 1:
            s1 = -np.inf if Mb > 0 else np.inf
        e_unt = e_frac_between(-np.inf, s1) if np.isfinite(s1) else 0.0
        e_conv = e_frac_between(max(s1, -1e9), min(s2, 1e9)) if s2 > s1 else 0.0
        Va = Ma / c
        E_in = xa * Va**2 * w * np.sqrt(np.pi / 2)
        E_out = E_in * (e_unt + (1 + xa) ** 2 / (4 * xa) * e_conv)
        res[tag] = dict(x=xa, f_conv=f1, f_abs=f2, s1=s1, s2=s2, E_in=E_in, E_out=E_out)
    out["E0"] = res["right"]["E_in"] + res["left"]["E_in"]
    out["E1"] = res["right"]["E_out"] + res["left"]["E_out"]
    out["loss_pct"] = 100 * (1 - out["E1"] / out["E0"])
    out["detail"] = res
    if z is not None:
        D = np.zeros_like(z)
        B = np.zeros_like(z)
        for tag, sgn_dir, centre, amp, kap, sB, sD in (("right", +1, cr + T, amp_r, kr, +1, +1),
                                                         ("left", -1, cl - T, amp_l, kl, -1, sl)):
            r = res[tag]
            s = sgn_dir * (z - centre) / w
            prof = amp * np.exp(-s**2)
            unt = s < r["s1"]
            conv = (s >= r["s1"]) & (s < r["s2"])
            xa = r["x"]
            if sl > 0:   # converted part sits on the electric edge: |B| = (1+x)/2 * b, |D| = e^g |B|
                Bc_ = (1 + xa) / 2 * prof
                Dc_ = eg * Bc_
            else:        # converted part sits on the magnetic edge: |D| = (1+x)/2 * kappa b, |B| = e^g |D|
                Dc_ = (1 + xa) / 2 * kap * prof
                Bc_ = eg * Dc_
            aB = np.where(unt, prof, np.where(conv, Bc_, 0.0))
            aD = np.where(unt, kap * prof, np.where(conv, Dc_, 0.0))
            # signs: right-mover B>0, D>0 ; left-mover B = -sl*|.|... (see initial())
            if tag == "right":
                B += aB
                D += aD
            else:
                B += -sl * aB
                D += sl * aD
        out["D"], out["B"] = D, B
    return out


if __name__ == "__main__":
    for g in (0.3, 0.05):
        eg = np.exp(g)
        for (kr, kl, sl, lab) in ((1, 1, 1, "k=1 same"), (eg, eg, 1, "k=e^g same"),
                                  (1 / eg, 1 / eg, -1, "k=e^-g opp"), (eg, eg, -1, "k=e^g opp")):
            ex = exact_collision(g, kr, kl, sl)
            print(f"g={g} {lab:12s} exact loss = {ex['loss_pct']:.5f}%   {ex['detail']['right']}")
