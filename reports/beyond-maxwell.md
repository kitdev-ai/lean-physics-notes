# Auditing Maxwell uncovers provable, testable frontiers

> **Status of this report (added for publication).** Claims are labelled **[E]** established, **[AR]** active research, **[MS]** mathematical speculation, **[U]** unsupported, and **[Team]** for the authors' own derivations; see the section "What remains unverified". The ModMax collision claims in *Project 3* were later re-checked and the "dissipative collisions" statement does **not** survive as a physical prediction, and the quoted loss figures are under-resolved; read [`modmax-null-phase.md`](modmax-null-phase.md) before relying on that section. The Lean appendix depends on a companion project that is not part of this repository and was compiled with Lean 4.37.0.

**Nothing was deleted from Maxwell's theory, and no free-space "scalar wave" survives mathematical or experimental scrutiny, yet the audit that establishes this exposes several real openings where a small team can prove or measure something new.** The Heaviside–Hertz recasting of 1884–90 changed the variables and the ontology (potentials, ether, where energy sits) while leaving every solution intact, and the "lost quaternion physics" story has no basis in the primary texts. Scalar and longitudinal vacuum waves fail three independent tests: gauge invariance removes them from standard theory, local charge conservation switches them off inside "extended electrodynamics", and their Noether energy is indefinite. This synthesis went beyond the research notes and checked the key derivations directly. A Lean 4 proof, compiled against the team's Mathlib build, shows that Maxwell's 1865 equations (A), (C), (G) and (H), with the signs as transcribed, force ∂e/∂t = 0 and ∇·J = 0, the defect Maxwell repaired by reversing one sign in 1873. A second Lean proof shows the extended-theory scalar field obeys □C = μ₀(∂ρ/∂t + ∇·J), and a simulation confirms that only a charge-violating source radiates a longitudinal 1/r field. The live frontiers lie elsewhere: a 4.8σ cosmic-birefringence hint, laboratory vacuum birefringence still undetected after a 25-year flagship effort, an electric Aharonov–Bohm experiment never performed in its original form, optical photonic time crystals, and classification problems in conservation laws and boundary conditions. The report ends with 46 open questions, a ranked list of ten discovery opportunities and three proof-of-concept projects, one of which (a hidden "null phase" of ModMax electrodynamics in which colliding waves dissipate) is a candidate new result that still needs a literature check.

Four labels are used throughout, as the brief requires. **[E]** marks established science, **[AR]** active research, **[MS]** mathematical speculation (internally consistent, not tied to a confirmed observation) and **[U]** unsupported claims. **[Team]** marks a derivation or computation done for this report and not taken from a source; each one states how it was checked. Claims that the research notes flag as unverified are repeated as unverified here and collected in a closing section.

## Heaviside changed the variables, not the physics

### The 1865 system is eight vector relations, not twenty laws

Part III of "A Dynamical Theory of the Electromagnetic Field" lists eight lettered groups, six of them three-component, which gives **6×3 + 2 = 20 equations in 20 unknowns**. The unknowns are the electromagnetic momentum (F, G, H), magnetic intensity (α, β, γ), electromotive force (P, Q, R), conduction current (p, q, r), displacement (f, g, h), total current (p′, q′, r′), free electricity e and electric potential Ψ. The equations are written in Cartesian components and contain no quaternions ([Wikisource, 1865 Part III](https://en.wikisource.org/wiki/A_Dynamical_Theory_of_the_Electromagnetic_Field/Part_III)). The vector potential heads Maxwell's list of variables ([Jackson & Okun 2001](https://arxiv.org/abs/hep-ph/0012061)).

| Group | Maxwell's 1865 form (one line of each triple) | Modern reading | Fate in the four-equation form |
|---|---|---|---|
| (A) Total currents | p′ = p + df/dt | J_tot = J + ∂D/∂t | Absorbed into Ampère–Maxwell |
| (B) Magnetic force | μα = dH/dy − dG/dz | B = ∇×A | A eliminated; survives as ∇·B = 0 |
| (C) Currents | dγ/dy − dβ/dz = 4πp′ | ∇×H = 4πJ_tot | Ampère–Maxwell law |
| (D) Electromotive force | P = μ(γ dy/dt − β dz/dt) − dF/dt − dΨ/dx | E = v×B − ∂A/∂t − ∇Ψ | Curl gives Faraday's law; v×B becomes the Lorentz force |
| (E) Electric elasticity | P = kf | E ∝ D | Constitutive relation |
| (F) Resistance | P = −ρp (sign as transcribed) | Ohm's law | Constitutive relation |
| (G) Free electricity | e + df/dx + dg/dy + dh/dz = 0 | e = −∇·D | Gauss's law, with the sign reversed |
| (H) Continuity | de/dt + dp/dx + dq/dy + dr/dz = 0 | ∂ρ/∂t + ∇·J = 0 | A consequence, no longer an axiom |

Two of the modern four equations never appear as separate statements in 1865 or 1873. Faraday's law ∇×E = −∂B/∂t is implicit in (B) and (D), and ∇·B = 0 is implicit in B = ∇×A; Heaviside obtained his "new fundamental equation" by setting v = 0 in the electromotive-force equation and taking the curl ([Bain, NYU notes after Hunt](https://research.engineering.nyu.edu/~jbain/histlight/lectures/13.Maxwell%27s_Equ_EM_Waves.pdf)). The team's companion Lean project `maxwell-lean` (not included in this repository) already proves exactly this step from (B) and (D), including the moving-conductor form ∇×E = ∇×(v×B) − ∂B/∂t. The count of twenty is therefore an artefact of component notation. In vector terms the system is about eight relations, and three of them, (A), (E) and (F), are definitions or material laws.

The 1873 *Treatise* expands the list to twelve groups, (A) to (L). It adds a mechanical-force equation with terms for electric and magnetic charge, magnetization 𝔅 = ℌ + 4π𝔍, Ohm's law in conductivity form, surface charge, and a permeability that may be a linear vector operator. It also **reverses the sign of the charge equation to the modern ρ = +∇·D** and supplies a quaternion summary in Art. 618 that includes the condition S.∇𝔄 = 0 ([Wikisource, Treatise Part IV Ch. IX](https://en.wikisource.org/wiki/A_Treatise_on_Electricity_and_Magnetism/Part_IV/Chapter_IX)).

### The 1865 signs freeze the charge, and the 1873 fix leaves one function free

The sign change between 1865 and 1873 is more than a convention. Taking the divergence of (C) and using (A) gives ∇·J + ∂(∇·D)/∂t = 0. With the 1865 sign e = −∇·D this reads ∇·J = +∂e/∂t, while (H) demands ∇·J = −∂e/∂t. Together they force

```
∇·J = 0   and   ∂e/∂t = 0        (1865 signs as transcribed)
```

so the literal 1865 system allows no charge density to change anywhere. With the Treatise sign ρ = +∇·D the same two lines give ∂ρ/∂t + ∇·J = 0 identically, so continuity becomes a theorem and equation (H) is redundant. **[Team]** Both statements were checked symbolically and then proved in Lean 4 (v4.37 with the project's Mathlib), with no `sorry` and only the three standard axioms; the theorems are `charge_frozen_1865` and `continuity_of_treatise_sign` in the appendix. The result is conditional on the transcription: the notes record that the Wikisource typesetting is garbled in places, that one term of (C) had to be reconstructed, and that the minus sign in (F) was not checked against the *Philosophical Transactions* scan ([Wikisource, 1865 Part III](https://en.wikisource.org/wiki/A_Dynamical_Theory_of_the_Electromagnetic_Field/Part_III)). Historians have very likely noticed the inconsistency; the notes contain no reference to it, so its novelty is unverified. What is new here is the machine-checked form.

The same audit explains the counting. Once (H) is redundant, the twenty unknowns are constrained by nineteen independent relations, and the function left free is naturally read as the gauge function; this is a counting argument that Project 1 below would make rigorous. Maxwell handled it by hand: he preferred ∇·A = 0 and wrote in Art. 616 that the function χ in A = A′ − ∇χ "is not related to any physical phenomenon", an early explicit statement of gauge invariance that omits the accompanying change of the scalar potential ([Jackson & Okun 2001](https://arxiv.org/abs/hep-ph/0012061)). **[Team]** The omission is checkable: Lean theorem `emf_gauge_vector_only` shows that shifting A alone changes Maxwell's electromotive force (D) by −∇(∂χ/∂t), and `emf_gauge_invariant` shows that (D) is invariant, for any conductor velocity, once Ψ ↦ Ψ − ∂χ/∂t is added. A related sign problem appears in the energy balance. Equations (C), (E) and the derived Faraday law give ∂/∂t[μH²/8π + kD²/2] + ∇·(E×H)/4π = −E·J, and with (F) exactly as transcribed (P = −ρp) the right side is +ρJ², a conductor that feeds the field. That either confirms a second sign slip or exposes a transcription error, which is why the scan check comes first in the first proof-of-concept project.

### Energy flow, not censorship, drove the recasting

For Maxwell the vector potential was the central dynamical quantity, named "electromagnetic momentum" by analogy with F = dp/dt, an analogy he called "illustrative, not explanatory" ([Jackson & Okun 2001](https://arxiv.org/abs/hep-ph/0012061)). His Coulomb-gauge choice made Ψ respond instantaneously to charge. In deriving waves he argued that ∇²ψ "is independent of t" and concluded "we may therefore leave J and ψ out of account in considering wave disturbances" ([Bain, NYU notes after Hunt](https://research.engineering.nyu.edu/~jbain/histlight/lectures/13.Maxwell%27s_Equ_EM_Waves.pdf)). Ludvig Lorenz wrote retarded potentials, equivalent field equations and the condition ∇·A + (1/c)∂φ/∂t = 0 in 1867, more than 25 years before Lorentz. Maxwell rejected retarded potentials in 1868 on the ground that action and reaction would fail, an objection that dissolves once field momentum is counted, and Lorenz's name had left the mainstream by 1900 ([Jackson & Okun 2001](https://arxiv.org/abs/hep-ph/0012061)).

Heaviside's motive was the "principle of activity". He found it "impossible" to form the energy equation directly from Maxwell's potential-based equations, while his remodelled pair ∇×H = ε∂E/∂t and −∇×E = μ∂H/∂t gives dW/dt = −∇·(E×H) at once, which is Poynting's 1884 result. He described this as "abolishing ψ and A altogether" ([Bain, NYU notes after Hunt](https://research.engineering.nyu.edu/~jbain/histlight/lectures/13.Maxwell%27s_Equ_EM_Waves.pdf)). His "duplex" equations deliberately added a fictitious magnetic charge and magnetic conductivity for symmetry, of which he said "the property is non-existent, so far as I know", and he then used the analogy to reach the distortionless-line condition ([Bain, NYU notes after Hunt](https://research.engineering.nyu.edu/~jbain/histlight/lectures/13.Maxwell%27s_Equ_EM_Waves.pdf)). Hertz derived wave equations for the potentials in 1884 and put fields first in 1890; his field-only formalism "was gauge invariant, by definition" ([Jackson & Okun 2001](https://arxiv.org/abs/hep-ph/0012061)). FitzGerald in 1888 replaced ∇·A = 0 with ∇·A = −dψ/dt because in his ether model "there can be no instantaneous propagation of anything" ([Bain, NYU notes after Hunt](https://research.engineering.nyu.edu/~jbain/histlight/lectures/13.Maxwell%27s_Equ_EM_Waves.pdf)).

The displacement current has a parallel history. Siegel's reconstruction ties its 1861–62 introduction to the elasticity of the molecular-vortex cells, where the new term is the flux of idle-wheel particles under elastic deformation, and Wikipedia's account notes that Maxwell's derivation "is unrelated to the modern derivation" from Ampère's law plus continuity ([Siegel, Cambridge](https://www.cambridge.org/core/books/innovation-in-maxwells-electromagnetic-theory/introduction-of-the-displacement-current/75F6EC5EC7DE6FFF3575F233075F4E3D); [Wikipedia, Displacement current](https://en.wikipedia.org/wiki/Displacement_current)). Maxwell's v×B term passed into Hertz's 1890 moving-body equations, which assumed the ether moves with matter, then into Lorentz's stationary-ether electron theory from 1892, and finally into Einstein's 1905 reinterpretation ([Darrigol, Séminaire Poincaré](https://seminaire-poincare.pages.math.cnrs.fr/darrigol2.pdf)).

### What was set aside came back as gauge theory, duality and metamaterials

The scholarly picture in the sources consulted is a reformulation and partial reinterpretation, not a truncation. The mechanical ether, Maxwell's view of charge as a discontinuity of displacement, and the dragged-ether treatment of moving bodies were dropped and never revived. Three other items were set aside and later returned. Potentials as primary objects came back through Fock's 1926 gauge invariance, Weyl's 1929 "Eichinvarianz", Yang–Mills theory and the Aharonov–Bohm effect ([Jackson & Okun 2001](https://arxiv.org/abs/hep-ph/0012061); [Arianrhod 2025](https://connectsci.au/news/news-parent/3386/The-legend-of-Maxwell-s-equations)). The Lagrangian "dynamical" framing came back in field theory, and Lorenz's retarded potentials came back with his credit restored. Several overlooked ideas in the originals map onto modern research programmes, and this mapping is an interpretation of this report, not of the historians. The Treatise's force equation already carries a magnetic-charge term m∇Ω, and Heaviside's magnetic conductivity anticipates duality symmetry and the artificial "perfect electromagnetic conductor" boundaries discussed below. The operator-valued permeability in group (L) anticipates anisotropic media. Maxwell's "electromagnetic momentum" matches the canonical momentum p + eA/c of Hamiltonian dynamics ([Jackson & Okun 2001](https://arxiv.org/abs/hep-ph/0012061)).

The popular claims that Heaviside removed scalar waves or "Tesla physics", or that quaternion Maxwell equations contain extra physics, trace to Thomas Bearden and similar authors and not to historical sources ([Bearden text](https://studfile.net/preview/21523401/)). **[U]** The scalar part of Maxwell's quaternion expressions corresponds to ∇·A, which Maxwell himself set to zero, and to the two divergence equations, which Heaviside kept. Quaternion rewritings are changes of notation unless new terms are added ([arXiv:math-ph/0307038](https://arxiv.org/abs/math-ph/0307038)). The notes found no peer-reviewed historical article that refutes Bearden by name; the refutation rests on the primary text and on mainstream physics.

## Scalar waves fail on gauge, charge and energy

### In standard theory the extra modes are gauge, and that is a theorem

The four-potential has scalar and longitudinal components, and in Lorenz gauge they obey wave equations. They are not physical degrees of freedom. In Gupta–Bleuler quantization the time-like photon states have negative norm, the Lorenz condition is imposed on states, and the surviving scalar-plus-longitudinal combinations have zero norm and "turn out to be none other than the gauge degrees of freedom", leaving two transverse polarizations ([Gupta–Bleuler formalism](https://en.wikipedia.org/wiki/Gupta%E2%80%93Bleuler_formalism)). **[E]** The Coulomb-gauge scalar potential is instantaneous, but Jackson's explicit gauge function shows that the fields are the same causal, retarded fields in every gauge, because the instantaneous part of the vector potential cancels the instantaneous scalar potential in E ([Jackson 2002](https://arxiv.org/abs/physics/0204034)). **[E]** A peer-reviewed analysis states the conclusion directly: with conserved currents, scalar electromagnetic waves cannot exist, and longitudinal waves are often misidentified as scalar waves ([arXiv:1601.08223](https://arxiv.org/pdf/1601.08223)). Reading potentials as carriers of faster-than-light or stand-alone signals misreads gauge freedom. **[U]**

### Longitudinal fields are real wherever there is structure or matter

A single plane wave in vacuum has k·E = 0. Every other field configuration has field components along its mean direction of travel, and these are measured and used. A tightly focused radially polarized beam forms a strong on-axis longitudinal field with a **focal spot of 0.16λ² against 0.26λ² for linear polarization** ([Dorn, Quabis & Leuchs 2003](https://arxiv.org/abs/physics/0310007)). That field has accelerated electrons directly, with "multi-GeV/m" gradients reported for non-relativistic electrons and few-MeV electrons with about 200 pC from a plasma-mirror experiment ([Carbajo et al.](https://arxiv.org/pdf/1501.05101); [PRX 10, 041064](https://link.aps.org/doi/10.1103/PhysRevX.10.041064)). **[E] for the fields, [AR] for the applications.** Waveguide TM modes, evanescent waves and dipole near fields are textbook cases of the same thing, and none is a new radiation channel: the radial field of a radiating dipole falls as 1/r² and 1/r³ with no 1/r term. That missing 1/r term is the sharpest discriminator available, and the experiment below is built on it.

Matter supports true longitudinal electric oscillations wherever ε(ω, k) = 0. Langmuir oscillations at ω_p² = ne²/ε₀m, with the Bohm–Gross dispersion ω² = ω_p² + 3k²v_th², LO phonons and bulk plasmons are established physics ([Plasma oscillation](https://en.wikipedia.org/wiki/Plasma_oscillation)). With spatial dispersion the modes propagate, and they have been seen in epsilon-near-zero films: doped CdO nanofilms show nonlocal resonances from electron-pressure modes above the plasma frequency ([Sci. Rep. 2018](https://link.springer.com/10.1038/s41598-018-27655-z)), and a 2025 roadmap defines the longitudinal bulk plasmon as "an electronic density wave within the bulk material" ([Roadmap on nonlocality, arXiv:2503.00519](https://arxiv.org/pdf/2503.00519)). **[E] for plasma and phonon physics, [AR] for nonlocal ENZ engineering.** These modes need a medium, carry their energy largely as particle motion and are evanescent outside it. Citing them as evidence for vacuum scalar waves is an invalid inference.

### Extended electrodynamics is consistent mathematics that switches itself off

"Extended electrodynamics" (EED), in the line of Ohmura, Aharonov–Bohm, van Vlaenderen–Waser and Hively–Giakos, promotes the Lorenz-gauge quantity to a field. Van Vlaenderen's formulation does this explicitly, adding derivatives of a scalar field to Gauss's and Ampère's laws ([van Vlaenderen 2003](https://arxiv.org/abs/physics/0305098)). **[MS]** The structure can be derived in a few lines, and it was re-derived here. Let the potentials obey □φ = ρ/ε₀ and □A = μ₀J with no gauge condition, where □ = c⁻²∂²/∂t² − ∇², and define C = ∇·A + c⁻²∂φ/∂t. Then

```
∇·E = ρ/ε₀ − ∂C/∂t
∇×B − c⁻² ∂E/∂t = μ₀J + ∇C
□C = μ₀ (∂ρ/∂t + ∇·J) ≡ μ₀Λ
∂u/∂t + ∇·S = −J·E + c²ρC,   u = ½(ε₀E² + B²/μ₀ + C²/μ₀),   S = (E×B + C E)/μ₀
```

**[Team]** All four lines were verified symbolically, and the third is proved in Lean as `box_C_eq_continuity_anomaly`, with the corollary `box_C_eq_zero_of_continuity`. The third line is the whole story. The scalar field is sourced only by the continuity anomaly Λ. For a conserved source with no initial scalar field, C stays zero and the theory is Maxwell's. This agrees with the most recent preprint, which finds that the theory reduces to classical electrodynamics for conserved sources, that a far-field scalar-longitudinal channel with longitudinal E and no magnetic field appears only for Λ ≠ 0, and that bound polarization and magnetization currents "cannot excite the scalar channel" ([arXiv:2608.19405](https://arxiv.org/abs/2608.19405)). Modanese reaches the compatible conclusion that the observable field is generated by a conserved effective source and that microscopic violations are "censored" macroscopically ([Modanese](https://arxiv.org/abs/1702.02026)).

The far field follows from the retarded solution of the third line. Outside the source the scalar-longitudinal mode has B = 0 and E_L = cC r̂, so a source whose total charge oscillates as Q₀cos ωt would radiate

```
E_L(r) = ωQ₀ F(k) / (4πε₀ c r),   F(k) = form factor of the anomaly, F → 1 for a compact source
```

**[Team]** A spherically symmetric leapfrog simulation of the (E, C) system confirms both halves of the statement. A source that creates and destroys charge in place gave r·E_L = 0.1218 against 0.1216 predicted, constant between r = 20 and r = 40. A breathing charge cloud that conserves charge discretely gave max|C| = 2×10⁻¹³ over the whole run and an exterior field equal to the static Coulomb value to twelve digits. Every metal antenna conserves charge locally, so EED predicts no scalar wave from any conventional antenna. A positive claim from such an antenna contradicts EED as well as Maxwell.

EED also has an energy problem that the notes mention only as an unresolved link between the adopted energy flux and a physical stress-energy tensor ([arXiv:2608.19405](https://arxiv.org/abs/2608.19405)). **[Team]** The positive density u above is conserved, but it is not the energy that follows from the Lagrangian. For ℒ = ½(E² − B²) − ½C² in units with c = 1, the canonical momenta are π_A = −E and π_φ = −C, and both the canonical Hamiltonian and the Hilbert stress tensor give

```
T⁰⁰ = ½(E² + B²) − ½C² + φ ∂C/∂t − A·∇C        (free fields, up to a divergence)
```

For a scalar-longitudinal wave φ = p(t − z), A_z = q(t − z), the observable fields are E_z = C = p′ − q′ and the energy density is q′² − p′² = −C·(p′ + q′). The energy is indefinite, and it depends on p′ + q′, the amplitude of a pure-gauge companion that E, B and C cannot see. Fixing the observable wave therefore leaves its energy free to take either sign and any magnitude. This is the classical shadow of the negative-norm scalar photon, which standard theory removes with exactly the condition that EED drops. It gives a concrete reason for the absence of a quantized version, a statement that the notes report only from secondary summaries of Modanese's paper. It also bears on the proponents' own description of a scalar wave "having energy but not momentum" ([Hively & Giakos 2012](https://www.inderscience.com/filter.php?aid=46745)): the positive energy they assign is a conserved quantity of the field equations, and it is a different quantity from the one the Lagrangian defines. EED is a consistent set of linear field equations, and it has no demonstrated positive-energy foundation.

### One claimed detection, and its key test did not replicate

Monstein and Wesley reported "scalar longitudinal electrodynamic waves" from a centrally fed ball antenna in 2002, inferring longitudinality from the behaviour of a wire-array polarizer ([Monstein & Wesley, EPL](https://epljournal.edpsciences.org/articles/epl/abs/2002/16/7210/7210.html)). Rębilas attributed the signal to ordinary waves from ground currents ([Rębilas 2008](https://epljournal.edpsciences.org/10.1209/0295-5075/83/60007)). The only rebuild, by Butterworth and colleagues, "did not observe the effects MW reported for the polarizer–analyzer arrays", found the data "completely incompatible with Rębilas' simulation", noted that Monstein and Wesley's own assumption ∇·J = 0 in the ball contradicts continuity for an oscillating charge, and concluded that "a yet-unidentified mechanism must be producing the observed results" ([Butterworth et al. 2013](https://journalofscientificexploration.org/index.php/jse/article/view/477/392)). **[U] for the detection claim.** The residual pattern is an open engineering question, most plausibly feed asymmetry and common-mode cable currents, and it is not evidence for scalar waves. A later claim that dipoles radiate long-range longitudinal waves was withdrawn by its authors for a calculation error ([arXiv:1901.09166](https://arxiv.org/abs/1901.09166)). Hively holds a patent on scalar-longitudinal wave devices ([US 9,306,527](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9306527)); the notes found no published experimental results and no independent test.

### Tesla's effects have ordinary explanations, and Meyl's equations do not hold

Tesla's "non-Hertzian" waves and global power transmission have no confirmed reproduction. **[U]** What he demonstrated is explained by resonant near-field coupling, ground and surface-wave propagation and the earth–ionosphere cavity; the notes give this as an inference and did not consult Tesla's Colorado Springs notes or the engineering analyses they believe exist. Meyl's theory fails on its own terms: Bruhn found that his derivation uses an equation contradicting his own basic equations and contains a vector-algebra error ([Bruhn review](https://www2.mathematik.tu-darmstadt.de/~bruhn/MeylAnual2006.html)), and Kühlke found that the "fundamental field equation" has no longitudinal solutions and reduces to ordinary transverse waves ([J. Sci. Exploration](https://www.journalofscientificexploration.org/index.php/jse/article/view/136)). **[U]** The one live controversy near this territory is the Zenneck surface wave, where the literature still disagrees on whether a separable surface-wave term survives over real ground ([Sarkar & Salazar-Palma 2019](https://dn710007.ca.archive.org/0/items/articles_fermat/Sarkar-ART-2019-Vol31-Jul.-Aug.-01.pdf); [arXiv:2005.06857](https://ar5iv.labs.arxiv.org/html/2005.06857)). **[AR]**

### The one legitimate longitudinal photon is out of laboratory reach

A photon mass breaks gauge invariance and adds a genuine third polarization. **[MS] as theory, [E] for the bounds.** The Particle Data Group's headline limit is **m_γ < 1×10⁻¹⁸ eV** from solar-wind magnetohydrodynamics ([PDG Live](https://pdglive.lbl.gov/view/S000M)). The longitudinal mode couples to a conserved current with amplitude proportional to m_γ/ω ([Goldhaber & Nieto](https://arxiv.org/abs/0809.1003)). **[Team]** The one-line reason is that the longitudinal polarization ε_L = (k, 0, 0, ω)/m contracted with a conserved current gives −J⁰m/k, so radiated power is suppressed by (m_γc²/ħω)². At the PDG limit that ratio is at most 5.9×10⁻²⁰ at 1 MHz and 5.9×10⁻⁸ at 1 Hz, and the Compton length is 2×10¹¹ m, about 1.3 AU. (The notes quote 1.6×10⁻⁷ at 1 Hz; recomputation gives 5.9×10⁻⁸.) No laboratory "scalar wave" can be a Proca mode.

| Claim | Mathematically possible? | Experimentally established? | Label |
|---|---|---|---|
| Scalar and longitudinal potential components in Lorenz gauge | Yes, as gauge artefacts | Not observable | [E] |
| Instantaneous Coulomb-gauge potential carries signals | No; fields stay retarded | No | [U] |
| Longitudinal field components in focused, guided, evanescent and near fields | Yes | Yes | [E] |
| Longitudinal waves in plasmas, phonon systems, ENZ films | Yes, where ε = 0 | Yes | [E] / [AR] |
| Proca longitudinal photon | Yes | No; suppressed by (m/ω)² ≤ 6×10⁻²⁰ at 1 MHz | [MS] |
| EED scalar-longitudinal channel | Yes, only if ∂ρ/∂t + ∇·J ≠ 0; energy indefinite | No | [MS] |
| Scalar waves from ordinary antennas (Monstein–Wesley, Hively devices) | No, even within EED | Key test not replicated; none independent | [U] |
| Meyl, Bearden, Tesla "non-Hertzian" scalar waves | No consistent equations | No | [U] |

## Extensions make sharp predictions that differ from each other

The legitimate way to go beyond Maxwell is to change the Lagrangian and say what would look different. The table maps the families covered in the notes, each with its governing change and the observation that would distinguish it.

| Extension | Governing change (ħ = c = 1; S = (E² − B²)/2, P = E·B) | Distinguishing prediction | Status | Label |
|---|---|---|---|---|
| Proca / Stueckelberg | ℒ + ½m²A_μA^μ, so (□ + m²)A = J | Third polarization, Yukawa statics, delay Δt ∝ m²/ν² | < 10⁻¹⁸ eV (model-dependent); fast-radio-burst bounds near 2×10⁻¹⁵ eV ([PDG](https://pdglive.lbl.gov/view/S000M); [arXiv:2404.17154](https://arxiv.org/html/2404.17154v1)) | [MS], bounds [E] |
| Euler–Heisenberg (QED) | ℒ = S + (2α²/45m_e⁴)(4S² + 7P²) | Index shifts in ratio 7:4, light-by-light scattering | Scattering seen at 8.2σ; laboratory birefringence undetected ([ATLAS 2019](https://arxiv.org/abs/1904.03536); [PVLAS](https://arxiv.org/pdf/2005.12913)) | [E] theory, [AR] |
| Born–Infeld | ℒ = b²[1 − √(1 − 2S/b² − P²/b⁴)] | No birefringence, finite point-charge energy | √b ≳ 100 GeV from light-by-light data ([Ellis et al.](https://arxiv.org/abs/1703.08450)) | [MS] |
| ModMax | ℒ = cosh γ·S + sinh γ·√(S² + P²) | Birefringence independent of field strength; one mode luminal | No dedicated bound found in the notes; estimate below | [MS] |
| Axion electrodynamics | ℒ + g a E·B | ∇·E = ρ − g∇a·B; achromatic rotation of polarization | CAST g < 5.8×10⁻¹¹ GeV⁻¹; cosmic birefringence hint ([CAST 2024](https://arxiv.org/html/2406.16840v3); [arXiv:2608.06480](https://arxiv.org/abs/2608.06480)) | [AR] |
| Monopoles and duality | ∇·B = ρ_m, eg = 2πn | Quantized charge; helicity as the duality Noether charge | Collider searches null to TeV scale; emergent monopoles in spin ice ([ATLAS 2023](https://arxiv.org/pdf/2308.04835); [Castelnovo et al.](https://arxiv.org/abs/0710.5515)) | [AR]; emergent [E] |
| Quantum vacuum | QED with boundaries or strong fields | Casimir forces, dynamical Casimir photons, Schwinger pairs | Dynamical Casimir observed; Schwinger pairs unobserved ([Wilson et al.](https://arxiv.org/abs/1105.4714); [LUXE](https://arxiv.org/pdf/2302.04699)) | [E] / [AR] |
| Lorentz violation (SME) | Carroll–Field–Jackiw and k_F terms | Birefringence that grows with distance | Bound tables maintained annually ([Kostelecký & Russell](https://arxiv.org/abs/0801.0287)) | [AR] |
| Podolsky, Lee–Wick, Kaluza–Klein, p-forms | Higher derivatives or dimensions | Heavy vector partners, Kaluza–Klein towers | Indirect bounds only; notes give no verified numbers | [MS] |
| Maxwell–Chern–Simons (2+1 D) | ℒ + (κ/2)ε^{μνρ}A_μ∂_νA_ρ | Topological photon mass κ, anyons | Realized as an effective theory of quantum Hall systems (notes cite canonical references without links) | [E] in matter |
| Extended electrodynamics | Drop the Lorenz condition | Scalar channel only for Λ ≠ 0; indefinite energy | No confirmed signal | [MS] |
| Weber-type force laws | Velocity-dependent action at a distance | None for radiation | No mainstream support found | [U] |

### Two measurements do not yet fix the nonlinear vacuum's two coefficients

Nonlinear electrodynamics has the cleanest discriminating structure, and it reduces to two coefficients. **[Team]** Write a generic weak-field theory as ℒ = S + c₁S² + c₂P² and expand to second order about a static magnetic field B₀. For light travelling across the field the two polarizations see

```
n(E ∥ B₀) − 1 = c₂B₀²,      n(E ⊥ B₀) − 1 = c₁B₀²
```

This was verified symbolically. Euler–Heisenberg has (c₁, c₂) = (4, 7)·2α²/45m_e⁴, so the shifts stand in the ratio 7:4 and Δn = 3A_eB₀² with A_e = 1.32×10⁻²⁴ T⁻², which gives **Δn = 2.5×10⁻²³ at 2.5 T**. Born–Infeld expands to c₁ = c₂ = 1/2b², which is why it is the theory without birefringence ([Sorokin notes](https://arxiv.org/pdf/2112.12118)). A birefringence measurement fixes only c₂ − c₁. The unpolarized low-energy light-by-light cross-section is proportional to the quadratic form 3c₁² − 2c₁c₂ + 3c₂², which equals 139 at the QED point (4, 7); this form is the standard result quoted from memory and was cross-checked here only through that QED value. A line and an ellipse meet twice, so the two existing observables leave a two-fold ambiguity: the pair (−7, −4) reproduces both QED numbers. Positivity of c₁ and c₂ removes the twin, but a third observable, an absolute index shift for one polarization, would fix both coefficients with no theoretical input. That is the experimental gap. PVLAS ended at Δn = (12 ± 17)×10⁻²³ at 2.5 T, with an uncertainty about seven times the QED value, and no terrestrial experiment has detected the effect ([PVLAS final report](https://arxiv.org/pdf/2005.12913); [arXiv:1807.11299](https://arxiv.org/pdf/1807.11299)). Astrophysical support exists and is model-dependent: IXPE measured polarization of (12 ± 1)% from the magnetar 4U 0142+61 with a 90° swing in angle near 4–5 keV ([Taverna et al.](https://arxiv.org/abs/2205.08898)), and the interpretation needs atmosphere modelling ([Lai](https://arxiv.org/pdf/2209.13640)).

ModMax, the unique conformal and duality-invariant nonlinear extension, behaves differently because its Lagrangian is not analytic where both invariants vanish, which includes zero field and every plane wave ([Bandos et al. 2020](https://arxiv.org/pdf/2007.09092)). **[Team]** Expanding about a magnetic background gives a uniaxial medium with ε_∥ = e^γ, ε_⊥ = e^−γ and μ = e^γ, so the ordinary wave is luminal and the extraordinary wave has n = e^γ across the field, with 1/n² = cos²φ + e^−2γ sin²φ at angle φ. This matches the published statement that one mode is lightlike and the other subluminal for γ > 0. The birefringence e^γ − 1 does not depend on the field strength at all. Read against the PVLAS result, this gives **γ ≲ 3×10⁻²²** at one standard deviation. The notes found no published bound on γ; a figure of this kind probably exists in the ModMax literature, so this is an estimate to check, not a claimed first.

### The strongest current anomaly is a rotation of 0.28 degrees

Axion electrodynamics modifies two of Maxwell's equations through effective charge and current terms, and a constant axion angle is a total derivative that surfaces only at boundaries, as in topological insulators. Helioscopes and haloscopes are closing on the standard targets: CAST's final limit is **g_aγ < 5.8×10⁻¹¹ GeV⁻¹** ([CAST 2024](https://arxiv.org/html/2406.16840v3)), and ADMX has reached plausible QCD-axion couplings in previously unexplored territory between 4.54 and 5.41 μeV ([ADMX 2025](https://arxiv.org/html/2504.07279v2)). The cosmological signal is the one to watch. Isotropic rotation of the microwave-background polarization was measured at 0.215° ± 0.074° in ACT DR6 ([arXiv:2509.13654](https://arxiv.org/html/2509.13654v1)), and a joint ACT and Planck analysis gives **β = 0.277° ± 0.057°, about 4.8σ from zero**, falling to about 3.5σ in a dust-robustness test. The author warns that the result "assumes the reported instrumental priors" ([arXiv:2608.06480](https://arxiv.org/abs/2608.06480)). **[AR]** The discriminating test is chromatic: an axion-like field rotates all frequencies equally, Faraday rotation scales as ν⁻², and instrumental angle errors differ by detector.

Elsewhere the map is a set of null results with clear next steps. ATLAS searched for Drell–Yan and photon-fusion monopoles of one to two Dirac charges at masses of 0.2–4 TeV ([ATLAS 2023](https://arxiv.org/pdf/2308.04835)), and a 2026 review credits it with excluding masses up to 3.7 TeV depending on spin and production mechanism ([arXiv:2605.02869](https://arxiv.org/pdf/2605.02869)). MoEDAL extends coverage to ten Dirac charges ([MoEDAL 2025](https://arxiv.org/abs/2311.06509)), and its heavy-ion run was the first search using Schwinger production ([MoEDAL, Nature 2022](https://arxiv.org/abs/2106.11933)). Photon-mass bounds from fast radio bursts sit three orders of magnitude above the solar-wind number but depend on fewer assumptions, and the galactic-field bound near 10⁻²⁶ eV is evaded if the mass arises from a Higgs mechanism, because vortices can carry the field ([Adelberger, Dvali & Gruzinov](https://arxiv.org/abs/hep-ph/0306245)). LUXE, meant to probe non-perturbative pair production, has slipped to possible commissioning in 2029 ([DESY 2025](https://indico.desy.de/event/49333/contributions/187219/attachments/97851/134798/LUXE.pdf)).

## Standard theory still hides untested corners

### Aharonov–Bohm phases are constant on field-free regions

The magnetic Aharonov–Bohm effect is settled experimentally by electron holography around a shielded toroidal magnet ([Tonomura et al. 1986](https://doi.org/10.1103/PhysRevLett.56.792)). Its interpretation is not. Vaidman argued in 2012 that treating the source quantum mechanically removes the need for potentials ([Vaidman](https://arxiv.org/abs/1110.6169)). Marletto and Vedral argued in 2020 that the phase is generated locally through entanglement with the quantized field and predicted a partial phase measurable by tomography without closing the loop ([Marletto & Vedral](https://arxiv.org/pdf/1906.03440)). A 2025 comment by Gao disputes this, alleging a sign error and gauge dependence on open paths ([Gao](https://arxiv.org/abs/2601.17665)). No tomography experiment has been reported. Separately, the time-dependent **electric** effect in its original shielded form "has never been carried out" ([arXiv:1909.11668](https://web3.arxiv.org/pdf/1909.11668)), while a gravitational analogue was measured with atom interferometry in 2022 ([Overstreet et al.](https://par.nsf.gov/biblio/10340035)). **[E] for the magnetic effect, [AR] for everything else.**

One contested question in this area has a short rigorous answer. Afanasiev and Stepanovsky proposed that a non-radiating source, an oscillating anapole, would give a "dynamic" Aharonov–Bohm effect through time-dependent potentials without fields; the idea "was met with skepticism", and Nemkov and colleagues showed that in the Weyl gauge the potential of any non-radiating source is localized with its fields ([Nemkov et al. 2017](https://arxiv.org/abs/1605.09033v2)). **[Team]** A gauge-independent statement is available. Let U be a fixed spatial region and suppose E = B = 0 on U throughout a time interval. The field tensor then vanishes on the product of U with that interval, so the potential is a closed one-form there, and the phase (q/ħ)∮(A·dx − φ dt) around any loop depends only on the loop's homotopy class in U. A loop at one time and the same loop at a later time are homotopic, so

```
d/dt ∮_γ A·dl = −∮_γ E·dl = 0        for every loop γ in the field-free region U
```

Aharonov–Bohm phases on a field-free region of fixed shape are constants, whatever the sources inside are doing. Two consequences follow. An oscillating toroidal source with vanishing exterior fields has a frozen toroidal flux, so its interference phase is the static one. If the exterior of the source is simply connected, as it is for a compact anapole, the phase is zero. A time-dependent phase requires either that the particle paths cross fields or that the field-free region changes shape in time, which is exactly how the original electric proposal works: the potential is switched while the particle is inside a cage. The prediction for an electron interferometer around a microwave anapole is therefore a null to within the residual leakage of a real, imperfect anapole. The argument is elementary, and its relation to the exact statements of Nemkov and colleagues should be checked before it is called new.

### Helicity, knots and anapoles share one topology

Optical helicity is the Noether charge of electric–magnetic duality, and Lipkin's "zilch" is a separate, higher-order conserved quantity that Tang and Cohen made operational as optical chirality ([Tang & Cohen 2010](https://doi.org/10.1103/PhysRevLett.104.163901)). All of Lipkin's zilches now have a Noether derivation ([Letsios](https://arxiv.org/abs/2211.06798)), but no experiment senses any zilch beyond the first, and in crystals the equivalence between duality and helicity is lost, leaving optical chirality ill-defined in low-dimensional crystals ([arXiv:1608.02722](https://pdf.arxiv.org/pdf/1608.02722)). **[AR]** In plasmas the magnetic helicity ∫A·B dV is nearly conserved under resistive relaxation ([Taylor 1974](https://doi.org/10.1103/PhysRevLett.33.1139)) and measures the linking of field lines ([Moffatt 1969](https://doi.org/10.1017/S0022112069000991)). The same topology governs knotted light. Rañada's Hopf solution and the family of Kedia and colleagues, whose field lines form every torus knot and link, are exact vacuum solutions ([Kedia et al. 2013](https://arxiv.org/pdf/1302.0342)); an analytic null field stays null exactly when its initial Poynting flow is shear-free ([Kedia, Peralta-Salas & Irvine 2018](https://arxiv.org/abs/1706.06175v1)); and Bode proved that every link type occurs for all time ([Bode 2021](https://arxiv.org/abs/2102.12298)). **[E] as mathematics.** The laboratory has not caught up. Experiments realize topology in polarization textures ([Sugic et al. 2021](https://link.springer.com/10.1038/s41467-021-26171-5)), in scalar spatiotemporal hopfions ([Wan et al. 2022](https://arxiv.org/abs/2107.10810v1)) and in toroidal "flying doughnut" pulses ([Zdagkas et al. 2022](https://arxiv.org/abs/2102.03636v1)), and the notes found no report of knotted electric and magnetic field lines themselves in free space. A 2024 review also asks why optical skyrmions built from linear superpositions should be stable at all, since their nuclear and magnetic counterparts need nonlinearity ([Shi, Che & Kivshar](https://arxiv.org/html/2403.16123v1)).

Non-radiating current distributions are rigorously allowed, toroidal dipoles form a third multipole family, and dynamic anapoles are routine in nanophotonics ([Devaney & Wolf 1973](https://doi.org/10.1103/PhysRevD.8.1044); [Miroshnichenko et al. 2015](https://doi.org/10.1038/ncomms9069)). **[E]** A microwave all-dielectric anapole has been built and proposed as a platform for the time-dependent test discussed above ([Nemkov et al., Sci. Rep. 2017](https://www.nature.com/articles/s41598-017-01127-2)). The interaction of free-space toroidal pulses with matter anapole modes is barely explored.

### Near fields carry momentum that was measured once

Evanescent waves carry transverse spin that is independent of polarization, with spin–momentum locking analogous to topological-insulator surface states ([Bliokh, Smirnova & Nori 2015](https://www.arxiv.org/abs/1502.03319v3)). The Belinfante spin momentum, long treated as unobservable, was measured directly in 2016 with a femtonewton-resolution cantilever ([Antognozzi et al.](https://arxiv.org/pdf/1506.04248)); that remains a single experiment. **[E], thinly replicated.** Near-field radiative heat transfer exceeds the blackbody limit by orders of magnitude, and below about 10 nm the mechanisms are "not well understood", with one tip measurement exceeding fluctuational electrodynamics by about three orders of magnitude ([PRB 2021](https://par.nsf.gov/servlets/purl/10326023)). The notes record a direct conflict between a 2015 measurement that agreed with theory ([Kim et al.](https://doi.org/10.1038/nature16070)) and a 2017 measurement that found a large excess ([Kloppstech et al.](https://doi.org/10.1038/ncomms14475)). **[AR]** That discrepancy is a genuine open problem at the meeting point of radiation, phonon tunnelling and electron tunnelling. Evanescent-wave tunnelling shows the same pattern of settled measurement and unsettled meaning: single-photon tunnelling delays imply superluminal group velocity without any signal outrunning light ([Steinberg, Kwiat & Chiao 1993](https://doi.org/10.1103/PhysRevLett.71.708)), and the question has moved to which clock is operational, as in the Larmor-clock measurement with atoms ([Ramos et al. 2020](https://doi.org/10.1038/s41586-020-2490-7)).

### Time is the newest boundary condition

Negative refraction, cloaking and photonic topological insulators are mature fields ([Pendry 2000](https://doi.org/10.1103/PhysRevLett.85.3966); [Haldane & Raghu 2008](https://doi.org/10.1103/PhysRevLett.100.013904); [Wang et al. 2009](https://doi.org/10.1038/nature08293)). Time-varying media are the most active frontier in the notes. Temporal reflection was observed in a switched microwave transmission line in 2023 ([Moussa et al.](https://arxiv.org/abs/2208.07236)). A May 2026 preprint reports the "first observation of time-reflection at optical frequencies" with an order-unity, sub-cycle index change and offers only "an experimental pathway" to a photonic time crystal ([arXiv:2605.15632](https://arxiv.org/abs/2605.15632)). Full momentum bandgaps were reported in microwave time crystals in an April 2026 preprint ([arXiv:2604.17408](https://arxiv.org/abs/2604.17408)). **[AR]; the 2026 results are preprints and provisional.** An optical-frequency photonic time crystal has not been demonstrated. Time boundaries also sharpen an old question. At a temporal interface D and B are continuous, so the Minkowski momentum density D×B is conserved while energy is not, the reverse of a spatial interface. **[Team]** For a plane wave the forward and backward amplitudes after a switch from ε₁ to ε₂ are E = ½(ε₁/ε₂ ± n₁/n₂)E₁, and the Abraham momentum density E×H/c² changes by the factor n₁²/n₂². If total kinetic momentum is conserved, the medium must take up the difference, a mechanical impulse of (1/n₁² − 1/n₂²)·D×B per unit volume; this is textbook algebra, and the size of the impulse is the testable part. That connects to the Abraham–Minkowski question, which Barnett resolved by identifying the two momenta as kinetic and canonical ([Barnett 2010](https://doi.org/10.1103/PhysRevLett.104.070401)), while "some uncertainty" remains about the complete momentum continuity equation in media ([Kemp 2011](https://ui.adsabs.harvard.edu/abs/2011JAP...109k1101K)). Space-time wave packets, with group velocity tunable from subluminal to superluminal to negative in one setup ([Yessenov et al.](https://arxiv.org/pdf/2201.08297)), belong with optical pulling forces ([Brzobohatý et al. 2013](https://doi.org/10.1038/nphoton.2012.332)), optical backflow ([Eliezer et al. 2020](https://doi.org/10.1364/OPTICA.7.000072)) and superoscillatory imaging ([Rogers et al. 2012](https://doi.org/10.1038/nmat3280)) in a set of unusual energy-and-momentum phenomena that are demonstrated and under-used.

## Proof and classification work is open to a small team

### What is classified, and where the classification stops

Null fields are the best-understood exact solutions: every null field in flat space comes from a shear-free null geodesic congruence, and all can be built by Bateman's construction F = ∇α × ∇β ([Kedia, Peralta-Salas & Irvine 2018](https://irvinelab.uchicago.edu/papers/Kedia_2018_J._Phys._A__Math._Theor._51_025204.pdf)). **[E]** The classification is local. The generic Robinson congruence gives a field with a wire singularity ([Newman et al.](https://arxiv.org/pdf/gr-qc/0402056)), so global, finite-energy regularity is a real constraint that the sources do not settle. Local conservation laws of source-free Maxwell theory in flat four-dimensional space are completely classified: every quadratic law is a combination of stress-energy, zilch and chiral laws and their extensions, and there are no others beyond elementary linear ones ([Anco & Pohjanpelto 2001](https://arxiv.org/abs/math-ph/0108017)). **[E]** Nonlocal symmetries and conservation laws are classified only for a restricted geometric ansatz in Lorenz gauge ([Anco & The](https://arxiv.org/abs/math-ph/0501052)). The extensions to media, to sources and to curved backgrounds are inferences of the note-writer about what is open, and no source states them as open problems. The same caution applies to boundary conditions. Lindell and Sihvola's taxonomy of linear boundary conditions, including the DB boundary n·D = n·B = 0 and the perfect electromagnetic conductor n×(H + ME) = 0, is developed mostly for plane waves at planar surfaces ([Lindell & Sihvola](https://arxiv.org/pdf/0904.2951)), and the notes located no rigorous well-posedness theorem for curved boundaries, while warning that the PDE literature was not searched.

Reformulations in Clifford algebra, differential forms, quaternions or spinors reveal structure and add no physics. The one non-notational payoff the notes confirm is the spinor and twistor machinery: Killing spinors give the unified derivation of all quadratic conservation laws, and the shear-free condition links null fields to twistor theory ([Anco & Pohjanpelto](https://ar5iv.arxiv.org/html/math-ph/0108017)).

### Formal verification has clear gaps

The most substantial formalization is Physlib, the Lean 4 library formerly called PhysLean. It has the potential, field strength, gauge transformations, the Lagrangian with its Euler–Lagrange condition, the four three-dimensional Maxwell laws as theorems, plane waves and distributional versions ([Physlib](https://github.com/leanprover-community/physlib); [MaxwellEquations.lean](https://github.com/leanprover-community/physlib/blob/master/Physlib/Electromagnetism/ThreeDimension/MaxwellEquations.lean)). Its staging area proves a divergence theorem on a box and integral charge conservation ([BoxChargeConservation.lean](https://github.com/leanprover-community/physlib/blob/master/PhyslibAlpha/Electromagnetism/BoxChargeConservation.lean)), and its own API map lists the U(1)-bundle formulation as a to-do ([API map](https://github.com/leanprover-community/physlib/blob/master/Physlib/Electromagnetism/Kinematics/API-map.md)). A sorry-free Stokes theorem for smooth singular cubes appeared in May 2026, whose authors knew of no complete Lean formalization of Stokes on manifolds with boundary ([arXiv:2605.01028](https://arxiv.org/abs/2605.01028)). HOL Light has plane-wave optics at interfaces ([arXiv:1405.4034](https://arxiv.org/pdf/1405.4034)), and the notes found no Maxwell formalization in Isabelle or Coq. On that inventory the following appear to be absent, and each is a self-contained target: the local Poynting theorem and its box-integrated form, duality invariance and helicity conservation, the Bateman null-field lemma, integral-form Faraday and Ampère laws, uniqueness of the vacuum Cauchy problem by the energy method, and anything about Maxwell's own 1865 system. The inventory was built from a repository listing in December 2026 and should be rechecked against the live tree before any novelty claim.

### What this report verified directly

| Item | Method | Result |
|---|---|---|
| Existing project (`div B = 0`, Faraday from (B), (D)) | Recompiled copies of the three source files with Lean 4.37 | Builds with no errors |
| 1865 charge sector | Symbolic algebra; Lean theorems `charge_frozen_1865`, `continuity_of_treatise_sign` | (A), (C), (G), (H) force ∇·J = 0 and ∂e/∂t = 0; the 1873 sign makes continuity a theorem |
| Gauge behaviour of (B), (D) | Symbolic algebra; Lean theorems `emf_gauge_invariant`, `emf_gauge_vector_only` | Invariant only with Ψ ↦ Ψ − ∂χ/∂t |
| EED field equations and energy identity | Symbolic algebra; Lean theorem `box_C_eq_continuity_anomaly` | □C = μ₀(∂ρ/∂t + ∇·J); residuals zero |
| EED radiation | Spherical leapfrog simulation | r·E_L = 0.1218 against 0.1216 predicted; conserved source gives max abs C = 2×10⁻¹³ |
| EED energy sign | Hand calculation, canonical and Hilbert forms agree | Energy density of the scalar wave is q′² − p′², indefinite |
| Proca suppression, Euler–Heisenberg constants | Arithmetic from CODATA values | (m/ω)² = 5.9×10⁻²⁰ at 1 MHz; A_e = 1.32×10⁻²⁴ T⁻² |
| Weak-field indices and ModMax linearization | Symbolic series expansion | n − 1 = c₂B₀², c₁B₀²; ModMax n = e^γ and 1 |
| ModMax Hamiltonian | Numerical Legendre–Fenchel transform, 40 random field pairs | Matches the two-branch formula below to 5×10⁻¹⁶ |
| ModMax pulse collisions | Second-order finite-volume simulation, 12,000 cells | Matched cases lossless; mismatched cases dissipate (details below) |

The Lean theorems were compiled in a scratch directory against the project's build and are not committed to the repository. Their full source is in the appendix.

## Forty-six open questions

Each question carries a label for the kind of claim it concerns and the main tool: Lean (formal proof), CAS (symbolic algebra), Num (numerics), Exp (experiment), Data (reanalysis of existing data), Hist (archival). Questions marked † rest on an inference that the problem is open, not on a source that says so.

**History and formal structure**

1. Does the 1865 *Philosophical Transactions* scan confirm the signs of (F) and (G) as transcribed? Of the 32 sign assignments for (A), (C), (F), (G), (H), which are consistent with continuity and with positive Joule heating, and do they form a single orbit under e ↦ −e, J ↦ −J? [Hist, Lean]
2. After the 1873 sign correction, is the system under-determined by exactly one function, and can Lean certify that its solutions modulo gauge correspond one-to-one with solutions of the Heaviside four at stated regularity? † [Lean]
3. Can Maxwell's Part VI wave derivation, with its step "J linear in t, leave J and ψ out of account", be formalized so that the instantaneous Coulomb-gauge Ψ and the causal fields sit in one theorem, using Jackson's explicit gauge function? † [Lean, CAS]
4. What exact form did Hertz's 1890 moving-body equations take, and at which order in v/c do they first disagree with experiment, stated as a formal Galilean-covariance theorem plus a list of discriminating measurements? The notes mark Hertz's formulation as unverified. [Hist, CAS]
5. Is the sign anomaly historians discuss in "Physical Lines" (R = −4πE²h) the origin of the 1865 sign of (G)? The notes mark this lead as unverified. [Hist]
6. Can a computer-algebra transcription of Art. 618 show, product by product and in Maxwell's own sign convention, that the scalar parts yield only S.∇𝔄 = 0, e = S.∇𝔇 and m = S.∇𝔍, closing the "missing quaternion equation" claim formally? † [CAS, Lean]

**Scalar and longitudinal fields**

7. What is the smallest upper bound achievable on a far-field, end-fire, 1/r longitudinal electric field from a charge-conserving antenna, and what bound on dynamic charge non-conservation does it imply? The notes found no such bound in the literature. [Exp]
8. What produces the ball-antenna pattern Butterworth and colleagues measured, with its roughly inverse-square tail to 200 m, once feed asymmetry, common-mode cable currents and ground are modelled in full-wave simulation and removed with fibre links? [Num, Exp]
9. Does any Lagrangian for the fields (E, B, C) have a positive Hamiltonian and reproduce the EED equations, or is the indefinite energy found here unavoidable? † [CAS]
10. Can a no-go theorem be proved that EED has no unitary quantization once the physical-state condition is dropped? † [CAS]
11. For the systems Modanese proposes as locally non-conserving (tunnelling and nonlocal quantum systems), what scalar-channel power does EED predict, and is it above any conceivable detection threshold? [CAS, Num]
12. Does a separable Zenneck surface-wave term exist over realistic lossy ground, decided by numerically exact Sommerfeld integrals and a scaled laboratory experiment? [Num, Exp]
13. What are the propagation length and excitation efficiency of longitudinal bulk plasmons in ENZ films, a quantity the notes could not find, and is there any regime of micrometre-scale propagation? [Num, Exp]
14. Does a sealed, seam-welded enclosure with filtered feedthroughs show attenuation consistent with skin depth for every signal a claimed "scalar" transmitter emits, in a preregistered test? [Exp]
15. For a Proca photon at the PDG limit, is there any configuration in which the (m/ω)² suppression is offset by coherence or by very low frequency, or is laboratory detection excluded in principle? † [CAS]

**Extensions**

16. Is the two-branch ModMax Hamiltonian with a null phase ℋ = |D×B| (derived below) already in the literature, and are vanishing-viscosity weak solutions the physically correct ones in that phase? † [CAS, Num]
17. Does the field-strength independence of ModMax birefringence allow polarimetry of sources seen through ordered Galactic fields to bound γ many orders below the PVLAS-based estimate, once propagation through mixed static and stochastic backgrounds is understood? † [CAS, Data]
18. Which third observable best fixes (c₁, c₂) without assuming positivity: an absolute index shift for one polarization in an X-ray-probe experiment, or polarization-resolved light-by-light scattering? † [CAS, Exp]
19. Do Hopf–Rañada knots survive in Euler–Heisenberg, Born–Infeld and ModMax dynamics beyond the null solutions already known, and on what timescale does nullness degrade? [Num]
20. Does the subluminal ModMax mode form shocks in strong backgrounds, given that Born–Infeld is exceptional in forming none? [CAS, Num]
21. Is the solar-wind photon-mass bound robust if the mass is of Higgs type, and what is the statistical floor of fast-radio-burst bounds with thousands of localized bursts given the m²/ν² degeneracy with plasma dispersion? [Data, CAS]
22. Is the cosmic-birefringence angle achromatic across the available microwave bands, and does it survive an independent absolute polarization-angle calibration? [Data]
23. Does a dynamical axion quasiparticle in a magnetic topological insulator produce an electromagnetic signature that a conventional magnetoelectric response cannot mimic? The notes did not verify the 2025 claim. [Exp, CAS]
24. How large is the helicity-dependent propagation implied by the duality anomaly in curved spacetime near a rotating black hole, and is it within reach of horizon-scale polarimetry? † [CAS]
25. Can precision static-field or spectroscopic tests compete with collider bounds on a Podolsky mass scale? The notes give no verified numbers. † [CAS]
26. What monopole mass bound follows from thermal Schwinger production in magnetar fields, compared with the roughly 75 GeV heavy-ion bound? † [CAS]

**Unusual phenomena in standard theory**

27. Does the flux-freezing argument given above reproduce and generalize the Weyl-gauge result for non-radiating sources, and what leakage budget does a real, lossy anapole impose on a null test? † [CAS, Num]
28. Can the original shielded, time-dependent electric Aharonov–Bohm experiment be performed with superconducting shields or Faraday cages, as existing proposals suggest? [Exp]
29. Is the Marletto–Vedral open-path phase gauge-invariant and measurable by partial tomography, and does a time-dependent configuration discriminate it from the potential account as Gao's comment implies? [Exp, CAS]
30. Which light–matter observable measures a zilch of higher order than optical chirality? [CAS, Exp]
31. What are the correct continuity equations for helicity and chirality in dispersive, lossy, anisotropic and time-varying media, and how much of reported "superchiral" enhancement is plain field enhancement? [CAS, Exp]
32. Can torus-knotted electric and magnetic field lines be generated in free space and reconstructed by terahertz electro-optic sampling? [Exp]
33. Which invariants of linear-optics skyrmions and hopfions survive diffraction, noise and depolarization, and over what distance? [Num, Exp]
34. For non-null vacuum fields, is the rate at which field-line linking changes given by the loop integral of E along closed magnetic lines, as in plasma reconnection theory? † [CAS, Num]
35. Can toroidal "flying doughnut" pulses selectively excite anapole modes of matter, and what are the selection rules? [Num, Exp]
36. Can the 2016 Belinfante-force measurement be replicated and extended beyond the dipole approximation with chiral probes? [Exp]
37. What reconciles the 2015 and 2017 extreme-near-field heat-transfer measurements, and does nonlocal dielectric response close the gap with theory below 10 nm? [Exp, Num]
38. What limits momentum-gap amplification in a photonic time crystal, and does such a crystal generate photon pairs from vacuum at a measurable rate? [CAS, Exp]
39. Does a medium receive the mechanical impulse (1/n₁² − 1/n₂²)·D×B per unit volume at a temporal interface, measured directly in a switched microwave structure? † [Exp]
40. How far does a finite-energy space-time wave packet keep its engineered group velocity in dispersive and nonlinear media? [Num, Exp]

**Mathematics and formal proof**

41. What are all local conservation laws of Maxwell's equations in linear anisotropic and bianisotropic media, and with dynamical sources, extending the vacuum classification? † [CAS]
42. How does that classification change on Kerr and de Sitter backgrounds, where the method's Killing spinors are available, and in dimensions other than four? † [CAS]
43. Is there a covariant, complete classification of nonlocal symmetries and conservation laws, and how does the Fushchich–Nikitin non-geometric algebra relate to the hidden algebra behind the zilches? † [CAS]
44. Which finite-energy, singularity-free null fields exist globally, given that the local classification allows wire singularities? † [CAS]
45. Do knotted field lines persist for a time set by the perturbation size when a null field is perturbed off the null set, and is there a minimal energy or helicity for a given knot type? † [Num, CAS]
46. Are DB and related boundary conditions well posed for time-harmonic Maxwell problems on curved Lipschitz boundaries, and can the Poynting theorem, duality invariance, helicity conservation, the Bateman lemma and the homotopy invariance of Aharonov–Bohm phases be formalized in Lean on top of the existing cubical Stokes theorem? † [CAS, Lean]

## Ten opportunities, ranked

The ranking weighs novelty against tractability for a small team with symbolic, numerical and Lean capability and modest laboratory access, and requires a clear way to fail. Novelty ratings carry the caveat stated in each row.

| Rank | Opportunity | Source idea and prior work | Governing statement | Decisive test | Novelty | Tractability | Falsifiability |
|---|---|---|---|---|---|---|---|
| 1 | Null test of the scalar-longitudinal channel, with the EED no-go | EED literature; one unreplicated detection claim; no published bound | □C = μ₀Λ; E_L = ωQ₀/(4πε₀cr) | End-fire field slope of −1 on a log–log plot with no magnetic partner | Medium–high (first bound) | High | High |
| 2 | Machine-checked Maxwell 1865 and the missing Physlib theorems | Primary texts; Physlib inventory | Twenty equations; Poynting, duality, Bateman | Proof compiles or does not | High as an artefact | Very high | Absolute |
| 3 | ModMax null phase and a polarimetric bound on γ | ModMax papers; colliding waves listed as open in the notes | ℋ = \|D×B\| for D² + B² ≤ 2cosh γ·\|D×B\| | Δn = e^γ − 1 independent of field | High if unpublished (unverified) | High | High |
| 4 | Time-dependent Aharonov–Bohm physics | 1959 proposal never run; anapole debate | Phases constant on field-free product regions | Null around an anapole; non-null for switched cages | High for the experiment | Low–medium | High |
| 5 | Conservation laws beyond vacuum | Anco–Pohjanpelto classification | Adjoint-symmetry determining equations in media and on curved backgrounds | Complete list or counterexample | High † | Medium–high | Proof |
| 6 | Fixing (c₁, c₂) of the nonlinear vacuum | PVLAS null; light-by-light data | n − 1 = c₂B², c₁B²; σ ∝ 3c₁² − 2c₁c₂ + 3c₂² | Index shifts in ratio 7:4 | Medium | Low for hardware, high for analysis | High |
| 7 | Momentum and vacuum effects at temporal interfaces | 2023–2026 time-reflection results | D, B continuous; impulse (1/n₁² − 1/n₂²)·D×B | Measured recoil; pair counts | Medium | Medium (microwave) | High |
| 8 | Knotted light: stability and realization | Exact solutions; no field-line experiment | Null fields with shear-free Poynting flow | Linking number under perturbation; terahertz tomography | Medium–high | Medium | Medium |
| 9 | Extreme near-field heat transfer | Conflicting 2015 and 2017 data | Fluctuational electrodynamics with nonlocal response | Conductance against gap below 10 nm | Medium | Low–medium | High |
| 10 | Chromatic test of cosmic birefringence | 4.8σ joint analysis | Rotation β = (g/2)Δa, independent of frequency | β(ν) flat, ν⁻² or detector-dependent | Low–medium (crowded) | Medium | High |

The first three are developed below as projects, where each step of the method (source, prior work, governing equations, consistency, numerics, comparison with established physics, falsifiable test, novelty) is worked through. For the other seven the remaining steps are summarized here.

| Rank | Class | Internal consistency | Numerics or computation needed | Comparison with established physics |
|---|---|---|---|---|
| 4 | [E] theory, [AR] experiment | Follows from Stokes's theorem for a closed one-form; no new assumption | Full-wave leakage fields of a finite, lossy anapole | Reproduces the static effect and predicts no departure from Maxwell theory or quantum mechanics |
| 5 | [E] method, open cases † | Linear symmetry analysis; the output is a proof | Determining equations solved by computer algebra | Must reduce to the stress-energy, zilch and chiral laws in the vacuum limit |
| 6 | [E] theory, [AR] experiment | Causality requires c₁, c₂ ≥ 0 | Joint fit of existing birefringence and scattering data in the (c₁, c₂) plane | QED point (4, 7) is the null hypothesis; Born–Infeld lies on c₁ = c₂ |
| 7 | [AR] | Momentum conserved by translation invariance; energy supplied by the modulation | Time-domain simulation with switched permittivity; pair-rate estimate | Must recover the standard temporal-interface amplitudes given above |
| 8 | [E] mathematics, [AR] experiment | Exact on the null set; no protection theorem off it | Spectral Maxwell solver tracking linking and helicity | Linear Maxwell theory throughout; nothing beyond it is assumed |
| 9 | [AR] | Local-response theory is self-consistent and is not expected to hold below about 10 nm | Heat-transfer calculation with nonlocal response | Must recover established near-field results at larger gaps |
| 10 | [AR] | Axion rotation is achromatic by the field equations | Likelihood reanalysis of public maps by frequency band | Null hypothesis β = 0; Faraday rotation scales as ν⁻² |

The fourth opportunity ranks behind the first three only because its experiment needs an electron-holography facility; its theoretical half is short. The fifth is the best purely mathematical bet, since the 2001 method is explicit and computer algebra has improved, but the claim that it is open rests on the note-writer's inference. The Zenneck-wave question and the well-posedness of DB boundaries were considered and left out of the ten: the first has a century of literature to master, and the second may already be solved in a literature the notes did not search.

## Three proof-of-concept projects

### Project 1: Maxwell's twenty equations, machine-checked

**Idea and source.** Formalize all eight 1865 groups in the team's existing Lean project and prove what the system does and does not imply. The source is the primary text, and the starting point is the working proof of ∇·B = 0 and Faraday's law from (B) and (D).

**Mathematical foundations.** Four derivations carry the project. The charge sector is the two-line argument given earlier: the divergence of (C) with (A) gives ∇·J + ∂(∇·D)/∂t = 0; the 1865 sign of (G) then contradicts (H) unless ∇·J = 0 and ∂e/∂t = 0; and the 1873 sign turns (H) into a theorem. Gauge covariance is the statement that B = ∇×A and E = v×B − ∂A/∂t − ∇Ψ are unchanged under A ↦ A + ∇χ, Ψ ↦ Ψ − ∂χ/∂t for every velocity field v. The energy theorem comes from dotting (C) with E and the derived Faraday law with H:

```
∇·(E×H) = H·(∇×E) − E·(∇×H) = −μH·∂H/∂t − 4πE·J − 4πE·∂D/∂t
⇒ ∂/∂t [ μH²/8π + kD²/2 ] + (1/4π) ∇·(E×H) = −E·J        using (E): E = kD
```

The wave equation is Maxwell's own result. With J = 0, the curl of (C) gives ∇×∇×H = (4π/k)∂(∇×E)/∂t = −(4πμ/k)∂²H/∂t², and since ∇·(μH) = 0 this is ∇²H = (4πμ/k)∂²H/∂t², a wave of speed V = √(k/4πμ).

**Verification.** The symbolic checks are done. The Lean side is partly done: the charge-sector and gauge theorems in the appendix compile with no `sorry`. The remaining milestones are a product rule for the project's partial-derivative operator, which unlocks the energy theorem; the identity ∇×∇× = ∇∇· − ∇², which unlocks the wave equation; an equivalence theorem between the corrected system modulo gauge and the Heaviside four; and a finite enumeration of the 32 sign assignments. The natural home for the general lemmas is Physlib, where the notes found no Poynting theorem.

**Experiments.** This project's empirical test is archival: compare every sign against the 1865 scan, which the notes did not do. The physical content is already settled. The one place where Maxwell's formulation makes a testable choice is the motional term in (D), where the team's theorem `faraday_moving` is the precise statement. Measurements of induction in moving dielectric and magnetic bodies are where Hertz's dragged-ether reading and the relativistic one part company; that remark is background knowledge and is not sourced in the notes.

**Risk and novelty.** The risk is near zero. The novelty is the artefact: the notes found no formalization of the 1865 system anywhere, and the sign result gives it a concrete historical finding.

### Project 2: A no-go theorem and a null experiment for scalar radiation

**Idea and source.** Turn the scalar-wave question into one theorem and one measurement. The source is the EED literature and the single unreplicated detection claim. The aim is to bound the effect, with the expected outcome a null.

**Mathematical foundations.** The derivation is given in full above. Its three outputs are the source law □C = μ₀Λ, the far field E_L = cC r̂ with amplitude ωQ₀F(k)/(4πε₀cr), and the indefinite Noether energy. One more step makes the experiment quantitative. A short dipole of length ℓ carrying current I has broadside far field E_T = μ₀ωIℓ/(4πr), and its end charge is q = I/ω. Dividing,

```
E_L / E_T = cQ₀ / (Iℓ)    ⇒    Q₀/q = (E_L/E_T) · kℓ
```

so a measured upper limit on the end-fire longitudinal field, as a fraction of the broadside transverse field, is directly an upper limit on the fraction of the antenna's oscillating charge that fails to be conserved. Standard theory predicts that the radial field falls as 1/r² and faster, so its logarithmic slope against distance is −2 or steeper. The scalar channel predicts a slope of −1 with no accompanying magnetic field. A 1 μV/m sensitivity at 10 m and 100 MHz corresponds to Q₀ < 5×10⁻¹⁶ C, about 3,300 elementary charges.

**Verification.** Symbolic checks of all four field identities are done. The Lean proof of the source law is done and compiles; the next formal targets are the energy identity and, harder, uniqueness for the wave equation, which is what upgrades "C obeys the free wave equation" to "C vanishes". The numerical check is done in spherical symmetry. The extension is a three-dimensional finite-difference simulation carrying C on cell centres, with the actual feed geometry, to predict the mundane signal a real antenna produces on axis. A staggered-grid scheme with consistently deposited sources conserves charge exactly on the grid, so it gives C = 0 to rounding error unless an anomaly is injected by hand, which makes the simulation a clean control.

**Experiment.** Following the design logic in the notes, the measurement uses a battery-powered transmitter and an all-dielectric field probe, both linked by optical fibre so that no cable can radiate, in an anechoic chamber or on non-conducting masts. It records the radial electric field over at least a decade of distance in the far zone, with a co-located magnetic probe. Misalignment leaks the transverse field into the radial channel with the same 1/r law, so the probe is rotated and the two contributions are separated by their different angular dependence. The slope criterion is preregistered and the analysis blinded. The same apparatus, pointed at a centrally fed ball, settles the Butterworth anomaly as a by-product.

**Risk and novelty.** The physics risk is that the result is a null, which is the expected and still publishable outcome, since the notes found no quantitative laboratory limit of this kind. The claim that the energy is indefinite is the part most worth independent review before publication.

### Project 3: The null phase of ModMax electrodynamics

**Idea and source.** ModMax is the unique conformal, duality-invariant nonlinear extension of Maxwell's theory, and its Lagrangian is not analytic at null fields ([Bandos et al. 2020](https://arxiv.org/pdf/2007.09092)). The note-writer lists colliding waves, cavity modes and quantization as open, as an inference and not from a source. The project asks what the theory does at and near null configurations. **[MS] throughout; novelty unverified.**

**Mathematical foundations.** For γ > 0 the Lagrangian ℒ = cosh γ·S + sinh γ·√(S² + P²) is convex in E with a conical kink on the null set S = P = 0. A convex function with a kink has a Legendre–Fenchel transform with a flat direction, and computing it gives a Hamiltonian in two branches. With s = (D² + B²)/2 and p = |D×B|,

```
ℋ(D, B) = cosh γ · s − sinh γ · √(s² − p²)      if s ≥ p cosh γ      (ModMax branch)
ℋ(D, B) = p = |D×B|                              if s ≤ p cosh γ      (null phase)
```

At a null point E₀ the admissible D fill a disc, D = cosh γ·E₀ + sinh γ·|B|u with u any vector of length at most one in the plane of E₀ and B, and on that disc D·E₀ = |D×B|. The branches agree on the boundary. The first branch is the published ModMax Hamiltonian. The second is the Hamiltonian of an energy density equal to the momentum density, and at γ = 0 its region shrinks to the null set itself. For γ > 0 it is an open region of phase space. The domain condition is probably known to the ModMax authors; the dynamics inside the region is what this project studies.

For linearly polarized waves travelling along z, with D along x and B along y, the equations ∂B/∂t = −∂E/∂z and ∂D/∂t = −∂H/∂z close with a piecewise-linear law in three phases:

```
|D| ≥ e^γ |B|   (electric phase):  E = e^−γ D,        H = e^γ B        characteristic speeds ±1
|D| ≤ e^−γ |B|  (magnetic phase):  E = e^γ D,         H = e^−γ B       characteristic speeds ±1
otherwise       (null phase):      E = |B| sgn D,     H = |D| sgn B    both speeds equal, along the Poynting direction
```

Three consequences follow by inspection. A single travelling wave lives in the null phase with |E| = |B|, and its ratio κ = D/B can take any value between e^−γ and e^γ, carried along with the wave, so two waves with identical E and B can differ in D. Inside the null phase every small disturbance is carried in the same direction as the wave, so a weak counter-propagating wave cannot simply pass through a stronger one. Two counter-propagating pulses superpose exactly, as in Maxwell's theory, when the magnitude of each ratio sits on the band edge selected by their relative sign: |D/B| = e^γ when the two pulses' electric fields have the same sign and e^−γ when they are opposite. The simulations below indicate that other choices do not superpose.

**Verification.** The linearization about a magnetic background was checked symbolically and reproduces the published one-luminal, one-subluminal mode structure. The two-branch Hamiltonian was checked numerically against a direct Legendre–Fenchel maximization for 40 random field pairs, half of them in the null phase, with a largest relative difference of 5×10⁻¹⁶. A second-order finite-volume simulation then tested the collision statements, with a numerical control loss of 0.011% for a single pulse and for the same collisions at γ = 0.

| Case at γ = 0.3 | Energy lost in collision | Outgoing D/B ratio |
|---|---|---|
| Same-sign pulses, κ = e^γ (predicted exact) | 0.011%, equal to the control | 1.350 = e^0.3 |
| Opposite-sign pulses, κ = e^−γ (predicted exact) | 0.011%, equal to the control | 0.741 = e^−0.3 |
| Same-sign pulses, κ = 1 | 5.6% | 1.350 |
| Opposite-sign pulses, κ = e^γ | 16.0% | 0.741 |

At γ = 0.05 the two mismatched cases lose 0.27% and 0.87%. The exact-superposition predictions hold to the accuracy of the scheme. The mismatched collisions dissipate energy, and they leave each pulse with its ratio reset to the band edge that matches the sign of the pulse it met, which is a form of hysteresis. The equations are homogeneous of degree one, so these fractions do not depend on amplitude. These are preliminary results with a clear limitation: the scheme selects the vanishing-viscosity weak solution, and whether that is the physically correct solution for ModMax is itself an open question. Mesh-refinement studies, a Riemann-problem analysis and an independent scheme are the next steps. Lean has a limited role here; a feasible target is the convexity of ℒ in E for γ ≥ 0 and the inequality ℋ ≥ |D×B| on the first branch.

**Experiments.** Field-strength-independent birefringence is a sharp, falsifiable prediction, and existing data already constrain it: the estimate above is γ ≲ 3×10⁻²² from the PVLAS result. A stronger bound may come from polarimetry of distant sources seen through ordered magnetic fields, because the retardation 2πγL sin²φ/λ accumulates over the whole path regardless of how weak the field is. That bound cannot be quoted yet, because along real sightlines the static field, starlight and the microwave background have comparable energy densities, and how light propagates in ModMax through such a mixed background is exactly the mathematical question this project addresses.

**Risk and novelty.** The physical stakes are low, since γ is already tiny. The mathematical stakes are higher: a relativistic field theory whose vacuum shows a second phase, memory and dissipative wave collisions would be an unusual object. The first task is a literature check against the ModMax papers and later work on causal nonlinear electrodynamics, and the result should not be described as new until that is done.

## What remains unverified

The research notes flag the following, and this report inherits the flags. In the history: the minus sign in 1865 (F) and one reconstructed term of (C) on Wikisource; Maxwell's quaternion sign convention; the exact wording of Heaviside's "murder" remark; Hertz's dictum that Maxwell's theory is Maxwell's system of equations; the form of Hertz's 1890 equations; the "Physical Lines" sign lead; and the history of the stress tensor and field momentum. Hunt, Buchwald, Darrigol, Siegel and Nahin were reached only through secondary summaries. In the scalar-wave material: the statement that EED has no quantized version comes from a secondary summary; no Hively experimental result was found; a 1.43 MeV acceleration result and several "electro-scalar" claims come from search snippets or unreplicated preprints; the engineering analyses of Tesla's systems were not located; and the solar-wind photon-mass paper and its critiques were not read. In the extensions: items the notes mark as canonical were not re-fetched; no verified numbers were obtained for Podolsky-mass or Lorentz-violation bounds; the 3.7 TeV monopole figure comes from a review; the LUXE schedule sources conflict; and a 2025 claim of a dynamical axion quasiparticle was not verified. In the unusual-phenomena material: landmark references were cited from bibliographic knowledge, and the 2026 optical time-reflection and time-crystal results are preprints. In the mathematics: two arXiv identifiers (2610.14059 and 2610.38913) could not be verified and are not relied on here; the Mathlib and Physlib inventories are snapshots; and the open status of most classification problems is inferred.

Two numerical inconsistencies in the notes were found and resolved or set aside. The Proca suppression at 1 Hz is 5.9×10⁻⁸, not 1.6×10⁻⁷. The two notes quote different values for a lensed fast-radio-burst photon-mass limit (3.0×10⁻⁹ eV in one, 5.3×10⁻⁴² kg, which is 3.0×10⁻⁶ eV, in the other), so that limit is not used.

The team-derived results carry their own caveats. The 1865 sign theorem is conditional on the transcription. The EED energy calculation, the flux-freezing argument and the ModMax null phase have each been checked internally and have not been compared with the specialist literature, so none should be called novel yet.

## Conclusion

The productive way to go "beyond Maxwell" turns out to be an audit, not a rebellion. Every claim of suppressed or exotic physics examined here reduces to one of three things: a gauge artefact, a consequence of abandoning charge conservation, or a near-field effect read as a new wave. The same tools that dispose of those claims, taking a divergence, counting equations, computing a Legendre transform, checking a proof by machine, also turn up structure that the standard presentations pass over. Maxwell's own 1865 system, as transcribed, is inconsistent by one sign and appears under-determined by one function once the sign is fixed. The scalar field of extended electrodynamics obeys a wave equation whose only source is a broken conservation law, and its energy has no definite sign. A respectable nonlinear extension has a phase of its vacuum in which waves collide inelastically. None of these is established as new, and each is small enough to be settled quickly.

The larger lesson concerns where discovery is cheap. The frontier experiments (cosmic birefringence, vacuum birefringence, strong-field pair production, monopole searches) belong to collaborations. The openings for an independent team are the ones the collaborations leave alone: null tests that nobody has bothered to make quantitative, theorems that nobody has formalized, and classification problems whose methods exist but whose cases beyond vacuum have not been worked. Three of those are ready to start, and the first already compiles.

## Appendix: Lean source compiled for this report

The two files below were compiled with Lean 4.37.0 against the Mathlib build of the companion `maxwell-lean` project, importing that project's `MaxwellLean.Maxwell1865`. `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound` for every theorem named in the report. They live in a scratch directory and are not part of the repository.

**File 1: the charge sector of the 1865 equations**

```lean
import MaxwellLean.Maxwell1865

/-!
Scratch file (not part of the project): the charge sector of Maxwell's 1865 equations.
(A) total currents, (C) currents, (G) free electricity, (H) continuity, with Maxwell's 1865 signs
as transcribed, versus the Treatise sign `ρ = + div D`.
-/

noncomputable section

namespace Maxwell

lemma diff1 {f : ScalarField} (h : _root_.ContDiff ℝ 1 f) : Differentiable ℝ f :=
  h.differentiable one_ne_zero

/-- `div (A + B) = div A + div B`. -/
theorem div_add {A B : VectorField} (hA : A.ContDiff 1) (hB : B.ContDiff 1) :
    div (A + B) = div A + div B := by
  obtain ⟨hAx, hAy, hAz⟩ := hA
  obtain ⟨hBx, hBy, hBz⟩ := hB
  simp only [div, dx, dy, dz, VectorField.add_x, VectorField.add_y, VectorField.add_z,
    pd_add (diff1 hAx) (diff1 hBx), pd_add (diff1 hAy) (diff1 hBy), pd_add (diff1 hAz) (diff1 hBz)]
  abel

/-- `div (c • A) = c • div A`. -/
theorem div_smul (c : ℝ) {A : VectorField} (hA : A.ContDiff 1) : div (c • A) = c • div A := by
  obtain ⟨hAx, hAy, hAz⟩ := hA
  simp only [div, dx, dy, dz, VectorField.smul_x, VectorField.smul_y, VectorField.smul_z,
    pd_const_smul c (diff1 hAx), pd_const_smul c (diff1 hAy), pd_const_smul c (diff1 hAz),
    smul_add]

/-- `div (∂D/∂t) = ∂(div D)/∂t` for `C²` fields. -/
theorem div_dtV {D : VectorField} (hD : D.ContDiff 2) : div (dtV D) = dt (div D) := by
  obtain ⟨hx, hy, hz⟩ := hD
  simp only [div, dtV, dt, dx, dy, dz]
  rw [pd_add ((differentiable_pd hx _).add (differentiable_pd hy _)) (differentiable_pd hz _),
    pd_add (differentiable_pd hx _) (differentiable_pd hy _),
    pd_comm hx eT eX, pd_comm hy eT eY, pd_comm hz eT eZ]

lemma dtV_contDiff {D : VectorField} (hD : D.ContDiff 2) : (dtV D).ContDiff 1 :=
  ⟨contDiff_pd (n := 1) hD.1 _, contDiff_pd (n := 1) hD.2.1 _, contDiff_pd (n := 1) hD.2.2 _⟩

/-- Consequence of (A) and (C) alone: `div J + ∂(div D)/∂t = 0`. -/
theorem div_J_add_dt_div_D {Hf D J Jtot : VectorField} {κ : ℝ} (hκ : κ ≠ 0)
    (hH : Hf.ContDiff 2) (hD : D.ContDiff 2) (hJ : J.ContDiff 1)
    (eqA : Jtot = J + dtV D) (eqC : curl Hf = κ • Jtot) :
    div J + dt (div D) = 0 := by
  have hdtD := dtV_contDiff hD
  have hsum : (J + dtV D).ContDiff 1 :=
    ⟨hJ.1.add hdtD.1, hJ.2.1.add hdtD.2.1, hJ.2.2.add hdtD.2.2⟩
  have h1 : div (curl Hf) = 0 := div_curl hH
  rw [eqC, eqA, div_smul κ hsum, div_add hJ hdtD, div_dtV hD] at h1
  funext p
  have h2 := congrFun h1 p
  simp only [Pi.smul_apply, Pi.add_apply, Pi.zero_apply, smul_eq_mul] at h2 ⊢
  exact (mul_eq_zero.mp h2).resolve_left hκ

/-- **Maxwell 1865, signs as transcribed.** Equations (A) `p' = p + df/dt`, (C) `curl H = 4π p'`,
(G) `e + div D = 0` and (H) `de/dt + div J = 0` together force the conduction current to be
divergence-free and the free charge density to be constant in time. -/
theorem charge_frozen_1865 {Hf D J Jtot : VectorField} {e : ScalarField}
    (hH : Hf.ContDiff 2) (hD : D.ContDiff 2) (hJ : J.ContDiff 1)
    (eqA : Jtot = J + dtV D) (eqC : curl Hf = (4 * Real.pi) • Jtot)
    (eqG : e + div D = 0) (eqH : dt e + div J = 0) :
    div J = 0 ∧ dt e = 0 := by
  have hπ : (4 * Real.pi) ≠ 0 := by positivity
  have key := div_J_add_dt_div_D hπ hH hD hJ eqA eqC
  have he : e = -(div D) := eq_neg_of_add_eq_zero_left eqG
  have hdte : dt e = -(dt (div D)) := by rw [he]; exact pd_neg
  constructor
  · funext p
    have a := congrFun key p
    have b := congrFun eqH p
    have c := congrFun hdte p
    simp only [Pi.add_apply, Pi.zero_apply, Pi.neg_apply] at a b c ⊢
    linarith
  · funext p
    have a := congrFun key p
    have b := congrFun eqH p
    have c := congrFun hdte p
    simp only [Pi.add_apply, Pi.zero_apply, Pi.neg_apply] at a b c ⊢
    linarith

/-- **Treatise sign (J): `ρ = div D`.** Continuity is then a theorem of (A) and (C); equation (H)
is redundant. -/
theorem continuity_of_treatise_sign {Hf D J Jtot : VectorField} {ρ : ScalarField}
    (hH : Hf.ContDiff 2) (hD : D.ContDiff 2) (hJ : J.ContDiff 1)
    (eqA : Jtot = J + dtV D) (eqC : curl Hf = (4 * Real.pi) • Jtot)
    (eqJ : ρ = div D) :
    dt ρ + div J = 0 := by
  have hπ : (4 * Real.pi) ≠ 0 := by positivity
  have key := div_J_add_dt_div_D hπ hH hD hJ eqA eqC
  rw [eqJ, add_comm]
  exact key

end Maxwell

#print axioms Maxwell.charge_frozen_1865
#print axioms Maxwell.continuity_of_treatise_sign
#check @Maxwell.charge_frozen_1865
```

**File 2: gauge covariance of (B) and (D), and the scalar field of extended electrodynamics**

```lean
import Scratch1865

/-! Scratch: gauge covariance of Maxwell's (B) and (D), and the scalar field of
"extended electrodynamics". Not part of the project. -/

noncomputable section

namespace Maxwell

theorem curl_add {A B : VectorField} (hA : A.ContDiff 1) (hB : B.ContDiff 1) :
    curl (A + B) = curl A + curl B := by
  obtain ⟨hAx, hAy, hAz⟩ := hA
  obtain ⟨hBx, hBy, hBz⟩ := hB
  ext1 <;> simp only [curl, dx, dy, dz, VectorField.add_x, VectorField.add_y, VectorField.add_z,
    pd_add (diff1 hAz) (diff1 hBz), pd_add (diff1 hAy) (diff1 hBy), pd_add (diff1 hAx) (diff1 hBx)] <;>
    abel

theorem dtV_add {A B : VectorField} (hA : A.ContDiff 1) (hB : B.ContDiff 1) :
    dtV (A + B) = dtV A + dtV B := by
  obtain ⟨hAx, hAy, hAz⟩ := hA
  obtain ⟨hBx, hBy, hBz⟩ := hB
  ext1 <;> simp only [dtV, dt, VectorField.add_x, VectorField.add_y, VectorField.add_z,
    pd_add (diff1 hAz) (diff1 hBz), pd_add (diff1 hAy) (diff1 hBy), pd_add (diff1 hAx) (diff1 hBx)]

lemma grad_contDiff {χ : ScalarField} (h : _root_.ContDiff ℝ 2 χ) : (grad χ).ContDiff 1 :=
  ⟨contDiff_pd (n := 1) h _, contDiff_pd (n := 1) h _, contDiff_pd (n := 1) h _⟩

theorem dtV_grad {χ : ScalarField} (h : _root_.ContDiff ℝ 2 χ) : dtV (grad χ) = grad (dt χ) := by
  ext1 <;> simp only [dtV, grad, dt, dx, dy, dz]
  · rw [pd_comm h eT eX]
  · rw [pd_comm h eT eY]
  · rw [pd_comm h eT eZ]

theorem grad_sub {f g : ScalarField} (hf : Differentiable ℝ f) (hg : Differentiable ℝ g) :
    grad (f - g) = grad f - grad g := by
  ext1 <;> simp only [grad, dx, dy, dz, VectorField.sub_x, VectorField.sub_y, VectorField.sub_z,
    pd_sub hf hg]

/-- Gauge covariance of (B): `curl (A + ∇χ) = curl A`. -/
theorem curl_gauge {A : VectorField} {χ : ScalarField} (hA : A.ContDiff 1)
    (hχ : _root_.ContDiff ℝ 2 χ) : curl (A + grad χ) = curl A := by
  rw [curl_add hA (grad_contDiff hχ), curl_grad hχ]
  ext1 <;> simp

/-- Maxwell's Art. 616 transformation `A ↦ A + ∇χ` with `Ψ` left alone changes the
electromotive force (D) by `−∇(∂χ/∂t)`. -/
theorem emf_gauge_vector_only {A v : VectorField} {Ψ χ : ScalarField} (hA : A.ContDiff 1)
    (hχ : _root_.ContDiff ℝ 2 χ) :
    cross v (curl (A + grad χ)) - dtV (A + grad χ) - grad Ψ
      = (cross v (curl A) - dtV A - grad Ψ) - grad (dt χ) := by
  rw [curl_gauge hA hχ, dtV_add hA (grad_contDiff hχ), dtV_grad hχ]
  ext1 <;> simp <;> abel

/-- The full gauge transformation `A ↦ A + ∇χ`, `Ψ ↦ Ψ − ∂χ/∂t` leaves (D) invariant, for any
velocity field `v` of the conductor. -/
theorem emf_gauge_invariant {A v : VectorField} {Ψ χ : ScalarField} (hA : A.ContDiff 1)
    (hΨ : Differentiable ℝ Ψ) (hχ : _root_.ContDiff ℝ 2 χ) :
    cross v (curl (A + grad χ)) - dtV (A + grad χ) - grad (Ψ - dt χ)
      = cross v (curl A) - dtV A - grad Ψ := by
  rw [curl_gauge hA hχ, dtV_add hA (grad_contDiff hχ), dtV_grad hχ,
    grad_sub hΨ (differentiable_pd hχ eT)]
  ext1 <;> simp <;> abel

/-! ### Extended electrodynamics: `□C = μ₀ (∂ρ/∂t + div J)` -/

/-- d'Alembertian `k ∂²/∂t² − ∇²` with `k = 1/c²`. -/
def box (k : ℝ) (f : ScalarField) : ScalarField :=
  k • dt (dt f) - (dx (dx f) + dy (dy f) + dz (dz f))

lemma cd2_of_cd3 {f : ScalarField} (hf : _root_.ContDiff ℝ 3 f) : _root_.ContDiff ℝ 2 f :=
  hf.of_le (by norm_num)

lemma pd2_comm {f : ScalarField} (hf : _root_.ContDiff ℝ 3 f) (u w : Spacetime) :
    pd u (pd u (pd w f)) = pd w (pd u (pd u f)) := by
  rw [pd_comm (cd2_of_cd3 hf) u w, pd_comm (contDiff_pd (n := 2) hf u) u w]

lemma diff_pd2 {f : ScalarField} (hf : _root_.ContDiff ℝ 3 f) (u : Spacetime) :
    Differentiable ℝ (pd u (pd u f)) :=
  diff1 (contDiff_pd (n := 1) (contDiff_pd (n := 2) hf u) u)

/-- `□` commutes with any first partial derivative on `C³` fields. -/
lemma box_pd (k : ℝ) {f : ScalarField} (hf : _root_.ContDiff ℝ 3 f) (w : Spacetime) :
    box k (pd w f) = pd w (box k f) := by
  have hsm : Differentiable ℝ (k • pd eT (pd eT f)) := (diff_pd2 hf eT).const_smul k
  have h12 : Differentiable ℝ (pd eX (pd eX f) + pd eY (pd eY f)) :=
    (diff_pd2 hf eX).add (diff_pd2 hf eY)
  have h123 : Differentiable ℝ (pd eX (pd eX f) + pd eY (pd eY f) + pd eZ (pd eZ f)) :=
    h12.add (diff_pd2 hf eZ)
  simp only [box, dt, dx, dy, dz]
  rw [pd_sub hsm h123, pd_const_smul k (diff_pd2 hf eT), pd_add h12 (diff_pd2 hf eZ),
    pd_add (diff_pd2 hf eX) (diff_pd2 hf eY),
    pd2_comm hf eT w, pd2_comm hf eX w, pd2_comm hf eY w, pd2_comm hf eZ w]

lemma pd2_add {f g : ScalarField} (hf : _root_.ContDiff ℝ 2 f) (hg : _root_.ContDiff ℝ 2 g)
    (u : Spacetime) : pd u (pd u (f + g)) = pd u (pd u f) + pd u (pd u g) := by
  rw [pd_add (differentiable_of_contDiff2 hf) (differentiable_of_contDiff2 hg),
    pd_add (differentiable_pd hf u) (differentiable_pd hg u)]

lemma pd2_smul (c : ℝ) {f : ScalarField} (hf : _root_.ContDiff ℝ 2 f) (u : Spacetime) :
    pd u (pd u (c • f)) = c • pd u (pd u f) := by
  rw [pd_const_smul c (differentiable_of_contDiff2 hf), pd_const_smul c (differentiable_pd hf u)]

lemma box_add (k : ℝ) {f g : ScalarField} (hf : _root_.ContDiff ℝ 2 f)
    (hg : _root_.ContDiff ℝ 2 g) : box k (f + g) = box k f + box k g := by
  simp only [box, dt, dx, dy, dz, pd2_add hf hg, smul_add]
  abel

lemma box_smul (k c : ℝ) {f : ScalarField} (hf : _root_.ContDiff ℝ 2 f) :
    box k (c • f) = c • box k f := by
  simp only [box, dt, dx, dy, dz, pd2_smul c hf, smul_sub, smul_add, smul_comm k c]

/-- Componentwise d'Alembertian of a vector field. -/
def boxV (k : ℝ) (A : VectorField) : VectorField := ⟨box k A.x, box k A.y, box k A.z⟩

/-- `□ (div A + k ∂φ/∂t) = div (□A) + k ∂(□φ)/∂t` for `C³` potentials: the d'Alembertian commutes
with the Lorenz operator. -/
theorem box_lorenz (k : ℝ) {A : VectorField} {φ : ScalarField} (hA : A.ContDiff 3)
    (hφ : _root_.ContDiff ℝ 3 φ) :
    box k (div A + k • dt φ) = div (boxV k A) + k • dt (box k φ) := by
  obtain ⟨hx, hy, hz⟩ := hA
  have c2 : ∀ {f : ScalarField} (_ : _root_.ContDiff ℝ 3 f) (u : Spacetime),
      _root_.ContDiff ℝ 2 (pd u f) := fun h u => contDiff_pd (n := 2) h u
  have hxy : _root_.ContDiff ℝ 2 (pd eX A.x + pd eY A.y) := (c2 hx eX).add (c2 hy eY)
  have hxyz : _root_.ContDiff ℝ 2 (pd eX A.x + pd eY A.y + pd eZ A.z) := hxy.add (c2 hz eZ)
  have hkφ : _root_.ContDiff ℝ 2 (k • pd eT φ) := (c2 hφ eT).const_smul k
  simp only [div, boxV, dt, dx, dy, dz]
  rw [box_add k hxyz hkφ, box_add k hxy (c2 hz eZ), box_add k (c2 hx eX) (c2 hy eY),
    box_smul k k (c2 hφ eT), box_pd k hx eX, box_pd k hy eY, box_pd k hz eZ, box_pd k hφ eT]

/-- **Extended electrodynamics.** If the potentials obey `□φ = ρ/ε₀` and `□A = μ₀ J` with *no*
gauge condition (`1/c² = ε₀ μ₀`), then the scalar field `C = div A + (1/c²) ∂φ/∂t` obeys
`□C = μ₀ (∂ρ/∂t + div J)`: it is sourced only by a violation of charge continuity. -/
theorem box_C_eq_continuity_anomaly {ε₀ μ₀ : ℝ} (hε : ε₀ ≠ 0) {A J : VectorField}
    {φ ρ : ScalarField} (hA : A.ContDiff 3) (hφ : _root_.ContDiff ℝ 3 φ)
    (hρ : Differentiable ℝ ρ) (hJ : J.ContDiff 1)
    (wave_φ : box (ε₀ * μ₀) φ = (1 / ε₀) • ρ) (wave_A : boxV (ε₀ * μ₀) A = μ₀ • J) :
    box (ε₀ * μ₀) (div A + (ε₀ * μ₀) • dt φ) = μ₀ • (dt ρ + div J) := by
  rw [box_lorenz _ hA hφ, wave_A, wave_φ, div_smul μ₀ hJ]
  simp only [dt]
  rw [pd_const_smul (1 / ε₀) hρ]
  funext p
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  field_simp
  ring

/-- Corollary: for a charge-conserving source the scalar field obeys the free wave equation. -/
theorem box_C_eq_zero_of_continuity {ε₀ μ₀ : ℝ} (hε : ε₀ ≠ 0) {A J : VectorField}
    {φ ρ : ScalarField} (hA : A.ContDiff 3) (hφ : _root_.ContDiff ℝ 3 φ)
    (hρ : Differentiable ℝ ρ) (hJ : J.ContDiff 1)
    (wave_φ : box (ε₀ * μ₀) φ = (1 / ε₀) • ρ) (wave_A : boxV (ε₀ * μ₀) A = μ₀ • J)
    (continuity : dt ρ + div J = 0) :
    box (ε₀ * μ₀) (div A + (ε₀ * μ₀) • dt φ) = 0 := by
  rw [box_C_eq_continuity_anomaly hε hA hφ hρ hJ wave_φ wave_A, continuity, smul_zero]

end Maxwell

#print axioms Maxwell.emf_gauge_invariant
#print axioms Maxwell.emf_gauge_vector_only
#print axioms Maxwell.box_C_eq_continuity_anomaly
#print axioms Maxwell.box_C_eq_zero_of_continuity
```

**Numerical methods, for reproduction.** The extended-electrodynamics run solves ∂C/∂t = ρ − ∇·E and ∂E/∂t = −∂C/∂r − J in spherical symmetry (units c = ε₀ = μ₀ = 1) on a staggered radial grid with spacing 0.02 and leapfrog time step 0.01, to radius 60. The anomalous source is a Gaussian charge density of width 0.15 oscillating in place at wavelength 4 with J = 0. The conserved source is a breathing cloud defined through its enclosed charge, with ρ and J built from differences of that function so that continuity holds exactly on the grid. The ModMax runs solve ∂B/∂t = −∂E/∂z and ∂D/∂t = −∂H/∂z with the three-phase law given in Project 3, using minmod-limited linear reconstruction, a Rusanov flux with unit maximum speed and two-stage Heun time stepping, on 12,000 cells over a length of 120 with Gaussian pulses of unit amplitude and width 3. The Legendre–Fenchel check maximizes D·E − ℒ(E, B) over E by Nelder–Mead from twelve starting points for each field pair. The scripts are in the session scratch directory and are not archived.
