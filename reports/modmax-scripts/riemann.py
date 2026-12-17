"""
Riemann problem for the piecewise-linear 1+1D ModMax system (convex-hull Hamiltonian).

State U = (D, B), flux F = (Hm, E) = sigma_x grad H.   In each phase F = A_p U:
    I   (electric, |D| >= e^g |B|):  A = [[0, e^g], [e^-g, 0]]   speeds -1, +1
    II  (magnetic, |D| <= e^-g|B|):  A = [[0, e^-g], [e^g, 0]]   speeds -1, +1
    III+ (null, D*B > 0)          :  A = +1 (identity)           speeds +1, +1
    III- (null, D*B < 0)          :  A = -1                      speeds -1, -1

A discontinuity with speed s between a left state Ua (phase a) and a right state Ub (phase b)
satisfies Rankine-Hugoniot  (A_a - s) Ua = (A_b - s) Ub.

General identities proved in verdict.md and checked numerically here:
    momentum defect  K  := [H] - s [D B]     = (Ub.ga - Ua.gb)/2 ,   g = (E, Hm) = grad H
    energy defect    P_E := [E Hm] - s [H]   = s * K
so the energy-momentum defect of ANY discontinuity is K (s, 1): orthogonal to the shock's world
line, spacelike for |s| < 1, and with an energy component whose sign is the sign of s*K.
"""
import numpy as np
from scipy.optimize import brentq

PH = ("I", "II", "III+", "III-")


def A(ph, g):
    eg = np.exp(g)
    return {"I": np.array([[0, eg], [1 / eg, 0]]), "II": np.array([[0, 1 / eg], [eg, 0]]),
            "III+": np.eye(2), "III-": -np.eye(2)}[ph]


def in_phase(U, ph, g, tol=1e-12):
    D, B = U
    eg = np.exp(g)
    aD, aB = abs(D), abs(B)
    sc = tol * (aD + aB + 1e-300)
    if ph == "I":
        return aD >= eg * aB - sc
    if ph == "II":
        return aD <= aB / eg + sc
    if ph == "III+":
        return (aD <= eg * aB + sc) and (aD >= aB / eg - sc) and D * B >= -sc * sc
    if ph == "III-":
        return (aD <= eg * aB + sc) and (aD >= aB / eg - sc) and D * B <= sc * sc


def phase_of(U, g):
    D, B = U
    eg = np.exp(g)
    if abs(D) >= eg * abs(B):
        return "I"
    if abs(D) <= abs(B) / eg:
        return "II"
    return "III+" if D * B > 0 else "III-"


def grad(U, ph, g):
    """(E, Hm) = sigma_x A U"""
    F = A(ph, g) @ U          # (Hm, E)
    return np.array([F[1], F[0]])


def Hdens(U, ph, g):
    return 0.5 * U @ grad(U, ph, g)


def connect(pa, pb, s, Ua, g):
    """right state Ub in phase-law b reached from Ua (phase-law a) by a discontinuity of speed s"""
    return np.linalg.solve(A(pb, g) - s * np.eye(2), (A(pa, g) - s * np.eye(2)) @ Ua)


def defects(pa, Ua, pb, Ub, s, g):
    ga, gb = grad(Ua, pa, g), grad(Ub, pb, g)
    Ha, Hb = Hdens(Ua, pa, g), Hdens(Ub, pb, g)
    Qa, Qb = ga[0] * ga[1], gb[0] * gb[1]
    Pa, Pb = Ua[0] * Ua[1], Ub[0] * Ub[1]
    PE = (Qb - Qa) - s * (Hb - Ha)
    K = (Hb - Ha) - s * (Pb - Pa)
    Kformula = 0.5 * (Ub @ ga - Ua @ gb)
    return PE, K, Kformula


def lax_count(pa, pb, s, g):
    """number of characteristics running INTO the discontinuity (3 = Lax shock, 2 = undercompressive
    phase boundary / contact, 1 = expansive)"""
    la = np.linalg.eigvals(A(pa, g)).real
    lb = np.linalg.eigvals(A(pb, g)).real
    return int((la > s + 1e-12).sum() + (lb < s - 1e-12).sum())


# ------------------------------------------------------------------ Lax (two-shock) solution of a collision
def lax_collision(g, kr, kl, sl, b=1.0, a=1.0):
    """Head-on collision of a right-moving null state (D,B) = (kr b, b) [left side] with a left-moving
    null state (sl kl a, -sl a) [right side]. Returns (s1, UM, s2) of the two-Lax-shock solution."""
    eg = np.exp(g)
    UL = np.array([kr * b, b])
    UR = np.array([sl * kl * a, -sl * a])
    mid = "I" if sl > 0 else "II"
    if sl > 0:
        xr, xl, Vr, Vl = kr / eg, kl / eg, b, a
    else:
        xr, xl, Vr, Vl = 1 / (eg * kr), 1 / (eg * kl), kr * b, kl * a
    # s1 = (Delta1 - w-)/(Delta1 + w-),  Delta1 = (1-xr) Vr,  w- = (1+xl) Vl ; mirror for s2
    s1 = ((1 - xr) * Vr - (1 + xl) * Vl) / ((1 - xr) * Vr + (1 + xl) * Vl)
    s2 = ((1 + xr) * Vr - (1 - xl) * Vl) / ((1 + xr) * Vr + (1 - xl) * Vl)
    UM = connect("III+", mid, s1, UL, g) if abs(s1) < 1 else None
    UM2 = np.linalg.solve(A(mid, g) - s2 * np.eye(2), (A("III-", g) - s2 * np.eye(2)) @ UR) if abs(s2) < 1 else None
    return dict(UL=UL, UR=UR, mid=mid, s1=s1, s2=s2, UM=UM, UM_from_right=UM2)


def report_lax(g, kr, kl, sl, b=1.0, a=1.0, label=""):
    r = lax_collision(g, kr, kl, sl, b, a)
    UL, UR, mid = r["UL"], r["UR"], r["mid"]
    print(f"\n[{label}] gamma={g}: UL={UL}, UR={UR}, middle phase {mid}")
    if r["UM"] is None or r["UM_from_right"] is None:
        print(f"   degenerate: s1={r['s1']:.6f}, s2={r['s2']:.6f} (band-edge pulse: shock is a +-1 contact)")
    UM = r["UM"] if r["UM"] is not None else r["UM_from_right"]
    UM2 = r["UM_from_right"] if r["UM_from_right"] is not None else r["UM"]
    if UM is None:                       # both pulses on the matching band edge: plain linear superposition
        UM = UM2 = UL + UR
    print(f"   s1={r['s1']:+.6f}  UM={UM}  s2={r['s2']:+.6f}   |UM(from left)-UM(from right)|={np.abs(UM - UM2).max():.2e}   UM in {mid}: {in_phase(UM, mid, g)}")
    tot = np.zeros(2)
    for nm, pa, Ua, pb, Ub, s in (("shock 1", "III+", UL, mid, UM, r["s1"]), ("shock 2", mid, UM, "III-", UR, r["s2"])):
        if abs(s) >= 1 - 1e-14:
            print(f"   {nm}: speed {s:+.3f}: contact, no defect")
            continue
        PE, K, Kf = defects(pa, Ua, pb, Ub, s, g)
        tot += (PE, K)
        print(f"   {nm}: speed {s:+.6f}, Lax count {lax_count(pa, pb, s, g)}, energy defect {PE:+.6f}, momentum defect {K:+.6f} "
              f"(formula {Kf:+.6f}, s*K={s * K:+.6f})")
    lost = -tot
    m2 = lost[0] ** 2 - lost[1] ** 2
    kind = "timelike, future" if (m2 > 0 and lost[0] > 0) else ("timelike, PAST (energy created in every frame)" if m2 > 0 else "SPACELIKE (sign of energy change is frame dependent)")
    print(f"   field loses (energy, momentum) per unit time = ({lost[0]:+.6f}, {lost[1]:+.6f})  -> {kind}")
    return r


# ------------------------------------------------------------------ non-uniqueness: band-edge, opposite-sign, symmetric
def family_band_edge(g, b=1.0, n=11):
    """Symmetric collision of two band-edge pulses kappa = e^g with opposite-sign E:
         UL = (e^g b, b),  UR = (-e^g b, b).
    One-parameter family of self-similar weak solutions
         UL |-1 contact in I| X |s<0, I->II phase boundary| Y=(0, B_Y) |mirror ...
    delta in [0, 1] interpolates from the Lax solution (delta=0) to an exactly energy- and
    momentum-conserving solution (delta=1)."""
    eg = np.exp(g)
    UL = np.array([eg * b, b])
    rminus = np.array([eg, -1.0])                 # eigenvector of A_I with speed -1
    rows = []
    for delta in np.linspace(0, 1, n):
        X = UL + delta * b * rminus               # after a -1 contact in phase I  (X = (e^g b (1+delta), b(1-delta)))
        f = lambda s: connect("I", "II", s, X, g)[0]      # want D_Y = 0
        s = brentq(f, -1 + 1e-12, -1e-9)
        Y = connect("I", "II", s, X, g)
        PE, K, Kf = defects("I", X, "II", Y, s, g)
        ok = in_phase(X, "I", g) and in_phase(Y, "II", g)
        rows.append((delta, s, X, Y, PE, K, ok))
    return rows


def dissipated_fraction_family(g, delta):
    """Fraction of the incoming energy dissipated by the member `delta` of the family above, for
    SQUARE pulses of equal length (the Riemann solution holds until the pulses have passed)."""
    eg = np.exp(g)
    b = 1.0
    UL = np.array([eg * b, b])
    X = UL + delta * b * np.array([eg, -1.0])
    s = brentq(lambda s: connect("I", "II", s, X, g)[0], -1 + 1e-12, -1e-9)
    Y = connect("I", "II", s, X, g)
    PE, K, _ = defects("I", X, "II", Y, s, g)
    # energy is fed in at rate H_L per unit time and per side for as long as the square pulses last.
    return -PE / Hdens(UL, "I", g), s, Y


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    g = 0.3
    eg = np.exp(g)
    # ---- 1. check the defect identities on random discontinuities
    worst = 0.0
    n = 0
    for _ in range(20000):
        pa, pb = rng.choice(PH, 2)
        if pa == pb:
            continue
        s = rng.uniform(-0.999, 0.999)
        Ua = rng.normal(size=2)
        if not in_phase(Ua, pa, g):
            continue
        try:
            Ub = connect(pa, pb, s, Ua, g)
        except np.linalg.LinAlgError:
            continue
        if not in_phase(Ub, pb, g) or not np.all(np.isfinite(Ub)):
            continue
        PE, K, Kf = defects(pa, Ua, pb, Ub, s, g)
        worst = max(worst, abs(PE - s * K), abs(K - Kf))
        n += 1
    print(f"1. identity check on {n} random admissible-phase discontinuities: max |P_E - s K|, |K - formula| = {worst:.2e}")

    # ---- 2. which phase pairs admit discontinuities with |s|<1, and their Lax counts / sign of K
    print("\n2. census of random discontinuities (left phase -> right phase): count, Lax counts seen, sign of K")
    census = {}
    for _ in range(200000):
        pa, pb = rng.choice(PH, 2)
        if pa == pb:
            continue
        s = rng.uniform(-0.999, 0.999)
        Ua = rng.normal(size=2)
        if not in_phase(Ua, pa, g):
            continue
        Ub = connect(pa, pb, s, Ua, g)
        if not in_phase(Ub, pb, g):
            continue
        PE, K, _ = defects(pa, Ua, pb, Ub, s, g)
        c = census.setdefault((pa, pb), dict(n=0, lax=set(), Kpos=0, Kneg=0, Epos=0, Eneg=0))
        c["n"] += 1
        c["lax"].add(lax_count(pa, pb, s, g))
        c["Kpos"] += K > 1e-12
        c["Kneg"] += K < -1e-12
        c["Epos"] += PE > 1e-12
        c["Eneg"] += PE < -1e-12
    for k in sorted(census):
        c = census[k]
        print(f"   {k[0]:4s} -> {k[1]:4s}: n={c['n']:6d}  chars entering={sorted(c['lax'])}  K>0:{c['Kpos']:6d} K<0:{c['Kneg']:6d}   energy defect >0:{c['Epos']:6d} <0:{c['Eneg']:6d}")
    print("   (pairs not listed, e.g. III+ <-> III-, admit no discontinuity with |s|<1)")

    # ---- 3. Lax solution of the collision Riemann problems
    print("\n3. Lax two-shock solution, unit amplitudes")
    for gg in (0.3, 0.05):
        e = np.exp(gg)
        report_lax(gg, 1, 1, 1, label="same sign, kappa=1")
        report_lax(gg, e, e, -1, label="opposite sign, kappa=e^g")
        report_lax(gg, e, e, 1, label="same sign, kappa=e^g (matched)")
    report_lax(0.3, 1 / eg, eg, 1, b=1.0, a=0.1, label="ASYMMETRIC: strong kappa=e^-g vs weak (a=0.1) kappa=e^g, same sign")
    report_lax(0.3, 1.0, 1.0, 1, b=1.0, a=0.05, label="ASYMMETRIC: strong kappa=1 vs weak (a=0.05) kappa=1, same sign")

    # ---- 4. non-uniqueness for band-edge data
    print("\n4. band-edge opposite-sign symmetric collision, gamma=0.3: one-parameter family of weak solutions")
    print("   delta   s(phase bdry)   X=(D,B) in I            Y=(D,B) in II          energy defect   momentum defect  phases ok")
    for delta, s, X, Y, PE, K, ok in family_band_edge(0.3):
        print(f"   {delta:4.2f}   {s:+.6f}   ({X[0]:8.5f},{X[1]:8.5f})   ({Y[0]:+.1e},{Y[1]:8.5f})   {PE:+.6f}   {K:+.6f}   {ok}")
    print("   delta=0 is the Lax solution (s = -e^{-2g} = %.6f); delta=1 conserves energy AND momentum (s = -e^{-g} = %.6f)." % (-np.exp(-0.6), -np.exp(-0.3)))
