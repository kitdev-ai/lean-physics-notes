"""Independent check of the two-branch (convex-hull) ModMax Hamiltonian
       H(D,B) = cosh(g) s - sinh(g) sqrt(s^2-p^2)   for s >= p cosh(g)
              = p = |D x B|                          for s <= p cosh(g)
as the Legendre-Fenchel conjugate  sup_E [D.E - L(E,B)]  of  L = cosh(g) S + sinh(g) sqrt(S^2+P^2).

Method (different from the Nelder-Mead maximisation of the original script):
 (a) inside the gap, build the null point E0 = |B| e (e = unit vector of the part of D orthogonal
     to B) and u = (D - cosh(g) E0)/(sinh(g)|B|); check |u| <= 1  <=>  s <= p cosh(g), i.e. D lies in
     the subdifferential of L at E0, and that D.E0 - L(E0) = |D x B|;
 (b) Fenchel-Young: D.E - L(E,B) <= H(D,B) for a large random sample of E (and equality somewhere);
 (c) midpoint convexity of H in D, and H_hull <= H_published with equality iff s >= p cosh(g);
 (d) outside the gap: gradient check E = dH/dD, D = dL/dE at that E (classical Legendre pair)."""
import numpy as np
rng = np.random.default_rng(7)

def L(E, B, g):
    S = (E @ E - B @ B) / 2; P = E @ B
    return np.cosh(g) * S + np.sinh(g) * np.sqrt(S * S + P * P)

def sp(D, B):
    return (D @ D + B @ B) / 2, np.linalg.norm(np.cross(D, B))

def H_pub(D, B, g):
    s, p = sp(D, B)
    return np.cosh(g) * s - np.sinh(g) * np.sqrt(max(s * s - p * p, 0.0))

def H_hull(D, B, g):
    s, p = sp(D, B)
    return p if s <= np.cosh(g) * p else H_pub(D, B, g)

def sample_gap(g):
    B = rng.normal(size=3)
    n = np.cross(B, rng.normal(size=3)); n /= np.linalg.norm(n)
    D = np.linalg.norm(B) * (n * np.exp(rng.uniform(-g, g)) + 0.3 * np.sinh(g) * rng.normal(size=3))
    return D, B

for g in (0.05, 0.3, 1.0):
    na = nb = 0; worst_a = worst_b = worst_c = worst_d = 0.0; viol_b = 0.0; nconv = 0; worst_gap = -np.inf
    for _ in range(4000):
        D, B = sample_gap(g) if rng.random() < 0.6 else (rng.normal(size=3), rng.normal(size=3))
        s, p = sp(D, B); gap = s < np.cosh(g) * p
        Bn = np.linalg.norm(B); Bh = B / Bn
        if gap:
            na += 1
            Dperp = D - (D @ Bh) * Bh
            E0 = Bn * Dperp / np.linalg.norm(Dperp)
            u = (D - np.cosh(g) * E0) / (np.sinh(g) * Bn)
            worst_a = max(worst_a, np.linalg.norm(u) - 1.0)                      # must be <= 0
            worst_a = max(worst_a, abs(D @ E0 - L(E0, B, g) - p) / p)           # value at E0 equals |D x B|
            worst_gap = max(worst_gap, (H_hull(D, B, g) - H_pub(D, B, g)) / H_pub(D, B, g))   # hull strictly below published
        else:
            # classical Legendre pair: E = dH/dD numerically, then check D.E - L(E) = H
            h = 1e-6; E = np.array([(H_pub(D + h * e, B, g) - H_pub(D - h * e, B, g)) / (2 * h) for e in np.eye(3)])
            worst_d = max(worst_d, abs(D @ E - L(E, B, g) - H_pub(D, B, g)) / max(1.0, H_pub(D, B, g)))
        # (b) Fenchel-Young on random E, including E close to null and far away
        Hh = H_hull(D, B, g)
        Es = rng.normal(size=(200, 3)) * Bn * rng.uniform(0.1, 3, size=(200, 1))
        vals = np.array([D @ E - L(E, B, g) for E in Es])
        viol_b = max(viol_b, (vals.max() - Hh) / max(1.0, Hh)); nb += 1
        # (c) midpoint convexity in D
        D2 = D + rng.normal(size=3) * rng.uniform(0, 1.5)
        mid = H_hull(0.5 * (D + D2), B, g) - 0.5 * (H_hull(D, B, g) + H_hull(D2, B, g))
        worst_c = max(worst_c, mid); nconv += 1
    print(f"gamma={g}: {na} gap samples: max(|u|-1, rel. error of D.E0-L(E0)=|DxB|) = {worst_a:.2e};  "
          f"Fenchel-Young max violation over {nb}x200 random E = {viol_b:.2e};  midpoint-convexity max violation = {worst_c:.2e};  "
          f"classical branch |D.E-L-H| = {worst_d:.2e};  max (H_hull-H_pub)/H_pub in gap = {worst_gap:.2e} (must be <= 0)")
# non-convexity of the published expression inside the gap: explicit midpoint counterexample
g = 0.3; B = np.array([0, 1.0, 0]); D1 = np.array([0.9, 0, 0]); D2 = np.array([1.1, 0, 0])
print("published H is NOT convex in the gap: H_pub(mid) - average =", H_pub(0.5 * (D1 + D2), B, g) - 0.5 * (H_pub(D1, B, g) + H_pub(D2, B, g)), "(>0 violates convexity)")
