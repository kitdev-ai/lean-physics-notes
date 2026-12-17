# ModMax "null phase": is it known, and does the evidence hold up?

Checked 2026-12-17. Subject: Project 3 of [`beyond-maxwell.md`](beyond-maxwell.md)
(two-branch ModMax Hamiltonian, null phase H = |D x B|, non-superposing and "dissipative" pulse collisions).

Notation: s = (D^2+B^2)/2, p = |D x B|, g = gamma. In 1+1D with linear polarisation (D along x, B along y,
propagation along z): U = (D, B), E = dH/dD, Hm = dH/dB, kappa = D/B.

---

## 0. Verdict

**Partly known. The Hamiltonian statement is correct and survives; the collision statement does not survive as a
physical prediction.**

| Claim in the report | Status | Basis |
|---|---|---|
| Convexity bound s >= p cosh g; H = \|D x B\| on null fields; null plane waves sit on the bound | **Known** | BLST 2020; Sorokin 2022 (quotes in 1.1) |
| "Ambiguity" of the null-field constitutive factor between e^-g and e^g; null sector = Bialynicki-Birula theory | **Known** | Sorokin 2022; Lechner et al. 2022 |
| n = e^g, PVLAS bound gamma <~ 3e-22 | **Known** (same number in print) | Sorokin 2022, eq. after (deltaPVLAS) |
| Legendre-Fenchel conjugate of L equals \|D x B\| on the whole open region s < p cosh g (two-branch H) | **Correct; not found in print.** The literature says the opposite in words: such (D,B) "do not correspond to any values of (E,B)" | Proof in 2; machine-precision check |
| 1D law is piecewise linear; travelling waves with any kappa in [e^-g, e^g] | **Correct for the convexified system; not found in print.** But such states are never produced from data inside the published domain (4.8) | 2, 3, 4.8 |
| Exact superposition iff kappa = e^g (same-sign E) or e^-g (opposite-sign E) | **Correct** (trivially: everything stays in one linear phase) | 3.3; LF error 1e-14 |
| Otherwise 5.6 % / 16 % energy loss at g = 0.3 (0.27 % / 0.87 % at g = 0.05), kappa reset to band edge | **Numbers under-resolved; converged values 4.937 % / 14.606 % and 0.2163 % / 0.7512 %.** They are properties of one selection rule (vanishing viscosity), not of ModMax | 3.3, 4.1 |
| "Dissipative collisions" as a prediction of ModMax | **Not solid.** See 5 | 3.4, 4.3-4.7 |

What a referee would accept: the convexified Hamiltonian as a mathematical remark (with credit to BLST, Sorokin,
Lechner et al., Russo-Townsend), the piecewise-linear 1+1D reduction, and the exact Riemann solution.
What a referee would reject: "ModMax pulses lose 5-16 % of their energy when they collide". Five independent
reasons, each checked here:

1. The loss is the loss of the **vanishing-viscosity (Lax) weak solution**. The energy is not a convex entropy
   of the system, so nothing ties that selection to the theory. A dispersive scheme (Lax-Wendroff) converges to
   different losses (about 5.4 % and 11.9 % instead of 4.94 % and 14.61 %) and, for band-edge data, to a different
   wave pattern (4.2, 4.3).
2. At every shock the energy defect equals the shock speed times the momentum defect (exact identity, 3.2).
   The missing energy-momentum is a **spacelike** vector: a shock at rest loses momentum and no energy. This is
   a force from nowhere, not heat.
3. The same Lax solution **gains** energy for unequal pulses: +2.54 % at g = 0.3, +26.1 % at g = 1, and +0.56 % even
   for two kappa = 1 pulses of unequal amplitude (4.4).
4. For the published plane waves (kappa = e^g) the 16 % case is **structurally unstable**: in the full transverse
   (4-component) system, any relative polarisation angle other than exactly 180 degrees gives a loss that goes to
   zero under mesh refinement, and the selected solution is an energy-momentum-conserving one that already exists
   in the 2-component system (3.4, 4.7).
5. The only data for which the loss is robust are interior-null pulses (e^-g < kappa < e^g); even there the
   2-component figure is an upper bound once the polarisations are not exactly aligned (4.7). Those data lie
   outside the domain to which every published treatment restricts the theory, and the viscous dynamics never
   creates them from data inside that domain (800 random tests, 4.8).

So: one correct, modest, apparently unpublished mathematical observation (the convex hull), a clean exactly
solvable 1+1D model, and a "dissipation" claim that should be withdrawn or reframed as "the vanishing-viscosity
solution of the convexified 2-component system".

---

## 1. Literature check

Method: arXiv API listing for "ModMax" (127 records, titles and abstracts scanned for shock, collision, Riemann,
weak solution, convex hull, Legendre-Fenchel, null phase); `abs:ModMax AND abs:shock` returns 0 records; web
searches on the specific claims; TeX sources of 20 papers downloaded and grepped. Quotes below are copied from the
arXiv TeX sources (maths transliterated).

### 1.1 What is published

**[BLST]** I. Bandos, K. Lechner, D. Sorokin, P. K. Townsend, "A non-linear duality-invariant conformal extension
of Maxwell's equations", Phys. Rev. D 102, 121703(R) (2020), arXiv:2007.09092.

- Convexity bound: "A feature of the Hamiltonian density [...] for gamma>0 is that it is not a convex function of D
  for all values of (D,B), whereas convexity is essential for the Legendre transform to be involutive [...] the
  lowest eigenvalue for gamma>0 is H_s = ch gamma - (sh gamma) s/sqrt(s^2-p^2), which is negative unless
  s >= (ch gamma) p. [...] this 'convexity bound' is saturated by the exact plane wave solution just discussed".
- Status of the region beyond the bound: "Hamiltonian configurations that violate the convexity bound (which include
  all those for which the Hamiltonian field equations are not defined) do not correspond to Lagrangian
  configurations. Hamiltonian configurations saturating the convexity bound, such as the exact plane wave solutions,
  correspond to Lagrangian configurations with S^2+P^2=0 for which the EL equations are not defined, because of the
  non-analyticity of L at such points. However, the Hamiltonian field equations remain well-defined, and we think it
  likely that these equations will consistently evolve incoming waves to outgoing waves through an interaction
  region, within which the EL equations provide an equivalent configuration-space trajectory."
- Superposition: "the linear superposition of two solutions is another solution only if both have the same direction
  n and the same value of theta."
- "For gamma>=0 it is a convex function of E for all values of (E,B)."

**[Sor]** D. P. Sorokin, "Introductory Notes on Non-linear Electrodynamics and its Applications",
Fortsch. Phys. 70 (2022) 2200092, arXiv:2112.12118.

- "The ambiguity of the value of the scalar factor L_S of T^{mu nu} in the null-field limit ranges from e^{-gamma}
  to e^{gamma}. This might be an issue for the theory, since the class of solutions for which the electromagnetic
  fields are null, such as the plane waves, are not well defined in the ModMax Lagrangian formulation."
- "As one might expect, for the null fields the ModMax Hamiltonian density coincides with that of Bialynicki-Birula."
- "Only if the electric displacement fields D satisfy [D^2+B^2 >= 2 cosh gamma |D x B|] the Legendre transform to the
  Lagrangian density is involutive. This raises an interesting general question how to handle theories (especially
  at quantum level) whose phase space geometry is subject to inequality constraints like [this]?"
- Plane wave "E = e^{-gamma} D"; footnote: "Of course, the linear superposition of two plane waves is not, in
  general, a solution of non-linear electrodynamics equations".
- Birefringence and the bound: n = e^gamma for the birefringent mode, PVLAS at 2.5 T, "gamma <= 3 . 10^{-22}".
  The report's birefringence number is therefore a reproduction, not a result.

**[LMSS]** K. Lechner, P. Marchetti, A. Sainaghi, D. Sorokin, "Maximally symmetric nonlinear extension of
electrodynamics and charged particles", Phys. Rev. D 106, 016009 (2022), arXiv:2206.04657.

- Auxiliary-field Lagrangian L = cosh g S + sinh g (S psi_1 + P psi_2) - (rho^2/2)(psi_1^2+psi_2^2-1). "For rho=0, the
  values of psi_1 and psi_2 are not defined [...] the electromagnetic fields are null. In this case the Lagrangian
  density reduces to L = (cosh gamma + psi_1 sinh gamma) S + (sinh gamma psi_2) P which is nothing but the Lagrangian
  density of the Bialynicki-Birula theory describing all possible configurations of the null electromagnetic fields".
- "In the null-field limit the ambiguity of the values of the scalar factors S/sqrt(S^2+P^2) and P/sqrt(S^2+P^2)
  [...] range from -1 to +1."
- This is the closest precedent. With D = (cosh g + psi_1 sinh g) E + sinh g psi_2 B on a null field, the condition
  psi_1^2 + psi_2^2 <= 1 is exactly s <= p cosh g (algebra in 2). The report's null phase is the rho = 0 sector of
  this formulation with the multipliers inside the unit disc. LMSS do not state the Hamiltonian consequence and do
  not study solutions with |psi| < 1.

**[RT24]** J. G. Russo, P. K. Townsend, "Dualities of self-dual nonlinear electrodynamics", JHEP 09 (2024) 107,
arXiv:2407.02577.

- "Values of (D,B) violating this bound do not correspond to any values of (E,B). In other words, the bound is
  needed for a correspondence between the Lagrangian and Hamiltonian formulations of ModMax."
- "it restricts the Hamiltonian fields to the region in field-space for which H(u,v) is a convex function of D; i.e.
  to its 'convex domain'. For ModMax, the boundary of this convex domain corresponds to Lagrangian fields with
  U=V=0, which includes all exact plane-wave solutions of the ModMax field equations".

**[RT25]** J. G. Russo, P. K. Townsend, "Causal chiral 2-form electrodynamics", arXiv:2504.01467 (JHEP 07 (2025)
048), section "Convexity and Consistency".

- "This shows that for theories with gamma>0 causality requires us to impose the restriction sigma>=0 on the domain
  [...] But is this restriction consistent?"
- "In this 4D context the domain of H is necessarily its convex domain if it is defined via a Legendre transform (as
  verified explicitly for ModMax in [BLST]) and this is a compelling argument for the consistency of the restriction
  to R_+."
- Their consistency argument is kinematic (boosts do not leave the domain). They do not ask whether time evolution
  leaves it. Section 4.8 below answers that numerically in 1+1D: it does not.

**[MRT]** L. Mezincescu, J. G. Russo, P. K. Townsend, "Hamiltonian birefringence and Born-Infeld limits",
JHEP 02 (2024) 186, arXiv:2311.04278: for the Bialynicki-Birula limit, H "is a convex function of D but its Hessian
matrix has two zero eigenvalues"; "the equation E = dH/dD no longer has a unique solution for D"; "BB electrodynamics
is a dynamical theory for a null fluid". (Non-uniqueness of D given E on null fields is therefore a known feature of
BB theory.)

**[DR]** J. M. Diaz, M. E. Rubio, "Bekenstein bounds in maximally symmetric nonlinear electrodynamics",
Phys. Rev. D 111, 124030 (2025), arXiv:2412.17556. The one published numerical study.

- "we perform the first stable numerical simulations of ModMax in the highly nonlinear regime".
- 1+1D conservation form in (D, B) with artificial viscosity: "since the corresponding fluxes are nonlinear functions
  of the dynamical fields, the formation of shocks along evolution is expected".
- "a small decrease is expected due to the dissipation of energy caused from shock formation".
- "The initial configuration is given by Gaussian pulses for D_x and B_x, while D_y and B_y are set to zero": D is
  parallel to B, p = 0, as far from the null region as possible. They use the published H and never meet the bound.
- So shocks and viscous energy loss in 1+1D ModMax are already in print. Null-region dynamics is not.

**Others.** C. A. Escobar, R. Linares, B. Tlatelpa-Mascote, "Hamiltonian analysis of ModMax nonlinear
electrodynamics in the first order formalism", arXiv:2112.10060: only Hadamard weak discontinuities ("the propagation
of linear shock-waves associated with the discontinuities of the field in the limit of geometrical optics").
C. Dassy, J. Govaerts, "Deformed Hopfion-Ranada Knots in ModMax Electrodynamics", arXiv:2105.05802: null knots, all on
the bound. BLST, "ModMax meets Susy", arXiv:2106.07547: "the Legendre transform [...] maps configurations with S=P=0
to the boundary of the domain in which H_gamma is convex". BLST, "On p-form gauge theories and their conformal
limits", JHEP 03 (2021) 022, arXiv:2012.09286: "the Hamiltonian density is analytic within its 'convexity domain'".
Bialynicki-Birula theory itself: I. Bialynicki-Birula, "Nonlinear electrodynamics: variations on a theme by Born
and Infeld" (World Scientific 1983) and "Field theory of photon dust", Acta Phys. Polon. B 23 (1992) 553.

### 1.2 What I did not find

- Any statement that the Legendre-Fenchel conjugate of the ModMax Lagrangian is finite and equal to |D x B| on the
  open region s < p cosh g, or the phrase "convex hull/envelope" applied to the ModMax Hamiltonian.
- Any solution with s < p cosh g (interior-kappa null waves).
- Any analysis of colliding ModMax plane waves, a Riemann problem, weak solutions, or admissibility conditions.
- Any dynamical (as opposed to kinematic) argument that the restriction to the convex domain is preserved.

### 1.3 Answers to the three literature questions

1. *Region s <= p cosh g with H = |D x B|:* known on the boundary (null fields), not found for the open region.
   The published position is that the open region is excluded.
2. *Non-uniqueness of D for null waves:* known as an "ambiguity" with exactly the report's range e^-g ... e^g
   [Sor, LMSS], known for BB theory [MRT]; the boundary one-parameter (theta) family of plane waves is in BLST.
   Treating the interior of the range as solutions is not in print.
3. *Dissipative collisions, shocks:* shocks and viscous energy loss are reported by [DR] for non-null data. Nothing
   on collisions of null pulses.

### 1.4 Limits of the search

The arXiv listing has 127 records; BLST has several hundred citations that I did not read one by one. I did not
search MathSciNet/zbMATH (conservation-law literature could contain the piecewise-linear system under another name)
or INSPIRE full text. Brenier's work on augmented Born-Infeld (Arch. Ration. Mech. Anal. 172 (2004) 65), where the
high-field limits are pressureless and shocks are replaced by concentration, is the nearest mathematical relative I
know of; I only saw its abstract. "Not found" means not found by these means.

---

## 2. The Hamiltonian claim: independent check

**Statement.** H*(D,B) := sup_E [D.E - L(E,B)] equals cosh g s - sinh g sqrt(s^2-p^2) for s >= p cosh g and equals p for
s <= p cosh g.

**Proof.** L is convex in E [BLST]. Where S^2+P^2 != 0 it is smooth and the gradient map E -> D covers s > p cosh g
[BLST]. At a null field E0 (|E0| = |B|, E0 perpendicular to B) the gradients of S and P with respect to E are E0 and
B: orthogonal, equal length. Hence the subdifferential of sqrt(S^2+P^2) there is {a E0 + b B : a^2+b^2 <= 1} and

    D = (cosh g + a sinh g) E0 + b sinh g B,   a^2 + b^2 <= 1.

Then D.E0 - L(E0) = (cosh g + a sinh g)|B|^2 = |D x B|, and
2s - 2p cosh g = |B|^2 sinh^2 g (a^2+b^2-1), so a^2+b^2 <= 1 is the same as s <= p cosh g. Given (D,B) in that region,
E0 = |B| D_perp/|D_perp| is unique. Equivalently H* is the convex envelope in D of the published expression.

**Numerics** (`legendre_check.py`, g = 0.05, 0.3, 1.0, 4000 random (D,B) each in 3D): the multiplier satisfies
a^2+b^2 <= 1 and D.E0 - L(E0) = |D x B| to 1.5e-15; no Fenchel-Young violation in 4000 x 200 random trial E; no
midpoint-convexity violation of H*; the classical branch agrees to 1.1e-15; H* <= published expression in the gap.

**Relation to the published statements.** "Do not correspond to any values of (E,B)" [RT24] is true for the
classical map D = dL/dE and false for the subdifferential: every (D,B) with s < p cosh g corresponds to a null (E,B),
many-to-one. That is the whole content of the new statement. It is the Hamiltonian face of the LMSS rho = 0 sector
and of Sorokin's "ambiguity".

**What the published expression does beyond the bound.** In the 1D reduction sqrt(s^2-p^2) = |D^2-B^2|/2, so the
published H is min(H_I, H_II): a concave kink at |D| = |B| where E jumps by a factor e^{2g}. Evolution with it is
ill-posed. `published_H_test.py`: at g = 0.3 the matched (lossless) case blows up at N = 24000 (instability seeded
at rounding level near |D| < |B| cells), and the mismatched loss does not converge (LF: 13.1 % at N = 6000, 8.3 % at
N = 24000). The convex hull is stable. The report's simulations used the hull, which is the only workable choice.

---

## 3. The 1+1D system and its Riemann problem

U_t + (sigma_x grad H)_z = 0, i.e. D_t + Hm_z = 0, B_t + E_z = 0.

| Phase | Region | (E, Hm) | Characteristic speeds |
|---|---|---|---|
| I (electric) | \|D\| >= e^g \|B\| | (e^-g D, e^g B) | +1, -1 |
| II (magnetic) | \|D\| <= e^-g \|B\| | (e^g D, e^-g B) | +1, -1 |
| III+ (null, DB > 0) | between | (B, D) | +1, +1 |
| III- (null, DB < 0) | between | (-B, -D) | -1, -1 |

The flux is continuous across phase boundaries. Every phase is linear with unit speeds; the only nonlinearity is
the switch of phase. In III+ the flux is U itself: any profile is advected rigidly to the right. This is why any
kappa in the band travels. The null phase is an open umbilic region (both speeds equal), so the system is not
strictly hyperbolic.

**H is convex in D but not jointly convex in (D,B)**: in the null phase H = |D||B|, a saddle. The energy is
therefore not a convex entropy. Two consequences used below: no theorem makes viscous limits lose energy, and the
energy inequality does not select a unique weak solution.

### 3.1 Elementary discontinuities (Rankine-Hugoniot s[U] = [sigma_x grad H])

`riemann.py`, census of about 16 700 random discontinuities:

| Jump (left -> right) | Characteristics entering | Type | Sign of K (3.2) |
|---|---|---|---|
| within one phase | - | contact, s = +-1 | 0 |
| III+ -> I or II | 3 | Lax shock (compressive) | K > 0 always |
| I or II -> III- | 3 | Lax shock | K < 0 always |
| I or II -> III+, III- -> I or II | 1 | expansive, rejected by Lax | - |
| I <-> II | 2 | undercompressive phase boundary | either sign |
| III+ <-> III- | - | none with \|s\| < 1 | - |

For III+ -> I with u = e^{-g/2}|D|, v = e^{g/2}|B| (swap D and B for III+ -> II), a shock of speed s takes
(u_L, v_L) to ((s u_L + v_L)/(1+s), (u_L + s v_L)/(1+s)).

### 3.2 Exact identity for the energy-momentum defect

Because H is homogeneous of degree 2, energy flux = momentum density = DB and momentum flux = H. For any
discontinuity with states a, b satisfying Rankine-Hugoniot:

    momentum defect  K := [H] - s[DB] = (U_b . grad H_a - U_a . grad H_b)/2
    energy defect       [DB] - s[H]  = s K

(derivation: two lines using s sigma_x [U] = [grad H]; checked on 1695 random discontinuities to 1e-11). For a
III+ -> I shock K = (1-s)(u_L - v_L)^2 / (2(1+s)) > 0 unless the state is on the band edge.

The defect 2-vector is K (s, 1): orthogonal to the shock world-line, spacelike. In the rest frame of a shock there
is no energy defect at all, only a momentum defect. Whether a shock "dissipates" in the lab is the sign of s K.
In a Riemann problem with equal kappa the two defects add to a timelike vector (energy lost, no net momentum).
For unequal kappa, or for finite pulses of unequal strength (one shock outlives the other), the total can be
spacelike and the field energy can rise (4.4).

### 3.3 The Lax (vanishing-viscosity) solution, in closed form

Colliding null pulses: U_L in III+, U_R in III-. Middle phase is I for same-sign E, II for opposite-sign E. Use
x = u/v: x = kappa e^-g (same sign), x = e^-g/kappa (opposite sign); x = 1 is the matched band edge. With V_l, V_r the
v-profiles of the two pulses:

    Riemann problem:  s1 = ((1-x_r)V_r - (1+x_l)V_l)/((1-x_r)V_r + (1+x_l)V_l),
                      s2 = ((1+x_r)V_r - (1-x_l)V_l)/((1+x_r)V_r + (1-x_l)V_l).
    Pulses:           shock 1 follows (1+x_l) A(eta) = (1-x_r) Bc(zeta),
                      shock 2 follows (1-x_l) A(eta) = (1+x_r) Bc(zeta),
                      A = running integral of V_l, Bc = remaining integral of V_r.

Outcome for each pulse a hit by pulse b (masses M = integral of V): a leading fraction
(1-x_b) M_b / ((1+x_a) M_a) of its mass is absorbed; the rest is converted to the band edge with amplitude factor
(1+x_a)/2 and energy factor (1+x_a)^2/(4 x_a); a trailing part keeps its kappa only if its own shock does not reach
the end. Equal square pulses lose exactly (1-x)/2. x_l = x_r = 1 gives s = -+1 (contacts), nothing absorbed, exact
superposition. The outgoing pulses are on the band edge: the "kappa reset" of the report is exact.

Riemann data, unit amplitudes (`riemann.py`):

| Case | shock speeds | middle state (D,B) | energy defect per shock |
|---|---|---|---|
| g = 0.3, same sign, kappa = 1 | -+0.740818 (= e^-g) | (2.34986, 0) | -0.225594 |
| g = 0.3, opposite sign, kappa = e^g | -+0.548812 (= e^-2g) | (0, 2.82212) | -0.471645 |
| g = 0.05, same sign, kappa = 1 | -+0.951229 | (2.05127, 0) | -0.047581 |
| g = 0.05, opposite sign, kappa = e^g | -+0.904837 | (0, 2.10517) | -0.095282 |

Gaussian pulses of the report (width 3, equal amplitude), closed form (`mm1d.exact_collision`):

| | same sign, kappa = 1 | opposite sign, kappa = e^g | matched cases |
|---|---|---|---|
| g = 0.3 | **4.93681 %** | **14.60560 %** | 0 |
| g = 0.05 | **0.21628 %** | **0.75123 %** | 0 |

### 3.4 Admissibility: one solution or many?

- **Lax conditions / vanishing viscosity.** One solution, the one above. Numerically independent of the viscosity
  matrix: resolved viscosity eps V U_zz with V = 1, diag(1, 0.1), diag(0.1, 1), [[1, 0.6],[0.6, 1]], and the
  Lax-Friedrichs and MUSCL schemes all give the same speeds and middle states (`riemann_numerics.py`).
- **Energy inequality.** Not selective. For band-edge opposite-sign data (the published plane waves, kappa = e^g)
  there is a one-parameter family of weak solutions, all with non-increasing energy (`riemann.py`, part 4, g = 0.3,
  unit amplitude):

  U_L | contact, s = -1 | X = U_L + delta (e^g, -1) in I | phase boundary, speed s | Y = (0, B_Y) in II | mirror image.

  | delta | s | X | B_Y | energy defect | momentum defect |
  |---:|---:|---|---:|---:|---:|
  | 0 (Lax) | -0.548812 | (1.34986, 1) | 2.82212 | -0.471645 | +0.859392 |
  | 0.5 | -0.669427 | (2.02479, 0.5) | 2.74072 | -0.279354 | +0.417303 |
  | 1 | -0.740818 (= -e^-g) | (2.69972, 0) | 2.69972 | 0 | 0 |

  The delta = 1 member conserves energy and momentum exactly: D doubles and B cancels behind the light front, then
  the state flips to pure B across a front moving at e^-g, the speed of the birefringent ModMax mode.
- **Exact conservation (what the action principle demands).** A stationary point of the action must conserve
  energy-momentum across any corner (Weierstrass-Erdmann condition; Noether). That requires K = 0 at every
  discontinuity. For band-edge data the delta = 1 solution does it. For interior-null data it is impossible with
  finitely many constant states: III+ carries only speed +1, so the state can leave III+ only through a shock with
  s < 1, and those have K > 0.
- **Does the viscous solution survive being started from the conserving one?** No: started from the delta = 1
  solution at t = 2, Lax-Friedrichs and MUSCL revert to the Lax state. Within the 2-component system the
  conserving solution is not viscosity-stable. Within the 4-component system it is the other way round (4.7).

Data with U_L in I and U_R in II (`riemann_I_II.py`): the dissipative schemes agree on contact, band-edge state,
Lax shock, contact (e.g. (1.2025, 0.8908), s = -0.371, (0.3404, 2.0545)); Lax-Wendroff picks a different family
member ((1.2903, 0.8258), s = -0.418).

---

## 4. Numerics

Scripts are in [`modmax-scripts/`](modmax-scripts/); `mm1d.py` is the core module. Full tables: [`modmax-scripts/refinement_results.md`](modmax-scripts/refinement_results.md).
Setup as in the report: L = 120, T = 50, Gaussians of width 3 at z = 35 and 85, unit |B| amplitude.

### 4.1 Mesh refinement of the four cases (energy loss in %)

LF1 = Lax-Friedrichs at CFL 1 (staggered Godunov; exact inside each linear phase, so the only error is at the
shocks). MUSCL = the report's scheme (minmod, Rusanov flux, Heun, CFL 0.4). LF = first-order Rusanov at CFL 0.45.
LW = Richtmyer Lax-Wendroff, CFL 0.8.

gamma = 0.3, same sign, kappa = 1 (closed form 4.93681):

| N | 6000 | 12000 | 24000 | 48000 | 96000 | 192000 |
|---|---:|---:|---:|---:|---:|---:|
| LF1 | 4.98845 | 4.97069 | 4.95270 | 4.94268 | 4.94112 | 4.93896 |
| MUSCL | 6.03869 | 5.59641 | 5.34115 | 5.18761 | 5.09333 | |
| LF | 13.15547 | 9.75678 | 7.77816 | 6.64111 | 5.98314 | |
| LW | 5.68828 | 5.54057 | 5.46078 | 5.43606 | | |

gamma = 0.3, opposite sign, kappa = e^g (closed form 14.60560):

| N | 6000 | 12000 | 24000 | 48000 | 96000 | 192000 |
|---|---:|---:|---:|---:|---:|---:|
| LF1 | 14.74933 | 14.66706 | 14.64461 | 14.62313 | 14.61377 | 14.61022 |
| MUSCL | 16.89438 | 16.02231 | 15.49262 | 15.16367 | 14.95737 | |
| LF | 25.36028 | 21.45258 | 18.98150 | 17.43760 | 16.46711 | |
| LW | 12.07974 | 12.04965 | 11.91133 | 11.86903 | | |

gamma = 0.05, same sign, kappa = 1 (closed form 0.21628):

| N | 6000 | 12000 | 24000 | 48000 | 96000 | 192000 |
|---|---:|---:|---:|---:|---:|---:|
| LF1 | 0.22054 | 0.21831 | 0.21710 | 0.21680 | 0.21651 | 0.21639 |
| MUSCL | 0.33181 | 0.27012 | 0.24513 | 0.23304 | 0.22643 | |
| LW | 0.22971 | 0.22386 | 0.22151 | 0.21956 | | |

gamma = 0.05, opposite sign, kappa = e^g (closed form 0.75123):

| N | 6000 | 12000 | 24000 | 48000 | 96000 | 192000 |
|---|---:|---:|---:|---:|---:|---:|
| LF1 | 0.76024 | 0.75793 | 0.75457 | 0.75290 | 0.75206 | 0.75163 |
| MUSCL | 0.97066 | 0.87305 | 0.82432 | 0.79663 | 0.77983 | |
| LW | 0.64560 | 0.64237 | 0.63375 | 0.61647 | | |

Matched cases (same sign kappa = e^g; opposite sign kappa = e^-g), both gammas: LF1 0.00000 % at every N (profile error
1e-14); MUSCL 0.0442, 0.0109, 0.0027, 0.0007 % (second order, pure scheme error); LW below 1e-5 % at g = 0.3.

Reading:

- The three dissipative schemes converge to the closed-form Lax values. LF1 is first order (profile L1 error
  4e-5 to 7e-5 at N = 192000). MUSCL converges at order about 0.7, not 2, because the solution has shocks; Aitken
  extrapolation of its last three points gives 4.943, 14.610, 0.2184, 0.7539.
- **The report's numbers (MUSCL, N = 12000) are under-resolved**: 5.60 vs 4.94 (+13 %), 16.02 vs 14.61 (+10 %),
  0.270 vs 0.216 (+25 %), 0.873 vs 0.751 (+16 %).
- The loss is not an artefact of one dissipative scheme. It is also not scheme-independent: see 4.2.
- Outgoing kappa is on the band edge in all runs (1.34986 / 0.74082 at g = 0.3); peak |B| matches the closed form
  (0.87041, 1.41106).
- The loss depends on pulse shape (square pulses: (1-x)/2 = 13.0 % at g = 0.3, kappa = 1), so no single percentage
  characterises a gamma.

### 4.2 Independent scheme without built-in viscosity

Lax-Wendroff converges, but not to the Lax solution: its final profiles stay at relative L1 distance 0.15 (same
sign) and 0.11 (opposite sign) from the closed form at every N, with losses about 5.44 % and 11.87 % at g = 0.3. For
the opposite-sign band-edge case its outgoing pulse carries a resolution-independent precursor of the other
polarity (B = -0.070 at z = 88 at N = 12000 and 24000) that the Lax solution does not have. During the same-sign
collision its discrete energy rises to 1.13 E0 before falling, which is what a non-convex energy allows.

A centred, energy-conserving lattice (RK4) is unusable: a single band-edge pulse (kappa = e^+-g) breaks up into
grid noise (total variation of B 633 and 410 instead of 2 at N = 12000), while a kappa = 1 pulse propagates cleanly
(`lattice_test.py`). So a conservative discretisation does not even propagate the published plane waves stably.
That is a warning about the band edge, not evidence for any loss figure.

### 4.3 Riemann-problem numerics (`riemann_numerics.py`, step data, T = 8)

LF1, MUSCL and resolved viscosity (eps = 0.02, 0.01; four viscosity matrices) reproduce the Lax speeds and middle
states of 3.3 (speeds -0.7408 and -0.5488; middle 2.34986 and 2.82212). LW: Lax speed with oscillations for interior
data; for band-edge opposite-sign data a precursor at speed -0.997 and a main jump near -0.45 to -0.50 with middle
B about 2.79 to 2.80, i.e. a non-Lax member of the family of 3.4.

### 4.4 The Lax solution can gain energy (`gain_test.py`)

Strong right-mover (kappa = e^-g, amplitude 1) against weak left-mover (kappa = e^g, amplitude a), same-sign E.
Energy change of the field (negative loss = gain):

| gamma | a | closed form | LF1 | MUSCL |
|---|---:|---:|---:|---:|
| 0.3 | 0.02 | -0.1885 % | -0.1888 | -0.1941 |
| 0.3 | 0.10 | -2.036 % | -2.039 | -2.180 |
| 0.3 | 0.1446 | **-2.540 %** | -2.544 | -2.650 |
| 0.3 | 0.30 | +3.757 % | | |
| 0.3 | 1.00 | +5.968 % | | |
| 1.0 | 0.2394 | **-26.11 %** | -26.15 | -27.74 |
| 0.05 | 0.0299 | -0.0709 % | -0.0710 | |

In the gain cases the weak pulse is absorbed completely. The Riemann version (a = 0.1): shock speed +0.385738,
energy defect +0.023493, momentum defect +0.060904.

The gain is not a band-edge peculiarity (`gain_interior.py`, g = 0.3, same-sign E, closed form / LF1 at N = 12000):
kappa_r = 0.8, kappa_l = 1.3, a = 0.1347: -1.930 % / -1.936 %; kappa_r = 0.9, kappa_l = 1.2, a = 0.1147: -1.140 % / -1.143 %;
kappa_r = kappa_l = 1, a = 0.0923: -0.562 % / -0.564 %. So even two pulses of the same kappa gain energy when one is
weak: the converted part of the strong pulse is amplified by (1+x)^2/(4x) > 1, first order in a, while the weak
pulse's own energy is second order. A selection rule that creates field energy from nothing in a closed vacuum
theory is not a physical dissipation mechanism.

### 4.5 Oscillating packets (`packets.py`, `packets_control.py`)

Gaussian envelope (width 3) times a sine, both packets with the same kappa. LF1 transports a single packet with
zero loss (control); MUSCL loses 0.8 to 7.9 % on a single packet at N = 12000, so the report's scheme should not be
used for oscillating data at that resolution. Collision losses with LF1 (N = 12000 / 48000):

| gamma | kappa | wavelength 4 | wavelength 2 |
|---|---|---:|---:|
| 0.3 | e^g | 59.88 / 59.53 % | 87.94 / 87.69 % |
| 0.3 | 1 | 59.93 / 59.69 % | 88.39 / 88.09 % |
| 0.05 | e^g | 10.51 / 10.39 % | 23.95 / 23.53 % |
| 0.05 | 1 | 10.56 / 10.45 % | 23.99 / 23.58 % |

The sign of E1 E2 alternates, so no kappa is matched, and the Lax loss grows with the number of cycles: two
counter-propagating wave trains would annihilate each other. Nothing like this is expected of a conservative
theory; it shows how strong the selection rule's assumption is. (Two resolutions, one convergent scheme only.
The kappa = e^g rows rely on exactly aligned polarisations and inherit the caveat of 4.7.)

### 4.6 Published H versus convex hull

See 2: with the published expression used beyond the bound the evolution is unstable and non-convergent.

### 4.7 Full transverse (4-component) system: relative polarisation angle (`mm4.py`, `mm4_riemann.py`, `mm4_interior.py`)

U = (Dx, Dy, Bx, By), convex-hull H, two pulses whose polarisations differ by alpha (alpha = 0: same-sign case,
alpha = pi: opposite-sign case). The code reproduces the 2-component numbers at alpha = 0 and pi to all printed
digits. gamma = 0.3, loss in %:

Band-edge pulses, kappa = e^g (the published plane waves):

| alpha/pi | MUSCL 6000 | 12000 | 24000 | LF1 12000 | LF1 48000 |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.0442 | 0.0109 | 0.0027 | 0.0000 | 0.0000 |
| 0.25 | 0.5025 | 0.2941 | 0.1803 | 0.1613 | 0.0804 |
| 0.5 | 1.8309 | 1.1409 | 0.7197 | 0.7184 | 0.3591 |
| 0.75 | 4.2545 | 2.7054 | 1.7288 | 2.0963 | 1.0557 |
| 0.9 | 7.3723 | 4.8032 | 3.1194 | 4.4871 | 2.2966 |
| 0.97 | 12.5277 | 8.5952 | 5.7756 | 8.7915 | 4.6912 |
| 0.99 | 16.7554 | 13.6268 | 9.7600 | 13.3179 | 8.0363 |
| 0.999 | 16.8945 | 16.0226 | 15.4935 | 14.6682 | 14.5567 |
| 1 | 16.8944 | 16.0223 | 15.4926 | 14.6671 | 14.6231 |

Interior pulses, kappa = 1: 6.0387, 5.5964, 5.3412 (MUSCL) and 4.9707, 4.9427 (LF1) at **every** alpha, identical
to the 2-component values. (For kappa = 1 all alpha are related by a duality rotation plus a spatial rotation, so
this is a symmetry check of the code as well as a result.)

Reading:

- For 0 < alpha < pi the band-edge loss is not converged and falls like N^(-1/2) (LF1 halves when N is quadrupled).
  Aitken limits of the MUSCL columns are 0.04, 0.06, 0.06, -0.08 % for alpha/pi = 0.25, 0.5, 0.75, 0.9: consistent
  with **zero loss**. N^(-1/2) is the signature of smeared contact discontinuities, not of shocks.
- The 4-component Riemann problem shows why (`mm4_riemann.py`, T = 8). At alpha = pi/2, N = 32000 the solution is
  U_L | front at -1 | (2.685, 0; 0, 0.011), tending to the purely electric state (2 e^g, 0; 0, 0) = (2.6997, 0; 0, 0)
  | front between z/t = -0.78 and -0.70, i.e. at -e^-g = -0.7408 | uniform middle state e^g (1, 1; 1, 1) with D parallel
  to B. The energy deficit falls from 1.12 % (N = 4000) to 0.41 % (N = 32000). This is the conserving pattern of 3.4
  (light front plus a front at the birefringent speed e^-g), not the Lax shock at e^-2g.
- At alpha = 0.99 pi the state behind the light front runs along the delta-family of 3.4 (e.g. (2.002, 0.517), then
  (2.395, 0.226)), the middle B is 2.720 to 2.724 instead of the Lax 2.822, and the deficit falls from 12.7 % to
  7.0 % between N = 4000 and 32000. At alpha = pi exactly it stays at the Lax solution.
- So the 2-component Lax shock between phases I and II behaves like a coplanar intermediate shock in MHD: it
  exists in the planar system, and it is destroyed by any out-of-plane component, the faster the smaller the
  viscosity. The limits "viscosity to zero" and "alpha to pi" do not commute. The physically relevant order
  (no viscosity in vacuum, polarisation never exactly aligned) gives the conserving solution.
- **Consequence: the headline 16 % (converged 14.6 %) loss for colliding published plane waves is an artefact of
  the 2-component truncation.** What the full system suggests for those waves is a conservative collision that is
  not a superposition: the pulses emerge with changed polarisation states (outgoing |D|/|B| = 1.02 at alpha = pi/2
  instead of 1.35), in line with BLST's remark that waves superpose only for equal n and theta.

Interior-null pulses not related by symmetry (`mm4_interior.py`, LF1, N = 6000 / 24000 / 96000, gamma = 0.3):

| kappa_r, kappa_l | alpha = 0 | 0.3 pi | 0.5 pi | 0.8 pi | pi |
|---|---|---|---|---|---|
| 1.2, 1.2 | 1.0187 / 1.0056 / 1.0023 | 1.3439 / 1.1703 / 1.0846 | 2.0236 / 1.5077 / 1.2537 | 4.6533 / 2.8508 / 1.9310 | 10.6354 / 10.5367 / 10.5165 |
| 1.0, 1.2 | 2.8890 / 2.8574 / 2.8511 | 3.0640 / 2.9448 / 2.8941 | 3.4134 / 3.1209 / 2.9826 | 4.7726 / 3.8174 / 3.3356 | 7.8318 / 7.7631 / 7.7449 |
| 0.9, 1.3 | 3.6388 / 3.6071 / 3.5986 | 2.3447 / 1.7286 / 1.4169 | 2.1102 / 1.6045 / 1.3543 | 3.1211 / 2.1312 / 1.6227 | 7.9065 / 7.8678 / 7.8510 |

2-component closed form for the aligned cases (same sign / opposite sign): 1.0013 / 10.5097, 2.8486 / 7.7394,
3.5956 / 7.8463, which the alpha = 0 and alpha = pi columns reproduce. Aitken limits of the intermediate columns:
1.00, 1.01, 0.97 (first row), 2.86, 2.86, 2.85 (second), 1.10, 1.11, 1.09 (third).

- For interior pulses the loss does **not** go away. For every 0 < alpha < pi it converges (again like N^(-1/2)) to
  a non-zero value that does not depend on alpha.
- That value equals the smaller aligned value in the first two rows and lies below both aligned values in the
  third (1.10 % against 3.60 % and 7.85 %), where the two pulses sit near different band edges. The aligned
  2-component figures are therefore upper bounds and special cases, not generic values.
- Together with the band-edge table: under the viscous rule, pulses on the boundary of the published domain
  collide without loss, and the loss grows with how far inside the null region the data are placed.

### 4.8 Is the null interior ever entered from the published domain? (`invariance_test.py`)

Random piecewise-constant data with every state in I, II or on a band edge (2-state and 8-state, 400 samples per
gamma, g = 0.3 and 1.0), LF1, N = 1000, 4000, 16000. Largest length ever occupied by states strictly inside the null
region: 4 cells (2-state) and at most 10 cells (8-state) at every N, i.e. it scales like 1/N. Only numerical shock layers
pass through the null interior; no plateau ever forms there.

So, for the viscous dynamics in 1+1D, the published convex domain is invariant. This is a dynamical answer, in a
restricted setting, to Russo and Townsend's "is this restriction consistent?". It also means the report's
interior-kappa waves cannot be made by colliding or otherwise evolving admissible Lagrangian data; they have to be
put in as initial data.

---

## 5. Is the dissipation a legitimate prediction?

No. Summary of the reasoning:

1. **Mathematically** the Riemann problem of the convexified 2-component system has a unique solution under the Lax
   or vanishing-viscosity criterion and it is the one the report simulated. That part is legitimate and now exact.
2. **But the criterion is imported.** ModMax is a closed, Lorentz- and conformally invariant Lagrangian theory. It
   has no viscosity, no length scale for a shock thickness, and no second sector to receive energy. Viscosity
   breaks Lorentz invariance; its limit keeps a memory of that through the spacelike defect K (s, 1).
3. **The usual justification is missing.** Viscous limits are trusted when the energy is a convex entropy. Here it
   is not, and the consequences are visible: energy gain (4.4), a continuum of energy-admissible solutions (3.4),
   a dispersive scheme converging elsewhere (4.2).
4. **The action principle points the other way.** Stationarity with respect to the position of a discontinuity
   requires K = 0. A conserving solution exists for band-edge data and is the one selected by the full transverse
   system (4.7).
5. **Where the loss is unavoidable, the data are not ModMax data.** Interior-null pulses have no conserving
   piecewise-constant solution. But those states violate the convexity bound, are excluded by BLST and
   Russo-Townsend, and are never generated dynamically (4.8). Accepting them is an extension of the theory (the BB
   sector with multipliers inside the unit disc), and for that extension the equations alone do not determine the
   evolution after two pulses meet.

Analogy that a referee will reach for: phase boundaries in elastic bars and van der Waals fluids. There the
conservation laws are equally insufficient, and an extra constitutive statement (a kinetic relation) is needed;
viscosity alone and viscosity plus capillarity give different answers. The report has, in effect, chosen one
kinetic relation without saying so.

---

## 6. What is solid and what is not

**Solid**

- Two-branch Hamiltonian as the Legendre-Fenchel conjugate (proof; 1e-15 numerics).
- The 1D piecewise-linear law; rigid advection of any profile in the null phase.
- Exact superposition in the two matched cases; no superposition otherwise.
- Existence, uniqueness (under Lax) and closed form of the viscous collision solution; three dissipative schemes
  and four viscosity matrices agree; converged losses 4.937 % / 14.606 % (g = 0.3) and 0.2163 % / 0.7512 % (g = 0.05)
  for the report's Gaussians.
- kappa reset to the band edge in that solution.
- The identity energy defect = s x momentum defect.
- Instability of evolution with the published expression beyond the bound.
- Invariance of the published domain under the viscous dynamics (numerical, 1+1D, 800 samples).

**Not solid**

- "ModMax predicts dissipative collisions." Selection-rule dependent; see 5.
- The 16 % figure for published plane waves: not robust to polarisation angle (4.7).
- The printed loss figures: under-resolved by 10 to 25 %.
- Physical status of interior-kappa waves: correct solutions of the convexified equations, outside the published
  theory, dynamically unreachable from inside it.
- Novelty of "non-unique D on null waves" and of the birefringence bound: both in print.
- The bipolar-pulse figures of the report (21.96 %, 5.27 %): I reproduced them at N = 12000 with the original
  script but did not refine them; given 4.5 they should not be quoted.

**Apparently new (not found in the literature searched)**

- The explicit statement that the conjugate Hamiltonian is |D x B| on the open region, i.e. the convex-hull reading
  of the bound, and its identification with the |psi| <= 1 part of the LMSS null sector.
- The piecewise-linear 1+1D reduction and its exact Riemann solution, including the closed-form collision.
- The one-parameter family of weak solutions for band-edge data with an exactly conserving member built from a
  light front and a front at the birefringent speed e^-g.
- The polarisation-angle result: conservative, non-superposing collisions of the published plane waves, and the
  intermediate-shock character of the aligned case.
- The numerical invariance of the convex domain.

---

## 7. Changes the report needs

1. Replace "5.6-16 % energy loss" by: "the vanishing-viscosity solution of the convexified 2-component system loses
   4.94 % (same-sign, kappa = 1) and 14.61 % (opposite-sign, kappa = e^g) for these Gaussians at g = 0.3; 0.216 % and
   0.751 % at g = 0.05", and state that this is a selection rule, not a derived prediction.
2. State that the opposite-sign band-edge loss disappears for any polarisation misalignment in the transverse
   system and that an energy-momentum-conserving solution exists.
3. Cite BLST, Sorokin, LMSS, Russo-Townsend for the bound, the BB null sector and the ambiguity range; cite Sorokin
   for n = e^g and gamma <= 3e-22; cite Diaz-Rubio for shocks and viscous loss in 1+1D ModMax.
4. Say plainly that states with s < p cosh g are outside the domain the literature allows, and that they are not
   generated from inside it.
5. Drop the bipolar numbers or redo them with a scheme that transports oscillating data without loss.

---

## 8. Not checked, or weak

- Literature coverage limits: see 1.4.
- The 4-component claims rest on two dissipative schemes; zero loss for band-edge pulses at 0 < alpha < pi is an
  extrapolation (N^(-1/2) convergence, limits within 0.1 % of zero), not a proof, and the interior limits are
  three-point extrapolations good to about 0.03 %. I did not prove that the front at e^-g is a
  linearly degenerate (contact) wave of the 4-component system, and did not run gamma = 0.05 or a dispersive scheme
  there.
- The invariance test is 2-component only.
- Non-uniqueness for interior-null data under the energy inequality alone was not enumerated; only the Lax
  solution and the impossibility of a conserving piecewise-constant solution were established.
- `published_H_test.py` finished only its g = 0.3 rows (time limit).
- No 3+1D or oblique-incidence analysis. Nothing here addresses whether a regularised smooth Lagrangian (for
  example sqrt(S^2+P^2+eps^2)) selects the same limits.
- Background references quoted from memory, not re-read today: Abeyaratne and Knowles on kinetic relations (Arch.
  Ration. Mech. Anal. 114 (1991) 119), LeFloch's monograph on nonclassical shocks (Birkhauser 2002), Wu and
  Brio-Wu on MHD intermediate shocks (Geophys. Res. Lett. 14 (1987) 668; J. Comput. Phys. 75 (1988) 400), Boillat
  on exceptional nonlinear electrodynamics (J. Math. Phys. 11 (1970) 941).

---

## 9. Files in `modmax-scripts/`

| File | Purpose |
|---|---|
| `mm1d.py` | constitutive law, schemes (MUSCL, LF, LW, resolved viscosity, centred lattice), closed-form collision |
| `refine.py`, `make_tables.py`, `refinement_results.md` | mesh refinement driver, table maker, full results |
| `riemann.py` | Rankine-Hugoniot census, defect identity, Lax solution, non-uniqueness family |
| `riemann_numerics.py`, `riemann_I_II.py` | which Riemann solution each scheme and viscosity matrix selects |
| `gain_test.py`, `gain_interior.py` | energy gain of the Lax solution for unequal pulses |
| `packets.py`, `packets_control.py` | oscillating packets and single-packet control |
| `legendre_check.py` | Legendre-Fenchel check in 3D |
| `published_H_test.py`, `lattice_test.py` | published expression beyond the bound; conservative lattice |
| `mm4.py`, `mm4_riemann.py`, `mm4_interior.py` | 4-component transverse system, polarisation angle |
| `invariance_test.py` | is the null interior entered from the published domain |
| `modmax1d.py`, `modmax1d_b.py`, `modmax_legendre.py` | unmodified copies of the scripts used for the original report |

Run with Python 3 plus numpy and scipy, from inside `modmax-scripts/`. Scripts import `mm1d`, `riemann`, `mm4` from that folder.
`refine.py <out.jsonl>` writes JSON lines; `make_tables.py <out.jsonl> <out.md>` converts them.
