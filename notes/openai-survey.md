# Survey of Recent OpenAI Mathematics and Physics Releases (2025–2026)

> **Status.** Entries are labelled **VERIFIED** (source opened and checked) or **UNVERIFIED**. "Verified" means the source says what we report, **not** that the mathematical claims in it are correct: the results surveyed are mostly AI-generated and largely not yet refereed.

*Survey compiled December 17, 2026. Every `openai.com`, `github.com/openai/*`, and `arxiv.org` entry marked **VERIFIED** was opened directly via HTTP and checked against its source text; entries whose primary social-media or gated pages could not be opened directly are explicitly marked **UNVERIFIED** (with secondary coverage noted).*

---

## 1. Executive Summary

Between mid-2025 and December 2026, OpenAI's mathematics and theoretical physics output escalated from competition-level proof synthesis (IMO 2025) and collaborative human–AI case studies (`GPT-5`, `GPT-5.2`) into bulk autonomous production of frontier-level mathematical manuscripts accompanied by partial Lean 4 formalizations:

1. **Collaborative theoretical physics breakthroughs (Feb–Nov 2026):**
   - *Single-minus gluon* ([arXiv:2602.12176](https://arxiv.org/abs/2602.12176)) and *graviton* ([arXiv:2603.04330](https://arxiv.org/abs/2603.04330)) tree amplitudes with Strominger, Skinner, Guevara, Lupsasca, and Weil (`GPT-5.2`).
   - A claimed constructive QFT existence proof for 4D QCD, pure Yang–Mills, and a GUT completion of the Standard Model (Oct 26, 2026; artifacts withheld pending review by an external group led by David Gross, Arthur Jaffe, Michael Douglas, Igor Klebanov, and Nikita Nekrasov).
   - Nathaniel Craig's *A gauge-invariant measure for lattice chiral fermions* ([arXiv:2610.09093](https://arxiv.org/abs/2610.09093), blog post Nov 15, 2026) using `GPT-6 Astra`.
2. **Standalone landmark math releases (May–Sept 2026):**
   - Disproof of the 1946 Erdős planar unit-distance conjecture (May 20, 2026; independently verified and sharpened by Alon–Bloom–Gowers–Litt–Sawin–Shankar in [arXiv:2605.20695](https://arxiv.org/abs/2605.20695) and [arXiv:2605.20579](https://arxiv.org/abs/2605.20579)).
   - *Ten advances in mathematics and theoretical computer science* ([`openai/ten-proofs`](https://github.com/openai/ten-proofs), Aug 1, 2026; Lean-formalized, produced by an internal version of Astra).
   - *Finite time blowup for Navier–Stokes and Euler equations* ([`openai/NavierStokesAndEuler`](https://github.com/openai/NavierStokesAndEuler), Sept 8, 2026; forced 3D Navier–Stokes finite-time singularity with Lean 4 formalization).
3. **The `github.com/openai/math` bulk release (Oct 6 – Dec 14, 2026):**
   - **752 active manuscripts** organized into **380 result families** across **17 mathematical disciplines**, plus **31 archived/withdrawn/superseded directories** (**783 directories** total under `preprints/`).
   - Produced by an unnamed internal frontier reasoning model (~3 hours of ChatGPT Pro thinking compute per result across ~4,000 posed open problems, per `README.md`).
   - **Verification status & caveats:** 375 of the 752 active manuscripts are directly linked to Lean 4 scope documents (`lean/docs/*.md`, 253 family docs) or `lean/formalization.yaml` (200 source PDFs, 293 Comparator `main_results` across 231 unique Comparator configs; ~42% top-line results per OpenAI). Crucially, **`lean/formalization.yaml` explicitly marks `review: status: unchecked`**, several `lean/docs/` files note that only a supporting theorem or alternative proof is formalized, and **3 manuscripts were already withdrawn on Oct 6–7, 2026** (sign error in *Algebraicity of Weil classes on split abelian eightfolds*, cascading to two K3/Kuga–Satake papers) alongside **14 proof-repair revisions**. Independent human verification of the vast majority of the 752 preprints remains ongoing.

---

## 2. OpenAI 2025–2026 Blog Posts, Research Announcements, and Collaborations (Math & Physics)

| Date | Title & Link | Verification | Summary |
|---|---|---|---|
| **Feb 28, 2025** | [1,000 Scientist AI Jam Session: Advancing science with the U.S. national labs](https://openai.com/global-affairs/1000-scientist-ai-jam-session/) | **VERIFIED** (opened) | OpenAI partnered with nine U.S. DOE national labs to test reasoning models on open scientific problems across physics, chemistry, materials, and biology. |
| **Jul 19, 2025** | Experimental reasoning model achieves IMO 2025 gold-medal score (35/42; 5/6 problems) — announced on X by Alexander Wei, Noam Brown, and Sheryl Hsu | **UNVERIFIED directly** (X post not opened; corroborated by secondary press & Dec 2025 OpenAI FrontierScience post) | General-purpose natural-language reasoning model (separate from public GPT-5) scored 35/42 under standard 4.5-hour no-tools IMO rules, graded by former IMO medalists. |
| **Oct 2025** | GPT-5-pro and Erdős problems literature-search controversy (e.g., Erdős #339) — X posts by Sébastien Bubeck & commentary by Terence Tao | **UNVERIFIED directly** (X threads not opened; corroborated by secondary coverage) | Initial claims that GPT-5 solved open Erdős problems were clarified: in several cases GPT-5 performed deep literature retrieval finding obscure existing proofs rather than novel proofs, prompting community debate on novelty vs. retrieval. |
| **Nov 20, 2025** | [Early experiments in accelerating science with GPT-5](https://openai.com/index/accelerating-science-gpt-5/) · Paper: [arXiv:2511.16072](https://arxiv.org/abs/2511.16072) (Bubeck et al., 14 authors incl. Gowers, Lupsasca, Sawhney) | **VERIFIED** (both opened) | Launch framing of "OpenAI for Science"; compiles real research case studies where GPT-5 helped researchers across math, theoretical physics (e.g., black-hole symmetries), astronomy, CS, biology, and materials science, explicitly documenting limitations. |
| **Dec 11, 2025** | [Advancing science and math with GPT-5.2](https://openai.com/index/gpt-5-2-for-science-and-math/) | **VERIFIED** (opened) | Reports GPT-5.2 Pro/Thinking SOTA gains on GPQA Diamond and FrontierMath, highlighting reliability improvements in mathematical proof generation and scientific derivations. |
| **Dec 16, 2025** | [Evaluating AI's ability to perform scientific research tasks](https://openai.com/index/frontierscience/) (FrontierScience) | **VERIFIED** (opened) | Introduces the **FrontierScience** benchmark (Olympiad + open-ended rubric-graded Research tracks) covering physics, chemistry, and biology to replace saturated benchmarks like GPQA. |
| **Feb 12–13, 2026** | [GPT-5.2 derives a new result in theoretical physics](https://openai.com/index/new-result-theoretical-physics/) · Paper: *Single-minus gluon tree amplitudes are nonzero*, [arXiv:2602.12176](https://arxiv.org/abs/2602.12176) (Guevara, Lupsasca, Skinner, Strominger, Weil) | **VERIFIED** (both opened) | Shows single-minus tree-level $n$-gluon amplitudes are nonzero in a "half-collinear" regime (Klein $(2,2)$ signature / complexified momenta). GPT-5.2 Pro spotted the closed-form pattern from small-$n$ cases; an internal model produced a ~12-hour proof later verified by the authors. |
| **Feb 20, 2026** | [Our First Proof submissions](https://openai.com/index/first-proof-submissions/) · [PDF report](https://cdn.openai.com/pdf/a430f16e-08c6-49c7-9ed0-ce5368b71d3c/1stproof_oai.pdf) · Benchmark: [arXiv:2602.05192](https://arxiv.org/abs/2602.05192) (Abouzaid et al.) | **VERIFIED** (blog, arXiv, and PDF URL HTTP 200) | OpenAI submitted an internal model's end-to-end proof attempts to the 10 research-level, previously unpublished *First Proof* mathematics questions. |
| **Mar 4, 2026** | [Extending single-minus amplitudes to gravitons](https://openai.com/index/extending-single-minus-amplitudes-to-gravitons/) · Paper: *Single-minus graviton tree amplitudes are nonzero*, [arXiv:2603.04330](https://arxiv.org/abs/2603.04330) (Guevara, Lupsasca, Skinner, Strominger, Weil) | **VERIFIED** (both opened) | Extends the half-collinear single-minus result to tree-level $n$-graviton scattering via a Berends–Giele recursion solved as a sum over trees, with GPT-5.2 Pro assisting derivation and verification. |
| **May 20, 2026** | [An OpenAI model has disproved a central conjecture in discrete geometry](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) · [Proof PDF](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf) · Human follow-ups: [arXiv:2605.20695](https://arxiv.org/abs/2605.20695) (Alon et al.), [arXiv:2605.20579](https://arxiv.org/abs/2605.20579) (Sawin) | **VERIFIED** (blog & both arXiv papers opened) | Internal reasoning model disproved Erdős's 1946 planar unit-distance conjecture ($\nu(n) \le n^{1+o(1)}$) using algebraic number theory / Golod–Shafarevich class-field towers to obtain $\nu(n) \ge n^{1+\delta}$. Human mathematicians independently verified and sharpened it to $n^{1.014}$. |
| **Jul 28, 2026** | [Scientific computing in the age of agentic AI](https://openai.com/index/scientific-computing-agentic-ai/) | **VERIFIED** (opened) | Field report on coding agents modernizing scientific computing pipelines across genomics and computational science. |
| **Aug 1, 2026** | [Ten advances in mathematics and theoretical computer science](https://openai.com/index/ten-advances-in-mathematics/) · Repo: [`openai/ten-proofs`](https://github.com/openai/ten-proofs) · [Paper PDF](https://cdn.openai.com/pdf/ten-proofs-oai.pdf) | **VERIFIED** (blog & repo README opened) | Internal version of Astra (~$2,000 in Sol-rate tokens) produced 10 Lean-formalized results: sphere packing down to Cohn–Elkies threshold, binary/spherical codes, non-sofic groups, disproof of Connes's rigidity conjecture, permanent arithmetic-formula lower bounds, exponential quantum parallel repetition, CVP approximation hardness, Ehrhart's volume conjecture, Erdős #183 (multicolor triangle Ramsey), and Erdős #146/#180 (extremal graph theory). |
| **Sep 8, 2026** | [On the Navier–Stokes Millennium Prize Problem](https://openai.com/index/navier-stokes-solution/) · Repo: [`openai/NavierStokesAndEuler`](https://github.com/openai/NavierStokesAndEuler) · [NS PDF](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf) · [Euler PDF](https://cdn.openai.com/pdf/315b36cd-ec98-4023-8342-93345194ece1/euler.pdf) | **VERIFIED** (blog & repo README opened) | Claims a Lean-formalized finite-time blowup proof for 3D incompressible Navier–Stokes (with smooth forcing, starting from rest, finite energy) and Euler equations, produced by an internal model "significantly more capable than GPT-6 Astra." |
| **Sep 21, 2026** | [Advisory Group on Mathematics and Artificial Intelligence](https://openai.com/index/advisory-group-on-mathematics-and-ai/) | **VERIFIED** (opened) | Discloses that an internal model trained starting Aug 28 resolved >100 open problems; responds to the open letter *"A Severe Misalignment of AI in Mathematics"* by coordinating with an independent, unpaid IAS-hosted advisory group (Charles, De Lellis, Gowers, Hairer, Srivastava, Tillmann, Vakil, Witten, Wood). |
| **Oct 6, 2026** *(updated Oct 15)* | [Sharing AI progress in mathematics](https://openai.com/index/sharing-ai-progress-in-mathematics/) · Repo: [`openai/math`](https://github.com/openai/math) | **VERIFIED** (blog & repo opened) | Launches the public `github.com/openai/math` repository (initially ~719–722 manuscripts across 17 fields, ~42% formalized in Lean 4); Oct 15 update announces a $5M contribution to a Simons Foundation initiative to support human evaluation of AI-generated math. |
| **Oct 26, 2026** | [Working with academic communities to build scientific understanding](https://openai.com/index/building-scientific-understanding-with-academic-communities/) | **VERIFIED** (opened) | Announces three results under three different release protocols: (1) *Local smoothing / Kakeya / Stein restriction* (released directly in `openai/math` + Lean); (2) *Exponential Time Hypothesis is false* (released in `openai/math` + Lean alongside working group led by Impagliazzo, Paturi, Williams); (3) **Existence of 4D QCD, pure Yang–Mills, and a GUT completion of the Standard Model** via Balaban's constructive QFT approach — **artifacts withheld** at the request of an external physics shepherding group (David Gross, Michael Douglas, Arthur Jaffe, Igor Klebanov, Nikita Nekrasov). |
| **Nov 15, 2026** | [Our new blog for science](https://openai.com/index/our-new-blog-for-science/) & [A step toward defining the Standard Model on a lattice](https://openai.com/index/step-toward-defining-the-standard-model/) · Paper: [arXiv:2610.09093](https://arxiv.org/abs/2610.09093) (Nathaniel Craig, Oct 6, 2026) | **VERIFIED** (both blogs & arXiv opened) | Launches the OpenAI science blog with guest post by Nathaniel Craig (UCSB / visiting scientist at OpenAI) describing how `GPT-6 Astra` turned his strategy into a detailed proof constructing a gauge-invariant measure for 4D lattice overlap chiral fermions covering the Standard Model (Lüscher reconstruction framework). |
| **Nov 16, 2026** | [Science at the Frontier: How scientists use ChatGPT](https://openai.com/index/science-at-the-frontier/) | **VERIFIED** (opened) | Survey of >1,800 scientists on daily AI usage in research workflows and expectations for discovery. |
| **Nov 23–24, 2026** | `openai/math` update (families 379–380): *Euclidean geometry in the asymptotic spectrum of tensors*, $\omega = 9/4$, $\mathrm{VF}\subsetneq\mathrm{VBP}\subsetneq\mathrm{VP}\subsetneq\mathrm{VNP}$, sunflowers, strongly polynomial LP, Hirsch counterexample · Also [Searching for distant planets with Astra](https://openai.com/index/searching-for-distant-planets-with-astra/) | **VERIFIED** (`history.md`, repo, and astronomy blog opened) | Adds 9 manuscripts across families 379–380 (plus Nov 23 *VP and VNP are different*) with Lean formalizations of selected results; separately posts exoplanet discovery collaboration using Codex + Astra on Kepler/TESS data. |
| **Dec 4, 12, 14, 2026** | `openai/math` updates (families 381–385): exotic 4-spheres (Dec 4), *Arithmetic tensor geometry* / Schanuel / $abc$ / Vojta / Extended RH for Dedekind $\zeta_K$ (Dec 12), Beal's conjecture & powerful progressions (Dec 14) | **VERIFIED** (`history.md`, `CONTENTS.md`, `lean/docs/381–385.md` opened) | Adds 22 manuscripts across families 381–385 with partial Lean formalizations (e.g., exotic 4-sphere, ERH/RH/GRH, Beal/FLT). Notes concurrent work by Levent Alpöge using Claude on Dec 7, 2026. *(Note: a Dec 14 post titled "Preserving human understanding in the age of superintelligence" appeared in OpenAI site links, but its URL could not be resolved directly — **UNVERIFIED**.)* |

---

## 3. Overview of `github.com/openai/math`

- **Repository:** [`https://github.com/openai/math`](https://github.com/openai/math) (inspected December 17, 2026)
- **Scale:** **752 active manuscripts** across **380 result families** (family IDs `001`–`385`, skipping withdrawn/removed IDs `045`, `061`, `070`, `123`, `163`) and **17 disciplines**, plus **31 archived/withdrawn/superseded directories** under `preprints/` (**783 directories total**).
- **Lean 4 formalization metrics (computed directly from `CONTENTS.md`, `lean/formalization.yaml`, and all 253 `lean/docs/*.md` files):**
  - **253 / 380 families (66.6%)** have a `lean/docs/NNN.md` formalization scope document.
  - **375 / 752 active manuscripts (49.9%)** are explicitly referenced in a `lean/docs/NNN.md` file or `lean/formalization.yaml` (198 in `formalization.yaml` + 177 additional manuscripts linked in `lean/docs/*.md`; note that some scope docs formalize only a supporting theorem or alternative proof).
  - **140 / 752 active manuscripts (18.6%)** belong to a family with Lean docs for a *sibling* manuscript, without themselves being linked in the doc.
  - **237 / 752 active manuscripts (31.5%)** have no Lean formalization in the repository.
  - `lean/formalization.yaml` lists **293 Comparator `main_results`** across **231 unique Comparator configs**, and explicitly records `review: status: unchecked`.
- **Quality / retraction history (`history.md`):**
  - **3 manuscripts withdrawn** on Oct 6–7, 2026 (*Algebraicity of Weil classes on split abelian eightfolds*, *Algebraicity of Kuga–Satake Correspondences for K3 Surfaces*, *The rational Hodge conjecture for products of K3 surfaces*) due to a sign error in a stabilization-trace argument.
  - **14 manuscripts revised** on Oct 6–7, 2026 with proof repairs/corrected statements (Ashkin–Teller/Lipschitz heights, Kähler MMP, hypersymplectic four-manifolds, incompressible box transport, BSD), plus **13 citation-updated manuscripts** (leaving 27 archived earlier editions in `preprints/`).

### Breakdown by Mathematical Discipline

| Discipline | Families | Manuscripts | Families w/ Lean doc | Manuscripts directly linked to Lean (`lean/docs` or `formalization.yaml`) | In `formalization.yaml` |
|---|---:|---:|---:|---:|---:|
| Number theory | 35 | 74 | 21 | 34 | 21 |
| Algebraic and complex geometry | 36 | 86 | 9 | 12 | 10 |
| Real and complex analysis | 16 | 27 | 11 | 14 | 9 |
| Convex and metric geometry | 15 | 30 | 13 | 24 | 13 |
| Theoretical computer science | 43 | 83 | 38 | 68 | 42 |
| Dynamical systems and ergodic theory | 12 | 19 | 9 | 9 | 2 |
| Combinatorics | 37 | 50 | 33 | 40 | 20 |
| Algebra | 18 | 29 | 10 | 14 | 11 |
| Probability and statistical mechanics | 29 | 105 | 19 | 41 | 12 |
| Mathematical logic | 6 | 8 | 6 | 7 | 5 |
| Group theory | 14 | 22 | 12 | 16 | 8 |
| Mathematical physics | 25 | 59 | 17 | 23 | 7 |
| Operator algebras | 19 | 31 | 15 | 16 | 7 |
| Topology | 19 | 32 | 4 | 9 | 2 |
| Functional analysis | 11 | 19 | 10 | 18 | 16 |
| Differential geometry | 29 | 49 | 15 | 17 | 10 |
| Partial differential equations | 16 | 29 | 11 | 13 | 3 |
| **Total (active catalog)** | **380** | **752** | **253** | **375** | **198** |

### Spotlight: Physics and Mathematical-Physics Highlights in `openai/math`

Beyond the dedicated **Mathematical physics** section (**25 families, 59 manuscripts**), physics-critical problems also appear in **Probability and statistical mechanics** (29 families, 105 manuscripts — e.g., Mézard–Parisi diluted spin glasses, 2D $O(n)$ models, Ashkin–Teller currents, Ising/Potts, Coulomb renormalized energy), **Partial differential equations** (16 families, 29 manuscripts — e.g., 3D relativistic Vlasov–Maxwell, forced Navier–Stokes computation, local smoothing for waves), and **Operator algebras** (19 families, 31 manuscripts). Highlights from Mathematical Physics (families 260–284):

- **General Relativity:** *Spacetime Penrose inequalities* (family 260, 13 manuscripts; partial Lean for Bondi–Penrose end replacement), *Strong cosmic censorship near two-ended Kerr data* (family 264, 3 manuscripts, unformalized).
- **Quantum Many-Body / Condensed Matter:** *Anderson localization/delocalization* in 2D and $d \ge 3$ (family 261, supporting Lean), *2D area law & PEPS for gapped systems* (family 265, unformalized), *Positive-temperature BEC & quantum depletion in dilute hard-sphere Bose gas* (family 267, 5 manuscripts, Lean for ground-state BEC), *Spin-1 Haldane gap* (family 268, unformalized), *Uniform Laughlin spectral gap & disorder stability* (family 269, Lean for unperturbed gap), *Bloch's law & spontaneous magnetization in 3D quantum Heisenberg ferromagnet* (family 271, 4 manuscripts, Lean for spontaneous magnetization), *Sharp matrix Lieb–Thirring inequalities* (family 262, Lean), *Ionization conjecture & failure of Kohn–Sham ensemble representation* (families 263 & 278).
- **High-Energy / QFT / String Matrix Models:** *SU($N$) BFSS matrix model threshold & positive-energy bound states* (family 270, unformalized), *Strongly rational unitary VOAs and conformal nets* (family 280, Lean for first construction step), *Scale symmetry $\implies$ local conformal symmetry in 4D operational QFT* (family 282, unformalized).
- **Quantum Information & Quantum Complexity:** *Exactly 3 mutually unbiased bases in dimension 6* (family 266, Lean + C++/Python checker), *Entanglement without distillable secret key in local dimension 10* (family 272, Lean for PPT counterexample), *Entropy photon-number inequality* (family 273, Lean), *Parity $\notin \mathrm{QAC}^0$* (family 274, Lean), *QMA-hardness of continuum Coulomb energy* (family 275, Lean), *Classical capacity of generalized amplitude damping* (family 276, Lean), *Threshold parallel repetition for entangled games* (family 277, Lean), *Exact quantum factoring over a fixed finite gate set* (family 279, Lean), *QAOA attains SK ground-state energy* (family 281, Lean), *Polynomial-time unitary synthesis from a Boolean oracle* (family 283, unformalized), *Nearly quartic randomized vs. quantum query separation* (family 284, unformalized).

---

## 4. Complete Verified Catalog of Every Preprint in `github.com/openai/math`

Every one of the **752 active manuscripts** in `CONTENTS.md` (grouped by the 17 official disciplines from `overview.pdf`, with family number, exact title, PDF link, date and formal verification status), followed by all **31 archived / withdrawn / superseded directories** in `preprints/` (totaling all **783 directories**).

> **Note on this public edition.** The working copy of this survey reproduced each manuscript's abstract. Those abstracts are the authors' text, not ours, so they are omitted here; follow the PDF link (or `CONTENTS.md` in `openai/math`) for each abstract. Titles, dates, links and the verification status columns are our own compilation.

### Number theory (35 families, 74 manuscripts)

**1. [Milne's rationality conjecture for abelian varieties](https://github.com/openai/math/blob/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/paper.pdf)**
- **Date:** October 7, 2026 | **Field:** Number theory (Family 001) | **Formally verified:** No (unformalized)

**2. [Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank](https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf)**
- **Date:** October 7, 2026 | **Field:** Number theory (Family 002) | **Formally verified:** No (unformalized)

**3. [The Selmer converse for elliptic curves at every prime](https://github.com/openai/math/blob/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/main.pdf)**
- **Date:** October 7, 2026 | **Field:** Number theory (Family 002) | **Formally verified:** No (unformalized)

**4. [The two-primary Birch–Swinnerton-Dyer formula in Selmer corank at most one](https://github.com/openai/math/blob/main/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Number theory (Family 002) | **Formally verified:** No (unformalized)

**5. [The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re *s* > 7/8](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/paper.pdf)**
- **Date:** September 30, 2026 | **Field:** Number theory (Family 003) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/003.md`](https://github.com/openai/math/blob/main/lean/docs/003.md), 4 Comparator link(s); review `unchecked`)

**6. [The Quasi-Riemann Hypothesis (alternate 11/12 proof)](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/paper2.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 003) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 003 have [`lean/docs/003.md`](https://github.com/openai/math/blob/main/lean/docs/003.md))

**7. [Uniform exclusion of Landau–Siegel zeros](https://github.com/openai/math/blob/main/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/paper.pdf)**
- **Date:** October 1, 2026 | **Field:** Number theory (Family 003) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/003.md`](https://github.com/openai/math/blob/main/lean/docs/003.md), 4 Comparator link(s); review `unchecked`)

**8. [Hilbert’s tenth problem over the rational numbers](https://github.com/openai/math/blob/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/main.pdf)**
- **Date:** October 6, 2026 | **Field:** Number theory (Family 004) | **Formally verified:** No (unformalized)

**9. [A pointwise 2-converse for elliptic curves with rational two-torsion](https://github.com/openai/math/blob/main/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-October-7-2026/paper.pdf)**
- **Date:** October 7, 2026 | **Field:** Number theory (Family 004) | **Formally verified:** No (unformalized)

**10. [Catalan's constant is irrational](https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 005) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/005.md`](https://github.com/openai/math/blob/main/lean/docs/005.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**11. [Goldfeld's analytic density conjecture and the 2-converse for elliptic curves](https://github.com/openai/math/blob/main/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/paper.pdf)**
- **Date:** October 7, 2026 | **Field:** Number theory (Family 006) | **Formally verified:** No (unformalized)

**12. [The mean analytic rank of quadratic twists of elliptic curves](https://github.com/openai/math/blob/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Number theory (Family 006) | **Formally verified:** No (unformalized)

**13. [Ordinary two-point correlations of multiplicative functions](https://github.com/openai/math/blob/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 007) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/007.md`](https://github.com/openai/math/blob/main/lean/docs/007.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**14. [The Deligne-Drinfeld conjecture](https://github.com/openai/math/blob/main/preprints/The-Deligne-Drinfeld-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Number theory (Family 008) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/008.md`](https://github.com/openai/math/blob/main/lean/docs/008.md), 1 Comparator link(s); review `unchecked`)

**15. [Reconstruction of Function Fields from Mod-ℓ Milnor K-Theory](https://github.com/openai/math/blob/main/preprints/Reconstruction-of-Function-Fields-from-Mod-ell-Milnor-K-Theory-October-5-2026/mod-ell-bogomolov-pop.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 009) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 009 have [`lean/docs/009.md`](https://github.com/openai/math/blob/main/lean/docs/009.md))

**16. [Reconstruction from Milnor K-theory modulo the characteristic](https://github.com/openai/math/blob/main/preprints/Reconstruction-from-Milnor-K-theory-modulo-the-characteristic-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 009) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 009 have [`lean/docs/009.md`](https://github.com/openai/math/blob/main/lean/docs/009.md))

**17. [The Bogomolov-Pop reconstruction theorem](https://github.com/openai/math/blob/main/preprints/The-Bogomolov-Pop-reconstruction-theorem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Number theory (Family 009) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/009.md`](https://github.com/openai/math/blob/main/lean/docs/009.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**18. [Unrestricted pro-modularity at the prime two](https://github.com/openai/math/blob/main/preprints/Unrestricted-pro-modularity-at-the-prime-two-October-6-2026/two-adic-promodularity.pdf)**
- **Date:** October 6, 2026 | **Field:** Number theory (Family 010) | **Formally verified:** No (unformalized)

**19. [The Dimension of the Two-Adic Hecke Algebra at Odd Level](https://github.com/openai/math/blob/main/preprints/The-Dimension-of-the-Two-Adic-Hecke-Algebra-at-Odd-Level-October-5-2026/two-adic-hecke.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 010) | **Formally verified:** No (unformalized)

**20. [Fontaine–Mazur modularity at the prime 2](https://github.com/openai/math/blob/main/preprints/Fontaine-Mazur-modularity-at-the-prime-2-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Number theory (Family 010) | **Formally verified:** No (unformalized)

**21. [Weighted dilation graphs, smooth shifted primes and totient fibers](https://github.com/openai/math/blob/main/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 011) | **Formally verified:** No (unformalized)

**22. [The Poisson-Dirichlet law for prime predecessors](https://github.com/openai/math/blob/main/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 011) | **Formally verified:** No (unformalized)

**23. [Prime Predecessors with an Even Number of Prime Factors](https://github.com/openai/math/blob/main/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/paper.pdf)**
- **Date:** September 17, 2026 | **Field:** Number theory (Family 011) | **Formally verified:** No (unformalized)

**24. [The joint Dickman law for consecutive integers](https://github.com/openai/math/blob/main/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 012) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/012.md`](https://github.com/openai/math/blob/main/lean/docs/012.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**25. [The additive indecomposability of the primes](https://github.com/openai/math/blob/main/preprints/the-additive-indecomposability-of-the-primes-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 013) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/013.md`](https://github.com/openai/math/blob/main/lean/docs/013.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**26. [Global Arthur Enhancements of Cuspidal Excursion Parameters](https://github.com/openai/math/blob/main/preprints/Global-Arthur-Enhancements-of-Cuspidal-Excursion-Parameters-October-5-2026/manuscript.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 014) | **Formally verified:** No (unformalized)

**27. [Rationality of the Canonical Unramified Arthur Filtration](https://github.com/openai/math/blob/main/preprints/Rationality-of-the-Canonical-Unramified-Arthur-Filtration-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 014) | **Formally verified:** No (unformalized)

**28. [Ramanujan-Arthur Decompositions of Cuspidal Functions at Full Finite Level](https://github.com/openai/math/blob/main/preprints/Ramanujan-Arthur-Decompositions-of-Cuspidal-Functions-at-Full-Finite-Level-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 014) | **Formally verified:** No (unformalized)

**29. [Temperedness at ramified places for globally generic exceptional groups](https://github.com/openai/math/blob/main/preprints/Temperedness-at-ramified-places-for-globally-generic-exceptional-groups-October-5-2026/ramified-ramanujan.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 014) | **Formally verified:** No (unformalized)

**30. [The Restricted Geometric Langlands Equivalence in Positive Characteristic](https://github.com/openai/math/blob/main/preprints/The-Restricted-Geometric-Langlands-Equivalence-in-Positive-Characteristic-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 014) | **Formally verified:** No (unformalized)

**31. [Constructible tame Hecke eigensheaves in positive characteristic](https://github.com/openai/math/blob/main/preprints/Constructible-tame-Hecke-eigensheaves-in-positive-characteristic-October-5-2026/constructible-tame-hecke-eigensheaves-positive-characteristic.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 014) | **Formally verified:** No (unformalized)

**32. [Tame Hecke Eigensheaves with Several Marked Points](https://github.com/openai/math/blob/main/preprints/Tame-Hecke-Eigensheaves-with-Several-Marked-Points-October-5-2026/Tame-Hecke-Eigensheaves-with-Several-Marked-Points.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 014) | **Formally verified:** No (unformalized)

**33. [Frobenius Structures on Tame Hecke Eigensheaves](https://github.com/openai/math/blob/main/preprints/Frobenius-Structures-on-Tame-Hecke-Eigensheaves-October-5-2026/tame-hecke-frobenius.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 014) | **Formally verified:** No (unformalized)

**34. [Equidistribution of Prime-Degree Torus Packets with Arbitrary Local Type](https://github.com/openai/math/blob/main/preprints/Equidistribution-of-Prime-Degree-Torus-Packets-with-Arbitrary-Local-Type-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 015) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/015.md`](https://github.com/openai/math/blob/main/lean/docs/015.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**35. [Equidistribution of primitive quartic torus packets for arbitrary orders](https://github.com/openai/math/blob/main/preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/quartic-torus-packets.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 015) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 015 have [`lean/docs/015.md`](https://github.com/openai/math/blob/main/lean/docs/015.md))

**36. [Equidistribution of Primitive Sextic Torus Packets](https://github.com/openai/math/blob/main/preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/primitive-sextic-torus-packets.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 015) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 015 have [`lean/docs/015.md`](https://github.com/openai/math/blob/main/lean/docs/015.md))

**37. [The abelian Zilber–Pink conjecture](https://github.com/openai/math/blob/main/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 016) | **Formally verified:** No (unformalized)

**38. [The E×CM component of Zilber–Pink for curves in A2](https://github.com/openai/math/blob/main/preprints/The-E-times-CM-Component-of-Zilber-Pink-for-Curves-in-A2-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 016) | **Formally verified:** No (unformalized)

**39. [Quaternionic division points on curves in the Siegel threefold](https://github.com/openai/math/blob/main/preprints/Quaternionic-Division-Points-on-Curves-in-the-Siegel-Threefold-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 016) | **Formally verified:** No (unformalized)

**40. [Elliptic squares and Zilber–Pink for curves in A2](https://github.com/openai/math/blob/main/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 016) | **Formally verified:** No (unformalized)

**41. [The irrationality exponent of pi is 2](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 017) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/017.md`](https://github.com/openai/math/blob/main/lean/docs/017.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**42. [The Margulis–Platonov conjecture over global function fields](https://github.com/openai/math/blob/main/preprints/The-Margulis-Platonov-conjecture-over-global-function-fields-October-5-2026/margulis-platonov-global-function-fields.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 018) | **Formally verified:** No (unformalized)

**43. [The Margulis–Platonov conjecture over number fields](https://github.com/openai/math/blob/main/preprints/The-Margulis-Platonov-conjecture-over-number-fields-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Number theory (Family 018) | **Formally verified:** No (unformalized)

**44. [Étale covers with a prescribed exterior sheet](https://github.com/openai/math/blob/main/preprints/Etale-covers-with-a-prescribed-exterior-sheet-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 019) | **Formally verified:** No (unformalized)

**45. [The p-adic section conjecture](https://github.com/openai/math/blob/main/preprints/The-p-adic-section-conjecture-October-6-2026/main.pdf)**
- **Date:** October 6, 2026 | **Field:** Number theory (Family 019) | **Formally verified:** No (unformalized)

**46. [Squarefree values of quartics and power-free values of polynomials](https://github.com/openai/math/blob/main/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)**
- **Date:** September 24, 2026 | **Field:** Number theory (Family 020) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/020.md`](https://github.com/openai/math/blob/main/lean/docs/020.md), 1 Comparator link(s); review `unchecked`)

**47. [A quadratic bound for Jacobsthal's function](https://github.com/openai/math/blob/main/preprints/A-quadratic-bound-for-Jacobsthals-function-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Number theory (Family 021) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/021.md`](https://github.com/openai/math/blob/main/lean/docs/021.md), 2 Comparator link(s); review `unchecked`)

**48. [The Weak Inhomogeneous Duffin–Schaeffer Conjecture](https://github.com/openai/math/blob/main/preprints/The-weak-inhomogeneous-Duffin-Schaeffer-conjecture-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Number theory (Family 022) | **Formally verified:** No (unformalized)

**49. [An unconditional first moment for cubic Gauss sums](https://github.com/openai/math/blob/main/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Number theory (Family 023) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/023.md`](https://github.com/openai/math/blob/main/lean/docs/023.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**50. [An asymptotic formula for the number of totients](https://github.com/openai/math/blob/main/preprints/An-asymptotic-formula-for-the-number-of-totients-September-25-2026/An-asymptotic-formula-for-the-number-of-totients-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Number theory (Family 024) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/024.md`](https://github.com/openai/math/blob/main/lean/docs/024.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**51. [Short Egyptian fractions](https://github.com/openai/math/blob/main/preprints/Short-Egyptian-fractions-September-25-2026/Short-Egyptian-fractions-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Number theory (Family 025) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/025.md`](https://github.com/openai/math/blob/main/lean/docs/025.md), 2 Comparator link(s); review `unchecked`)

**52. [Positive lower density of large prime gaps](https://github.com/openai/math/blob/main/preprints/Positive-lower-density-of-large-prime-gaps-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Number theory (Family 026) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/026.md`](https://github.com/openai/math/blob/main/lean/docs/026.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**53. [Integral points on character varieties of curves](https://github.com/openai/math/blob/main/preprints/Integral-points-on-character-varieties-of-curves-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Number theory (Family 027) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/027.md`](https://github.com/openai/math/blob/main/lean/docs/027.md), 1 Comparator link(s); review `unchecked`)

**54. [Bounded-Step Walks on Gaussian Primes](https://github.com/openai/math/blob/main/preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Number theory (Family 028) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/028.md`](https://github.com/openai/math/blob/main/lean/docs/028.md), 1 Comparator link(s); review `unchecked`)

**55. [Primitive roots for every admissible integer base](https://github.com/openai/math/blob/main/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/primitive-roots-all-integer-bases.pdf)**
- **Date:** October 4, 2026 | **Field:** Number theory (Family 029) | **Formally verified:** No (unformalized)

**56. [Simultaneous primitive roots: a conditional lower bound for prime bases](https://github.com/openai/math/blob/main/preprints/Simultaneous-primitive-roots-a-conditional-lower-bound-for-prime-bases-October-4-2026/simultaneous-primitive-roots-conditional-lower-bound-prime-bases.pdf)**
- **Date:** October 4, 2026 | **Field:** Number theory (Family 029) | **Formally verified:** No (unformalized)

**57. [Modularity of elliptic curves over imaginary quadratic fields](https://github.com/openai/math/blob/main/preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/paper.pdf)**
- **Date:** October 4, 2026 | **Field:** Number theory (Family 030) | **Formally verified:** No (unformalized)

**58. [Open Homomorphisms of Global Solvably Closed Galois Groups](https://github.com/openai/math/blob/main/preprints/Open-Homomorphisms-of-Global-Solvably-Closed-Galois-Groups-October-5-2026/open-homomorphisms-solvably-closed-galois-groups.pdf)**
- **Date:** October 5, 2026 | **Field:** Number theory (Family 031) | **Formally verified:** No (unformalized)

**59. [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 382) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/382.md`](https://github.com/openai/math/blob/main/lean/docs/382.md), 24 Comparator link(s); review `unchecked`)

**60. [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 382) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/382.md`](https://github.com/openai/math/blob/main/lean/docs/382.md), 24 Comparator link(s); review `unchecked`)

**61. [Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 382) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/382.md`](https://github.com/openai/math/blob/main/lean/docs/382.md), 24 Comparator link(s); review `unchecked`)

**62. [Schanuel’s conjecture](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 382) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/382.md`](https://github.com/openai/math/blob/main/lean/docs/382.md), 24 Comparator link(s); review `unchecked`)

**63. [The Mumford–Tate conjecture for abelian varieties](https://github.com/openai/math/blob/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 382) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/382.md`](https://github.com/openai/math/blob/main/lean/docs/382.md), 24 Comparator link(s); review `unchecked`)

**64. [Algebraic independence of odd zeta values](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 382) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/382.md`](https://github.com/openai/math/blob/main/lean/docs/382.md), 24 Comparator link(s); review `unchecked`)

**65. [The conjectures of Leopoldt and Gross–Kuz’min](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 382) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/382.md`](https://github.com/openai/math/blob/main/lean/docs/382.md), 24 Comparator link(s); review `unchecked`)

**66. [The p-adic Schanuel conjecture](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 382) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/382.md`](https://github.com/openai/math/blob/main/lean/docs/382.md), 24 Comparator link(s); review `unchecked`)

**67. [The abc conjecture](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 383) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/383.md`](https://github.com/openai/math/blob/main/lean/docs/383.md), 14 Comparator link(s); review `unchecked`)

**68. [Vojta’s conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 383) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/383.md`](https://github.com/openai/math/blob/main/lean/docs/383.md), 14 Comparator link(s); review `unchecked`)

**69. [Effective Zilber–Pink for mixed Shimura varieties](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 383) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/383.md`](https://github.com/openai/math/blob/main/lean/docs/383.md), 14 Comparator link(s); review `unchecked`)

**70. [The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf)**
- **Date:** December 11, 2026 | **Field:** Number theory (Family 384) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/384.md`](https://github.com/openai/math/blob/main/lean/docs/384.md), 5 Comparator link(s); review `unchecked`)

**71. [Beal’s conjecture and primes of order three](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf)**
- **Date:** December 14, 2026 | **Field:** Number theory (Family 385) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/385.md`](https://github.com/openai/math/blob/main/lean/docs/385.md), 2 Comparator link(s); review `unchecked`)

**72. [The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions](https://github.com/openai/math/blob/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf)**
- **Date:** December 14, 2026 | **Field:** Number theory (Family 385) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/385.md`](https://github.com/openai/math/blob/main/lean/docs/385.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**73. [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf)**
- **Date:** December 14, 2026 | **Field:** Number theory (Family 385) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/385.md`](https://github.com/openai/math/blob/main/lean/docs/385.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**74. [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf)**
- **Date:** December 14, 2026 | **Field:** Number theory (Family 385) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/385.md`](https://github.com/openai/math/blob/main/lean/docs/385.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

### Algebraic and complex geometry (36 families, 86 manuscripts)

**75. [The rational Hodge conjecture for CM abelian varieties](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Algebraic and complex geometry (Family 032) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/032.md`](https://github.com/openai/math/blob/main/lean/docs/032.md), 1 Comparator link(s); review `unchecked`)

**76. [Algebraic Kuga–Satake correspondences and Hodge conjectures on a K3 quadratic locus](https://github.com/openai/math/blob/main/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026/paper.pdf)**
- **Date:** September 30, 2026 | **Field:** Algebraic and complex geometry (Family 032) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 032 have [`lean/docs/032.md`](https://github.com/openai/math/blob/main/lean/docs/032.md))

**77. [Weil classes and Hodge classes on abelian powers](https://github.com/openai/math/blob/main/preprints/Weil-classes-and-Hodge-classes-on-abelian-powers-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Algebraic and complex geometry (Family 032) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 032 have [`lean/docs/032.md`](https://github.com/openai/math/blob/main/lean/docs/032.md))

**78. [Abelian covers, Gale correspondences, and the Hodge conjecture for powers](https://github.com/openai/math/blob/main/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Algebraic and complex geometry (Family 032) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 032 have [`lean/docs/032.md`](https://github.com/openai/math/blob/main/lean/docs/032.md))

**79. [A Conditional Reduction for Algebraic Kuga–Satake Correspondences](https://github.com/openai/math/blob/main/preprints/A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026/paper.pdf)**
- **Date:** September 10, 2026 | **Field:** Algebraic and complex geometry (Family 032) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 032 have [`lean/docs/032.md`](https://github.com/openai/math/blob/main/lean/docs/032.md))

**80. [Orbifold and logarithmic Iitaka subadditivity](https://github.com/openai/math/blob/main/preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 033) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 033 have [`lean/docs/033.md`](https://github.com/openai/math/blob/main/lean/docs/033.md))

**81. [Logarithmic Kodaira dimension and whole-fiber variation](https://github.com/openai/math/blob/main/preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 033) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 033 have [`lean/docs/033.md`](https://github.com/openai/math/blob/main/lean/docs/033.md))

**82. [The reverse logarithmic Kodaira inequality and additivity](https://github.com/openai/math/blob/main/preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 033) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/033.md`](https://github.com/openai/math/blob/main/lean/docs/033.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**83. [Projective Hodge lines and ordinary Iitaka subadditivity](https://github.com/openai/math/blob/main/preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Algebraic and complex geometry (Family 033) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 033 have [`lean/docs/033.md`](https://github.com/openai/math/blob/main/lean/docs/033.md))

**84. [B-semiampleness for compact log-smooth Kähler fibrations](https://github.com/openai/math/blob/main/preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/paper.pdf)**
- **Date:** September 10, 2026 | **Field:** Algebraic and complex geometry (Family 033) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 033 have [`lean/docs/033.md`](https://github.com/openai/math/blob/main/lean/docs/033.md))

**85. [Log abundance for compact Kähler spaces under logarithmic Iitaka subadditivity](https://github.com/openai/math/blob/main/preprints/Log-abundance-for-compact-Kahler-spaces-under-logarithmic-Iitaka-subadditivity-October-6-2026/main.pdf)**
- **Date:** October 6, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**86. [Uniform indices for semi-log-canonical log Calabi–Yau pairs](https://github.com/openai/math/blob/main/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/uniform-slc-index.pdf)**
- **Date:** October 5, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**87. [Conditional good minimal models for compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Conditional-good-minimal-models-for-compact-Kahler-fourfolds-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**88. [Log abundance in characteristic zero](https://github.com/openai/math/blob/main/preprints/Log-abundance-in-characteristic-zero-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**89. [Minimal metrics and interior injectivity for nef adjoints](https://github.com/openai/math/blob/main/preprints/Minimal-metrics-and-interior-injectivity-for-nef-adjoints-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**90. [Fourfold nonvanishing by minimal metrics and moving jets](https://github.com/openai/math/blob/main/preprints/Fourfold-nonvanishing-by-minimal-metrics-and-moving-jets-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**91. [Lifting sections from the reduced support of an adjoint](https://github.com/openai/math/blob/main/preprints/Lifting-sections-from-the-reduced-support-of-an-adjoint-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**92. [Schnell fiber spaces and good canonical models](https://github.com/openai/math/blob/main/preprints/Schnell-fiber-spaces-and-good-canonical-models-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**93. [Uniform log Iitaka fibrations and bounded moduli denominators](https://github.com/openai/math/blob/main/preprints/Uniform-log-Iitaka-fibrations-and-bounded-moduli-denominators-October-4-2026/uniform-log-iitaka.pdf)**
- **Date:** October 4, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**94. [Uniform Pluricanonical Iitaka Fibrations](https://github.com/openai/math/blob/main/preprints/Uniform-Pluricanonical-Iitaka-Fibrations-October-3-2026/paper.pdf)**
- **Date:** October 3, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**95. [Relative denominators and effective systems for log Calabi-Yau fibrations](https://github.com/openai/math/blob/main/preprints/Relative-denominators-and-effective-systems-for-log-Calabi-Yau-fibrations-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**96. [Arithmetic Stein-degree bounds for log Calabi–Yau pairs](https://github.com/openai/math/blob/main/preprints/Arithmetic-Stein-degree-bounds-for-log-Calabi-Yau-pairs-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**97. [Uniform effective log Iitaka fibrations for fourfolds](https://github.com/openai/math/blob/main/preprints/Uniform-effective-log-Iitaka-fibrations-for-fourfolds-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**98. [Abundance after nonvanishing for compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Abundance-after-nonvanishing-for-compact-Kahler-fourfolds-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Algebraic and complex geometry (Family 034) | **Formally verified:** No (unformalized)

**99. [Log abundance in numerical dimension one for threefolds in positive characteristic](https://github.com/openai/math/blob/main/preprints/Log-abundance-in-numerical-dimension-one-for-threefolds-in-positive-characteristic-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Algebraic and complex geometry (Family 035) | **Formally verified:** No (unformalized)

**100. [Abundance in numerical dimension one for terminal threefolds in positive characteristic](https://github.com/openai/math/blob/main/preprints/Abundance-in-numerical-dimension-one-for-terminal-threefolds-in-positive-characteristic-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 035) | **Formally verified:** No (unformalized)

**101. [Numerical semiampleness of nef adjoint classes on compact Kähler manifolds](https://github.com/openai/math/blob/main/preprints/Numerical-semiampleness-of-nef-adjoint-classes-on-compact-Kahler-manifolds-October-6-2026/numerical-generalized-abundance.pdf)**
- **Date:** October 6, 2026 | **Field:** Algebraic and complex geometry (Family 036) | **Formally verified:** No (unformalized)

**102. [Numerical Semiampleness of Nef Adjoint Divisors](https://github.com/openai/math/blob/main/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/paper.pdf)**
- **Date:** October 3, 2026 | **Field:** Algebraic and complex geometry (Family 036) | **Formally verified:** No (unformalized)

**103. [Minimal models and Mori fibre spaces for generalized log canonical Q-pairs](https://github.com/openai/math/blob/main/preprints/Minimal-models-and-Mori-fibre-spaces-for-generalized-log-canonical-Q-pairs-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 036) | **Formally verified:** No (unformalized)

**104. [Minimal models in numerical dimension one](https://github.com/openai/math/blob/main/preprints/Minimal-models-in-numerical-dimension-one-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 036) | **Formally verified:** No (unformalized)

**105. [The ordinary-double-point gap in every dimension](https://github.com/openai/math/blob/main/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 037) | **Formally verified:** No (unformalized)

**106. [The normalized-volume gap in dimension four](https://github.com/openai/math/blob/main/preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 037) | **Formally verified:** No (unformalized)

**107. [Fujita's freeness conjecture](https://github.com/openai/math/blob/main/preprints/Fujitas-freeness-conjecture-September-23-2026/Fujitas-freeness-conjecture-September-23-2026.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 038) | **Formally verified:** No (unformalized)

**108. [Nagata's conjecture for plane curves](https://github.com/openai/math/blob/main/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/main.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 039) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/039.md`](https://github.com/openai/math/blob/main/lean/docs/039.md), 2 Comparator link(s); review `unchecked`)

**109. [Maximal Seshadri constants on arbitrary polarized surfaces](https://github.com/openai/math/blob/main/preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/main.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 039) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/039.md`](https://github.com/openai/math/blob/main/lean/docs/039.md), 2 Comparator link(s); review `unchecked`)

**110. [Maximal Multipoint Seshadri Constants in Higher Dimensions](https://github.com/openai/math/blob/main/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/main.pdf)**
- **Date:** October 5, 2026 | **Field:** Algebraic and complex geometry (Family 039) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 039 have [`lean/docs/039.md`](https://github.com/openai/math/blob/main/lean/docs/039.md))

**111. [Maximal multipoint Seshadri constants in positive characteristic](https://github.com/openai/math/blob/main/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/seshadri-positive-characteristic.pdf)**
- **Date:** October 5, 2026 | **Field:** Algebraic and complex geometry (Family 039) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 039 have [`lean/docs/039.md`](https://github.com/openai/math/blob/main/lean/docs/039.md))

**112. [Bloch’s conjecture for surfaces with p_g=0](https://github.com/openai/math/blob/main/preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 040) | **Formally verified:** No (unformalized)

**113. [Projective-space bases of Lagrangian fibrations](https://github.com/openai/math/blob/main/preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/main.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 041) | **Formally verified:** No (unformalized)

**114. [The strong hyperkähler SYZ conjecture](https://github.com/openai/math/blob/main/preprints/The-Strong-Hyperkahler-SYZ-Conjecture-September-23-2026/main.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 041) | **Formally verified:** No (unformalized)

**115. [Every complex K3 surface is Oka](https://github.com/openai/math/blob/main/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 042) | **Formally verified:** No (unformalized)

**116. [P=W in composite rank for fixed determinant](https://github.com/openai/math/blob/main/preprints/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 043) | **Formally verified:** No (unformalized)

**117. [The equivariant cohomological Hikita conjecture for arbitrary quivers](https://github.com/openai/math/blob/main/preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 044) | **Formally verified:** No (unformalized)

**118. [A projective fourfold with large fundamental group and non-Stein universal cover](https://github.com/openai/math/blob/main/preprints/A-projective-fourfold-with-large-fundamental-group-and-non-Stein-universal-cover-October-5-2026/large-fundamental-group-non-stein.pdf)**
- **Date:** October 5, 2026 | **Field:** Algebraic and complex geometry (Family 046) | **Formally verified:** No (unformalized)

**119. [A surface counterexample to Shafarevich holomorphic convexity](https://github.com/openai/math/blob/main/preprints/A-surface-counterexample-to-Shafarevich-holomorphic-convexity-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 046) | **Formally verified:** No (unformalized)

**120. [An explicit failure of complex affine-space cancellation](https://github.com/openai/math/blob/main/preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 047) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/047.md`](https://github.com/openai/math/blob/main/lean/docs/047.md), 1 Comparator link(s); review `unchecked`)

**121. [A singular normal affine surface with free tangent sheaf](https://github.com/openai/math/blob/main/preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 048) | **Formally verified:** No (unformalized)

**122. [A stable coordinate that is not a coordinate in four variables](https://github.com/openai/math/blob/main/preprints/A-stable-coordinate-that-is-not-a-coordinate-in-four-variables-October-5-2026/stable-coordinate-four-variables.pdf)**
- **Date:** October 5, 2026 | **Field:** Algebraic and complex geometry (Family 049) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/049.md`](https://github.com/openai/math/blob/main/lean/docs/049.md), 3 Comparator link(s); review `unchecked`)

**123. [An explicit noncoordinate polynomial with affine three-space zero fibre](https://github.com/openai/math/blob/main/preprints/An-explicit-noncoordinate-polynomial-with-affine-three-space-zero-fibre-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 049) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/049.md`](https://github.com/openai/math/blob/main/lean/docs/049.md), 3 Comparator link(s); review `unchecked`)

**124. [Ample rank-two bundles on the quadric surface without Griffiths-positive metrics](https://github.com/openai/math/blob/main/preprints/ample-rank-two-bundles-on-the-quadric-surface-without-griffiths-positive-metrics-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 050) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/050.md`](https://github.com/openai/math/blob/main/lean/docs/050.md), 1 Comparator link(s); review `unchecked`)

**125. [Canonical ampleness of compact hyperbolic Kähler manifolds](https://github.com/openai/math/blob/main/preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/canonical-ampleness.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 051) | **Formally verified:** No (unformalized)

**126. [Universal-cover splitting for compact Kähler manifolds](https://github.com/openai/math/blob/main/preprints/Universal-cover-splitting-for-compact-Kahler-manifolds-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 052) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/052.md`](https://github.com/openai/math/blob/main/lean/docs/052.md), 2 Comparator link(s); review `unchecked`)

**127. [Integrability of split tangent bundles on rationally connected manifolds](https://github.com/openai/math/blob/main/preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/main.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 052) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/052.md`](https://github.com/openai/math/blob/main/lean/docs/052.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**128. [A high-arity counterexample to Pixton completeness in Chow](https://github.com/openai/math/blob/main/preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 053) | **Formally verified:** No (unformalized)

**129. [Irrational cubic fourfolds with geometric K3 categories](https://github.com/openai/math/blob/main/preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 054) | **Formally verified:** No (unformalized)

**130. [A Gepner stability condition on every smooth quintic threefold](https://github.com/openai/math/blob/main/preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 055) | **Formally verified:** No (unformalized)

**131. [Prescribed large-volume charges on threefolds with trivial canonical bundle](https://github.com/openai/math/blob/main/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 055) | **Formally verified:** No (unformalized)

**132. [Termination of generalized log canonical flips on compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Termination-of-generalized-log-canonical-flips-on-compact-Kahler-fourfolds-October-7-2026/termination-generalized-lc-kahler-fourfolds.pdf)**
- **Date:** October 7, 2026 | **Field:** Algebraic and complex geometry (Family 056) | **Formally verified:** No (unformalized)

**133. [Termination of generalized-canonical flips on compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Termination-of-generalized-canonical-flips-on-compact-Kahler-fourfolds-October-6-2026/termination-generalized-terminal-flips-compact-kahler-fourfolds.pdf)**
- **Date:** October 6, 2026 | **Field:** Algebraic and complex geometry (Family 056) | **Formally verified:** No (unformalized)

**134. [Termination for projective log canonical fourfolds with rational boundary](https://github.com/openai/math/blob/main/preprints/Termination-for-projective-log-canonical-fourfolds-with-rational-boundary-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 056) | **Formally verified:** No (unformalized)

**135. [Finite ordinary minimal model programs on compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Finite-ordinary-minimal-model-programs-on-compact-Kahler-fourfolds-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Algebraic and complex geometry (Family 056) | **Formally verified:** No (unformalized)

**136. [Finite ordinary minimal model programs on compact Kähler fourfolds](https://github.com/openai/math/blob/main/preprints/Finite-ordinary-minimal-model-programs-on-compact-Kahler-fourfolds-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 056) | **Formally verified:** No (unformalized)

**137. [The abelianity conjecture for special compact Kähler manifolds](https://github.com/openai/math/blob/main/preprints/The-abelianity-conjecture-for-special-compact-Kahler-manifolds-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 057) | **Formally verified:** No (unformalized)

**138. [Two-step monodromy of special quasi-projective varieties](https://github.com/openai/math/blob/main/preprints/Two-step-monodromy-of-special-quasi-projective-varieties-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 057) | **Formally verified:** No (unformalized)

**139. [A conditional abelianity theorem for special fourfold pairs with a half-weight divisor](https://github.com/openai/math/blob/main/preprints/A-conditional-abelianity-theorem-for-special-fourfold-pairs-with-a-half-weight-divisor-October-5-2026/main.pdf)**
- **Date:** October 5, 2026 | **Field:** Algebraic and complex geometry (Family 057) | **Formally verified:** No (unformalized)

**140. [Semialgebraic universal covers of normal projective varieties](https://github.com/openai/math/blob/main/preprints/Semialgebraic-universal-covers-of-normal-projective-varieties-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 058) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 058 have [`lean/docs/058.md`](https://github.com/openai/math/blob/main/lean/docs/058.md))

**141. [Symmetry of semialgebraic bounded domains with compact quotient](https://github.com/openai/math/blob/main/preprints/Symmetry-of-semialgebraic-bounded-domains-with-compact-quotient-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 058) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/058.md`](https://github.com/openai/math/blob/main/lean/docs/058.md), 1 Comparator link(s); review `unchecked`)

**142. [Ambiently homeomorphic isolated hypersurfaces of multiplicities two and three](https://github.com/openai/math/blob/main/preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 059) | **Formally verified:** No (unformalized)

**143. [Ambiently homeomorphic isolated hypersurface germs in ℂ⁴ with multiplicities four and five](https://github.com/openai/math/blob/main/preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Algebraic and complex geometry (Family 059) | **Formally verified:** No (unformalized)

**144. [Global Spherical Shells on Minimal Surfaces of Class VII](https://github.com/openai/math/blob/main/preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 060) | **Formally verified:** No (unformalized)

**145. [Contact Fano manifolds and the LeBrun–Salamon conjecture](https://github.com/openai/math/blob/main/preprints/Contact-Fano-manifolds-and-the-LeBrun-Salamon-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebraic and complex geometry (Family 062) | **Formally verified:** No (unformalized)

**146. [The generalized Mukai conjecture](https://github.com/openai/math/blob/main/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/article.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 063) | **Formally verified:** No (unformalized)

**147. [Topological triviality of mu-constant families of surface singularities](https://github.com/openai/math/blob/main/preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 064) | **Formally verified:** No (unformalized)

**148. [Virasoro Constraints under Projectivization](https://github.com/openai/math/blob/main/preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/virasoro-constraints-under-projectivization.pdf)**
- **Date:** October 5, 2026 | **Field:** Algebraic and complex geometry (Family 065) | **Formally verified:** No (unformalized)

**149. [Virasoro Constraints for Projective Complete Intersections](https://github.com/openai/math/blob/main/preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/article.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebraic and complex geometry (Family 065) | **Formally verified:** No (unformalized)

**150. [Bounded klt complements for Fano contractions](https://github.com/openai/math/blob/main/preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/Bounded-klt-complements-for-Fano-contractions-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Algebraic and complex geometry (Family 066) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 066 have [`lean/docs/066.md`](https://github.com/openai/math/blob/main/lean/docs/066.md))

**151. [Uniform Cartier sections for Fano type contractions](https://github.com/openai/math/blob/main/preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Algebraic and complex geometry (Family 066) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/066.md`](https://github.com/openai/math/blob/main/lean/docs/066.md), 1 Comparator link(s); review `unchecked`)

**152. [The Campana–Peternell conjecture in dimension six](https://github.com/openai/math/blob/main/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Algebraic and complex geometry (Family 067) | **Formally verified:** No (unformalized)

**153. [Anticanonical nonvanishing from smooth semipositivity](https://github.com/openai/math/blob/main/preprints/Anticanonical-nonvanishing-from-smooth-semipositivity-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 068) | **Formally verified:** No (unformalized)

**154. [Invariant anticanonical indices and conversion of twisted differentials](https://github.com/openai/math/blob/main/preprints/Invariant-anticanonical-indices-and-conversion-of-twisted-differentials-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 068) | **Formally verified:** No (unformalized)

**155. [Bounded anticanonical metrics on klt pairs and torus quotients](https://github.com/openai/math/blob/main/preprints/Bounded-anticanonical-metrics-on-klt-pairs-and-torus-quotients-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 068) | **Formally verified:** No (unformalized)

**156. [Cohomological transfer and equivariant anticanonical sections](https://github.com/openai/math/blob/main/preprints/Cohomological-transfer-and-equivariant-anticanonical-sections-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 068) | **Formally verified:** No (unformalized)

**157. [Metric descent and rank-preserving contractions](https://github.com/openai/math/blob/main/preprints/Metric-descent-and-rank-preserving-contractions-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 068) | **Formally verified:** No (unformalized)

**158. [Integrable metrics and effectivity with controlled boundary](https://github.com/openai/math/blob/main/preprints/Integrable-metrics-and-effectivity-with-controlled-boundary-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 068) | **Formally verified:** No (unformalized)

**159. [Exact orders and invariant anticanonical linear systems](https://github.com/openai/math/blob/main/preprints/Exact-orders-and-invariant-anticanonical-linear-systems-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebraic and complex geometry (Family 068) | **Formally verified:** No (unformalized)

**160. [Global quantum geometric Langlands at irrational level](https://github.com/openai/math/blob/main/preprints/Global-quantum-geometric-Langlands-at-irrational-level-October-4-2026/quantum-langlands.pdf)**
- **Date:** October 4, 2026 | **Field:** Algebraic and complex geometry (Family 069) | **Formally verified:** No (unformalized)

### Real and complex analysis (16 families, 27 manuscripts)

**161. [Removable Boundaries and Rigidity of Circle Domains](https://github.com/openai/math/blob/main/preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Real and complex analysis (Family 071) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/071.md`](https://github.com/openai/math/blob/main/lean/docs/071.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**162. [Koebe's Circle-Domain Conjecture](https://github.com/openai/math/blob/main/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Real and complex analysis (Family 071) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/071.md`](https://github.com/openai/math/blob/main/lean/docs/071.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**163. [Brennan's conjecture and sharp inverse-square integral means](https://github.com/openai/math/blob/main/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 072) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/072.md`](https://github.com/openai/math/blob/main/lean/docs/072.md), 3 Comparator link(s); review `unchecked`)

**164. [A strict inverse-first-power bound for univalent functions](https://github.com/openai/math/blob/main/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 072) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/072.md`](https://github.com/openai/math/blob/main/lean/docs/072.md), 3 Comparator link(s); review `unchecked`)

**165. [The Falconer distance conjecture in all dimensions](https://github.com/openai/math/blob/main/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Real and complex analysis (Family 073) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/073.md`](https://github.com/openai/math/blob/main/lean/docs/073.md), 2 Comparator link(s); review `unchecked`)

**166. [The Kakeya maximal conjecture in three dimensions](https://github.com/openai/math/blob/main/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Real and complex analysis (Family 074) | **Formally verified:** No (unformalized)

**167. [Every four-dimensional Kakeya set has full Hausdorff dimension](https://github.com/openai/math/blob/main/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 074) | **Formally verified:** No (unformalized)

**168. [Almost-everywhere Fourier convergence in L log L](https://github.com/openai/math/blob/main/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Real and complex analysis (Family 075) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/075.md`](https://github.com/openai/math/blob/main/lean/docs/075.md), 1 Comparator link(s); review `unchecked`)

**169. [Ultraflat real Littlewood polynomials](https://github.com/openai/math/blob/main/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/ultraflat-real-littlewood-polynomials.pdf)**
- **Date:** October 5, 2026 | **Field:** Real and complex analysis (Family 076) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 076 have [`lean/docs/076.md`](https://github.com/openai/math/blob/main/lean/docs/076.md))

**170. [Nearly minimal maxima and positive minima of Littlewood polynomials](https://github.com/openai/math/blob/main/preprints/Nearly-minimal-maxima-and-positive-minima-of-Littlewood-polynomials-October-5-2026/littlewood-lower-envelope.pdf)**
- **Date:** October 5, 2026 | **Field:** Real and complex analysis (Family 076) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 076 have [`lean/docs/076.md`](https://github.com/openai/math/blob/main/lean/docs/076.md))

**171. [Asymptotically minimal maxima of real Littlewood polynomials](https://github.com/openai/math/blob/main/preprints/Asymptotically-minimal-maxima-of-real-Littlewood-polynomials-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Real and complex analysis (Family 076) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/076.md`](https://github.com/openai/math/blob/main/lean/docs/076.md), 2 Comparator link(s); review `unchecked`)

**172. [Elliptic capacity propagation and Fourier restriction to the sphere](https://github.com/openai/math/blob/main/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 077) | **Formally verified:** No (unformalized)

**173. [Diagonal Fourier extension for positively curved surfaces in three dimensions](https://github.com/openai/math/blob/main/preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 077) | **Formally verified:** No (unformalized)

**174. [Bochner–Riesz multipliers in three dimensions](https://github.com/openai/math/blob/main/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 078) | **Formally verified:** No (unformalized)

**175. [Local smoothing for the Euclidean wave equation](https://github.com/openai/math/blob/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf)**
- **Date:** October 25, 2026 | **Field:** Real and complex analysis (Family 079) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/079.md`](https://github.com/openai/math/blob/main/lean/docs/079.md), 6 Comparator link(s); review `unchecked`)

**176. [Critical local smoothing for the three-dimensional wave equation](https://github.com/openai/math/blob/main/preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 079) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/079.md`](https://github.com/openai/math/blob/main/lean/docs/079.md), 6 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**177. [Endpoint convergence for the planar Schrodinger equation](https://github.com/openai/math/blob/main/preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 080) | **Formally verified:** No (unformalized)

**178. [Endpoint pointwise convergence for the Schrodinger equation in higher dimensions](https://github.com/openai/math/blob/main/preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 080) | **Formally verified:** No (unformalized)

**179. [Riesz transforms and uniform rectifiability in higher codimension](https://github.com/openai/math/blob/main/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 081) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/081.md`](https://github.com/openai/math/blob/main/lean/docs/081.md), 1 Comparator link(s); review `unchecked`)

**180. [Annular variation of the triangular Hilbert transform at the symmetric point](https://github.com/openai/math/blob/main/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf)**
- **Date:** October 5, 2026 | **Field:** Real and complex analysis (Family 082) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 082 have [`lean/docs/082.md`](https://github.com/openai/math/blob/main/lean/docs/082.md))

**181. [An L³ bound for the dyadic triangular Hilbert form](https://github.com/openai/math/blob/main/preprints/An-L3-bound-for-the-dyadic-triangular-Hilbert-form-October-5-2026/dyadic-triangular-hilbert.pdf)**
- **Date:** October 5, 2026 | **Field:** Real and complex analysis (Family 082) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 082 have [`lean/docs/082.md`](https://github.com/openai/math/blob/main/lean/docs/082.md))

**182. [The maximal triangular Hilbert transform at the symmetric point](https://github.com/openai/math/blob/main/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Real and complex analysis (Family 082) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/082.md`](https://github.com/openai/math/blob/main/lean/docs/082.md), 1 Comparator link(s); review `unchecked`)

**183. [A uniform Hilbert transform estimate for Lipschitz directions](https://github.com/openai/math/blob/main/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Real and complex analysis (Family 083) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/083.md`](https://github.com/openai/math/blob/main/lean/docs/083.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**184. [The geometric case of the Erdős similarity conjecture](https://github.com/openai/math/blob/main/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf)**
- **Date:** October 5, 2026 | **Field:** Real and complex analysis (Family 084) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 084 have [`lean/docs/084.md`](https://github.com/openai/math/blob/main/lean/docs/084.md))

**185. [The dyadic case of the Erdős similarity conjecture](https://github.com/openai/math/blob/main/preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Real and complex analysis (Family 084) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/084.md`](https://github.com/openai/math/blob/main/lean/docs/084.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**186. [An Endpoint Gradient Bound for the Centered Disk Maximal Operator](https://github.com/openai/math/blob/main/preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/article.pdf)**
- **Date:** September 26, 2026 | **Field:** Real and complex analysis (Family 085) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/085.md`](https://github.com/openai/math/blob/main/lean/docs/085.md), 2 Comparator link(s); review `unchecked`)

**187. [An *L*^{3} bound for the trilinear Hilbert transform](https://github.com/openai/math/blob/main/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Real and complex analysis (Family 086) | **Formally verified:** No (unformalized)

### Convex and metric geometry (15 families, 30 manuscripts)

**188. [The symmetric Mahler conjecture and its equality cases](https://github.com/openai/math/blob/main/preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/paper.pdf)**
- **Date:** September 22, 2026 | **Field:** Convex and metric geometry (Family 087) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/087.md`](https://github.com/openai/math/blob/main/lean/docs/087.md), 4 Comparator link(s); review `unchecked`)

**189. [The Mahler Conjecture for General Convex Bodies](https://github.com/openai/math/blob/main/preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/paper.pdf)**
- **Date:** September 22, 2026 | **Field:** Convex and metric geometry (Family 087) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/087.md`](https://github.com/openai/math/blob/main/lean/docs/087.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**190. [Symplectic Balls in Symmetric Polar Products](https://github.com/openai/math/blob/main/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/paper.pdf)**
- **Date:** September 22, 2026 | **Field:** Convex and metric geometry (Family 087) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/087.md`](https://github.com/openai/math/blob/main/lean/docs/087.md), 4 Comparator link(s); review `unchecked`)

**191. [Petty’s projection-volume conjecture in dimensions at least four](https://github.com/openai/math/blob/main/preprints/Pettys-projection-volume-conjecture-in-dimensions-at-least-four-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Convex and metric geometry (Family 088) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/088.md`](https://github.com/openai/math/blob/main/lean/docs/088.md), 3 Comparator link(s); review `unchecked`)

**192. [A product counterexample to the simplex maximum for projection-body volume](https://github.com/openai/math/blob/main/preprints/A-product-counterexample-to-the-simplex-maximum-for-projection-body-volume-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Convex and metric geometry (Family 088) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/088.md`](https://github.com/openai/math/blob/main/lean/docs/088.md), 3 Comparator link(s); review `unchecked`)

**193. [Planar Graph Metrics Embed into L1 with Constant Distortion](https://github.com/openai/math/blob/main/preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 089) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/089.md`](https://github.com/openai/math/blob/main/lean/docs/089.md), 2 Comparator link(s); review `unchecked`)

**194. [L1 Embeddings of Graphs of Bounded Treewidth](https://github.com/openai/math/blob/main/preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 089) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/089.md`](https://github.com/openai/math/blob/main/lean/docs/089.md), 2 Comparator link(s); review `unchecked`)

**195. [An atomic certificate for triangular-lattice universal optimality](https://github.com/openai/math/blob/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Convex and metric geometry (Family 090) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/090.md`](https://github.com/openai/math/blob/main/lean/docs/090.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**196. [Universal optimality of the triangular lattice](https://github.com/openai/math/blob/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 090) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 090 have [`lean/docs/090.md`](https://github.com/openai/math/blob/main/lean/docs/090.md))

**197. [A sharp Fourier certificate for planar circle packing](https://github.com/openai/math/blob/main/preprints/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 090) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/090.md`](https://github.com/openai/math/blob/main/lean/docs/090.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**198. [Triangular minimality for planar Coulomb renormalized energy](https://github.com/openai/math/blob/main/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 090) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 090 have [`lean/docs/090.md`](https://github.com/openai/math/blob/main/lean/docs/090.md))

**199. [The logarithmic Brunn–Minkowski conjecture](https://github.com/openai/math/blob/main/preprints/The-logarithmic-Brunn-Minkowski-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 091) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/091.md`](https://github.com/openai/math/blob/main/lean/docs/091.md), 1 Comparator link(s); review `unchecked`)

**200. [A single-lattice covering bound of order n log n](https://github.com/openai/math/blob/main/preprints/A-single-lattice-covering-bound-of-order-n-log-n-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 092) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/092.md`](https://github.com/openai/math/blob/main/lean/docs/092.md), 2 Comparator link(s); review `unchecked`)

**201. [Translative covering densities of order n log n](https://github.com/openai/math/blob/main/preprints/Translative-covering-densities-of-order-n-log-n-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 092) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/092.md`](https://github.com/openai/math/blob/main/lean/docs/092.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**202. [A dimension-free logarithmic Sobolev inequality for subgaussian log-concave measures](https://github.com/openai/math/blob/main/preprints/A-dimension-free-logarithmic-Sobolev-inequality-for-subgaussian-log-concave-measures-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 093) | **Formally verified:** No (unformalized)

**203. [Subpolynomial dimension reduction in Lp](https://github.com/openai/math/blob/main/preprints/Subpolynomial-dimension-reduction-in-Lp-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Convex and metric geometry (Family 094) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/094.md`](https://github.com/openai/math/blob/main/lean/docs/094.md), 1 Comparator link(s); review `unchecked`)

**204. [Hyperbolicity Cones Without Semidefinite Lifts](https://github.com/openai/math/blob/main/preprints/Hyperbolicity-Cones-Without-Semidefinite-Lifts-October-5-2026/nonliftable-hyperbolicity.pdf)**
- **Date:** October 5, 2026 | **Field:** Convex and metric geometry (Family 095) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 095 have [`lean/docs/095.md`](https://github.com/openai/math/blob/main/lean/docs/095.md))

**205. [A nonspectrahedral hyperbolicity cone](https://github.com/openai/math/blob/main/preprints/A-Nonspectrahedral-Hyperbolicity-Cone-September-24-2026/nonspectrahedral-hyperbolicity-cone.pdf)**
- **Date:** September 24, 2026 | **Field:** Convex and metric geometry (Family 095) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/095.md`](https://github.com/openai/math/blob/main/lean/docs/095.md), 1 Comparator link(s); review `unchecked`)

**206. [An Exact Semidefinite Lift of a Nonspectrahedral Hyperbolicity Cone](https://github.com/openai/math/blob/main/preprints/An-Exact-Semidefinite-Lift-of-a-Nonspectrahedral-Hyperbolicity-Cone-October-5-2026/Exact-Semidefinite-Lift-of-a-Nonspectrahedral-Hyperbolicity-Cone.pdf)**
- **Date:** October 5, 2026 | **Field:** Convex and metric geometry (Family 095) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 095 have [`lean/docs/095.md`](https://github.com/openai/math/blob/main/lean/docs/095.md))

**207. [The Gaussian propeller bound in every dimension](https://github.com/openai/math/blob/main/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Convex and metric geometry (Family 096) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/096.md`](https://github.com/openai/math/blob/main/lean/docs/096.md), 1 Comparator link(s); review `unchecked`)

**208. [The Euclidean Steinitz–Bergström theorem](https://github.com/openai/math/blob/main/preprints/The-Euclidean-Steinitz-Bergstrom-theorem-September-24-2026/The-Euclidean-Steinitz-Bergstrom-theorem-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Convex and metric geometry (Family 097) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/097.md`](https://github.com/openai/math/blob/main/lean/docs/097.md), 1 Comparator link(s); review `unchecked`)

**209. [A doubling Hilbert subset with no finite-dimensional bi-Lipschitz embedding](https://github.com/openai/math/blob/main/preprints/A-doubling-Hilbert-subset-with-no-finite-dimensional-bi-Lipschitz-embedding-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Convex and metric geometry (Family 098) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/098.md`](https://github.com/openai/math/blob/main/lean/docs/098.md), 2 Comparator link(s); review `unchecked`)

**210. [Edit Distance in l1: Matching Bounds up to Constants in the Exponent](https://github.com/openai/math/blob/main/preprints/Edit-Distance-in-l1-Matching-Bounds-up-to-Constants-in-the-Exponent-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Convex and metric geometry (Family 099) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/099.md`](https://github.com/openai/math/blob/main/lean/docs/099.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**211. [Finite-Circle Obstructions, Binary Codes, and Histogram Embeddings for Edit Distance](https://github.com/openai/math/blob/main/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Convex and metric geometry (Family 099) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/099.md`](https://github.com/openai/math/blob/main/lean/docs/099.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**212. [Tree Constructions for the l1 Distortion of Binary Edit Distance](https://github.com/openai/math/blob/main/preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Convex and metric geometry (Family 099) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/099.md`](https://github.com/openai/math/blob/main/lean/docs/099.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**213. [Finite angular cylinder covers below the half-area bound](https://github.com/openai/math/blob/main/preprints/Finite-angular-cylinder-covers-below-the-half-area-bound-September-27-2026/main.pdf)**
- **Date:** September 27, 2026 | **Field:** Convex and metric geometry (Family 100) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/100.md`](https://github.com/openai/math/blob/main/lean/docs/100.md), 6 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**214. [Finite cylinder approximation of ruled sets](https://github.com/openai/math/blob/main/preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/main.pdf)**
- **Date:** September 27, 2026 | **Field:** Convex and metric geometry (Family 100) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/100.md`](https://github.com/openai/math/blob/main/lean/docs/100.md), 6 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**215. [Slope-field perturbations of the two-cylinder covering](https://github.com/openai/math/blob/main/preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/main.pdf)**
- **Date:** September 27, 2026 | **Field:** Convex and metric geometry (Family 100) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/100.md`](https://github.com/openai/math/blob/main/lean/docs/100.md), 6 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**216. [Finite triangular approximation of radial sweeps](https://github.com/openai/math/blob/main/preprints/Finite-triangular-approximation-of-radial-sweeps-September-27-2026/main.pdf)**
- **Date:** September 27, 2026 | **Field:** Convex and metric geometry (Family 100) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/100.md`](https://github.com/openai/math/blob/main/lean/docs/100.md), 6 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**217. [A sharp entropy bound and the simplex inequality for isotropic constants](https://github.com/openai/math/blob/main/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf)**
- **Date:** October 5, 2026 | **Field:** Convex and metric geometry (Family 101) | **Formally verified:** No (unformalized)

### Theoretical computer science (43 families, 83 manuscripts)

**218. [The Unique Games Theorem](https://github.com/openai/math/blob/main/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 102) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/102.md`](https://github.com/openai/math/blob/main/lean/docs/102.md), 5 Comparator link(s); review `unchecked`)

**219. [A Direct Proof of Optimal Max-Cut Hardness](https://github.com/openai/math/blob/main/preprints/A-Direct-Proof-of-Optimal-Max-Cut-Hardness-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 102) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/102.md`](https://github.com/openai/math/blob/main/lean/docs/102.md), 5 Comparator link(s); review `unchecked`)

**220. [The Factor-Two Hardness Threshold for Vertex Cover](https://github.com/openai/math/blob/main/preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 102) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/102.md`](https://github.com/openai/math/blob/main/lean/docs/102.md), 5 Comparator link(s); review `unchecked`)

**221. [Constant-factor hardness of Min-UnCut](https://github.com/openai/math/blob/main/preprints/Constant-factor-hardness-of-Min-UnCut-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 102) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/102.md`](https://github.com/openai/math/blob/main/lean/docs/102.md), 5 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**222. [Constant-factor hardness of directed feedback vertex set](https://github.com/openai/math/blob/main/preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 102) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/102.md`](https://github.com/openai/math/blob/main/lean/docs/102.md), 5 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**223. [Exact derandomization of logarithmic space: L = RL = BPL](https://github.com/openai/math/blob/main/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 103) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/103.md`](https://github.com/openai/math/blob/main/lean/docs/103.md), 1 Comparator link(s); review `unchecked`)

**224. [Turn-Based Stochastic Mean-Payoff Games in Deterministic Quasipolynomial Time](https://github.com/openai/math/blob/main/preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/stochastic-mean-payoff-games.pdf)**
- **Date:** October 5, 2026 | **Field:** Theoretical computer science (Family 104) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 104 have [`lean/docs/104.md`](https://github.com/openai/math/blob/main/lean/docs/104.md))

**225. [Mean-payoff parity games in quasipolynomial time](https://github.com/openai/math/blob/main/preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/mean-payoff-parity.pdf)**
- **Date:** October 5, 2026 | **Field:** Theoretical computer science (Family 104) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 104 have [`lean/docs/104.md`](https://github.com/openai/math/blob/main/lean/docs/104.md))

**226. [Deterministic quasipolynomial-time mean-payoff games](https://github.com/openai/math/blob/main/preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 104) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/104.md`](https://github.com/openai/math/blob/main/lean/docs/104.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**227. [Randomized quasipolynomial-time mean-payoff games](https://github.com/openai/math/blob/main/preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 104) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/104.md`](https://github.com/openai/math/blob/main/lean/docs/104.md), 2 Comparator link(s); review `unchecked`)

**228. [Perfect completeness for 2-to-1 games](https://github.com/openai/math/blob/main/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 105) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/105.md`](https://github.com/openai/math/blob/main/lean/docs/105.md), 1 Comparator link(s); review `unchecked`)

**229. [Hardness of finding large independent sets in three-colorable graphs](https://github.com/openai/math/blob/main/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 106) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/106.md`](https://github.com/openai/math/blob/main/lean/docs/106.md), 1 Comparator link(s); review `unchecked`)

**230. [An Upper Bound of 9/4 for the Matrix Multiplication Exponent](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf)**
- **Date:** October 2, 2026 | **Field:** Theoretical computer science (Family 107) | **Formally verified:** Yes — Lean 4 (`formalization.yaml`; review `unchecked`)

**231. [Complex Matrix Multiplication Below 2.258 and Rectangular Bounds](https://github.com/openai/math/blob/main/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 107) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/107.md`](https://github.com/openai/math/blob/main/lean/docs/107.md), 3 Comparator link(s); review `unchecked`)

**232. [Staggered extraction for exact matrix multiplication over every field](https://github.com/openai/math/blob/main/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 107) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/107.md`](https://github.com/openai/math/blob/main/lean/docs/107.md), 3 Comparator link(s); review `unchecked`)

**233. [A cubic lower bound for border determinantal complexity of the permanent](https://github.com/openai/math/blob/main/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 108) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/108.md`](https://github.com/openai/math/blob/main/lean/docs/108.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**234. [Integer multiplication below n log n](https://github.com/openai/math/blob/main/preprints/Integer-multiplication-below-n-log-n-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 109) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 109 have [`lean/docs/109.md`](https://github.com/openai/math/blob/main/lean/docs/109.md))

**235. [Squared-logarithmic randomized k-server on arbitrary metrics](https://github.com/openai/math/blob/main/preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 110) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/110.md`](https://github.com/openai/math/blob/main/lean/docs/110.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**236. [Uniform computation of the squared-logarithmic k-server bound](https://github.com/openai/math/blob/main/preprints/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 110) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/110.md`](https://github.com/openai/math/blob/main/lean/docs/110.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**237. [One Sample Suffices for Matroid Prophet Inequalities against an Almighty Adversary](https://github.com/openai/math/blob/main/preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026/final.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 111) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/111.md`](https://github.com/openai/math/blob/main/lean/docs/111.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**238. [Beyond the Square-Root Exponent for Depth-Three Boolean Circuits](https://github.com/openai/math/blob/main/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 112) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/112.md`](https://github.com/openai/math/blob/main/lean/docs/112.md), 1 Comparator link(s); review `unchecked`)

**239. [A Fully Polynomial Randomized Approximation Scheme for Perfect Matchings in General Graphs](https://github.com/openai/math/blob/main/preprints/A-Fully-Polynomial-Randomized-Approximation-Scheme-for-Perfect-Matchings-in-General-Graphs-September-23-2026/main.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 113) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/113.md`](https://github.com/openai/math/blob/main/lean/docs/113.md), 6 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**240. [Entropy and Face Dimension of the Perfect-Matching Polytope](https://github.com/openai/math/blob/main/preprints/Entropy-and-Face-Dimension-of-the-Perfect-Matching-Polytope-September-23-2026/main.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 113) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/113.md`](https://github.com/openai/math/blob/main/lean/docs/113.md), 6 Comparator link(s); review `unchecked`)

**241. [An FPRAS for Common Integer Polymatroid Bases with Binary Capacities](https://github.com/openai/math/blob/main/preprints/An-FPRAS-for-Common-Integer-Polymatroid-Bases-with-Binary-Capacities-October-5-2026/polymatroid-fpras.pdf)**
- **Date:** October 5, 2026 | **Field:** Theoretical computer science (Family 114) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 114 have [`lean/docs/114.md`](https://github.com/openai/math/blob/main/lean/docs/114.md))

**242. [Approximate counting of common bases of two matroids](https://github.com/openai/math/blob/main/preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/main.pdf)**
- **Date:** September 23, 2026 | **Field:** Theoretical computer science (Family 114) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/114.md`](https://github.com/openai/math/blob/main/lean/docs/114.md), 1 Comparator link(s); review `unchecked`)

**243. [Exact Uniform Sampling of Contingency Tables with Arbitrary Margins](https://github.com/openai/math/blob/main/preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 115) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/115.md`](https://github.com/openai/math/blob/main/lean/docs/115.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**244. [An FPRAS for Cell-Bounded Contingency Tables](https://github.com/openai/math/blob/main/preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 115) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/115.md`](https://github.com/openai/math/blob/main/lean/docs/115.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**245. [Uniform Matrix Hitting Points in Every Positive Characteristic](https://github.com/openai/math/blob/main/preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/uniform-matrix-hitting-points-positive-characteristic.pdf)**
- **Date:** October 4, 2026 | **Field:** Theoretical computer science (Family 116) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 116 have [`lean/docs/116.md`](https://github.com/openai/math/blob/main/lean/docs/116.md))

**246. [One Rational Matrix Hitting Point for Noncommutative Formulas](https://github.com/openai/math/blob/main/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 116) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/116.md`](https://github.com/openai/math/blob/main/lean/docs/116.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**247. [Polynomial Hitting Lists for Noncommutative Rational Formulas](https://github.com/openai/math/blob/main/preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 116) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/116.md`](https://github.com/openai/math/blob/main/lean/docs/116.md), 2 Comparator link(s); review `unchecked`)

**248. [Constant-factor hardness of uniform sparsest cut](https://github.com/openai/math/blob/main/preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 117) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 117 have [`lean/docs/117.md`](https://github.com/openai/math/blob/main/lean/docs/117.md))

**249. [Near-square-root logarithmic integrality gaps for uniform sparsest cut](https://github.com/openai/math/blob/main/preprints/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 117) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/117.md`](https://github.com/openai/math/blob/main/lean/docs/117.md), 1 Comparator link(s); review `unchecked`)

**250. [Additive hardness and unbounded configuration gaps in bin packing](https://github.com/openai/math/blob/main/preprints/Additive-hardness-and-unbounded-configuration-gaps-in-bin-packing-September-24-2026/Additive-hardness-and-unbounded-configuration-gaps-in-bin-packing-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 118) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/118.md`](https://github.com/openai/math/blob/main/lean/docs/118.md), 1 Comparator link(s); review `unchecked`)

**251. [Sharp binary-information contraction on the discrete cube](https://github.com/openai/math/blob/main/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 119) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/119.md`](https://github.com/openai/math/blob/main/lean/docs/119.md), 2 Comparator link(s); review `unchecked`)

**252. [Hellinger contraction with arbitrary Boolean output bias](https://github.com/openai/math/blob/main/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 119) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 119 have [`lean/docs/119.md`](https://github.com/openai/math/blob/main/lean/docs/119.md))

**253. [Almost-Linear-Time Maximum-Cardinality Matching in General Graphs](https://github.com/openai/math/blob/main/preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 120) | **Formally verified:** No (unformalized)

**254. [An Almost-Linear Approximation Scheme for Edit Distance](https://github.com/openai/math/blob/main/preprints/An-Almost-Linear-Approximation-Scheme-for-Edit-Distance-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 121) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/121.md`](https://github.com/openai/math/blob/main/lean/docs/121.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**255. [Uniform quasipolynomial-time trace reconstruction](https://github.com/openai/math/blob/main/preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/uniform-trace-reconstruction.pdf)**
- **Date:** October 5, 2026 | **Field:** Theoretical computer science (Family 122) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 122 have [`lean/docs/122.md`](https://github.com/openai/math/blob/main/lean/docs/122.md))

**256. [A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction](https://github.com/openai/math/blob/main/preprints/A-latest-anchor-induction-with-spectrally-compact-masks-for-worst-case-trace-reconstruction-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Theoretical computer science (Family 122) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 122 have [`lean/docs/122.md`](https://github.com/openai/math/blob/main/lean/docs/122.md))

**257. [Quantitative lower bounds for trace reconstruction](https://github.com/openai/math/blob/main/preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 122) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/122.md`](https://github.com/openai/math/blob/main/lean/docs/122.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**258. [A Polynomial-Time Algorithm for Three-Machine Unit-Job Scheduling](https://github.com/openai/math/blob/main/preprints/A-polynomial-time-algorithm-for-three-machine-unit-job-scheduling-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 124) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/124.md`](https://github.com/openai/math/blob/main/lean/docs/124.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**259. [Single-exponential recovery and bounded-price strictness for metric k-median](https://github.com/openai/math/blob/main/preprints/Single-Exponential-Recovery-and-Bounded-Price-Strictness-for-Metric-k-Median-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 125) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/125.md`](https://github.com/openai/math/blob/main/lean/docs/125.md), 4 Comparator link(s); review `unchecked`)

**260. [The approximation threshold for metric k-median](https://github.com/openai/math/blob/main/preprints/The-Approximation-Threshold-for-Metric-k-Median-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 125) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/125.md`](https://github.com/openai/math/blob/main/lean/docs/125.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**261. [Exponential PSD rank of positively shifted matching matrices](https://github.com/openai/math/blob/main/preprints/Exponential-PSD-rank-of-positively-shifted-matching-matrices-October-5-2026/shifted-matching-psd.pdf)**
- **Date:** October 5, 2026 | **Field:** Theoretical computer science (Family 126) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/126.md`](https://github.com/openai/math/blob/main/lean/docs/126.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**262. [Average sensitivity of polynomial threshold functions](https://github.com/openai/math/blob/main/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 127) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/127.md`](https://github.com/openai/math/blob/main/lean/docs/127.md), 1 Comparator link(s); review `unchecked`)

**263. [A Polynomial-Time 2-Approximation for Shortest Common Superstring](https://github.com/openai/math/blob/main/preprints/A-Polynomial-Time-2-Approximation-for-Shortest-Common-Superstring-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Theoretical computer science (Family 128) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/128.md`](https://github.com/openai/math/blob/main/lean/docs/128.md), 1 Comparator link(s); review `unchecked`)

**264. [An exponential state lower bound for two-way nondeterministic complementation](https://github.com/openai/math/blob/main/preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 129) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/129.md`](https://github.com/openai/math/blob/main/lean/docs/129.md), 3 Comparator link(s); review `unchecked`)

**265. [An exponential two-way deterministic state lower bound for one-way liveness](https://github.com/openai/math/blob/main/preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 129) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/129.md`](https://github.com/openai/math/blob/main/lean/docs/129.md), 3 Comparator link(s); review `unchecked`)

**266. [An explicit power saving for the exact discrete Fourier transform](https://github.com/openai/math/blob/main/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 130) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/130.md`](https://github.com/openai/math/blob/main/lean/docs/130.md), 4 Comparator link(s); review `unchecked`)

**267. [Finite tensor savings and exact Fourier circuits](https://github.com/openai/math/blob/main/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 130) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/130.md`](https://github.com/openai/math/blob/main/lean/docs/130.md), 4 Comparator link(s); review `unchecked`)

**268. [Polynomial mixing of the switch chain for every graphical degree sequence](https://github.com/openai/math/blob/main/preprints/Polynomial-Mixing-of-the-Switch-Chain-for-Every-Graphical-Degree-Sequence-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 131) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/131.md`](https://github.com/openai/math/blob/main/lean/docs/131.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**269. [A superquadratic separation between sensitivity and block sensitivity](https://github.com/openai/math/blob/main/preprints/A-superquadratic-separation-between-sensitivity-and-block-sensitivity-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 132) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/132.md`](https://github.com/openai/math/blob/main/lean/docs/132.md), 1 Comparator link(s); review `unchecked`)

**270. [Parity lifts and bounded-treewidth witnesses for Weisfeiler–Leman equivalence](https://github.com/openai/math/blob/main/preprints/Parity-lifts-and-bounded-treewidth-witnesses-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 133) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/133.md`](https://github.com/openai/math/blob/main/lean/docs/133.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**271. [The complexity of identifying a graph by Weisfeiler–Leman refinement](https://github.com/openai/math/blob/main/preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 133) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/133.md`](https://github.com/openai/math/blob/main/lean/docs/133.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**272. [Unconditional time lower bounds for Weisfeiler–Leman equivalence](https://github.com/openai/math/blob/main/preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 133) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/133.md`](https://github.com/openai/math/blob/main/lean/docs/133.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**273. [Variable-dimension Weisfeiler–Leman equivalence on general and subcubic graphs](https://github.com/openai/math/blob/main/preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 133) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/133.md`](https://github.com/openai/math/blob/main/lean/docs/133.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**274. [Finite Monoid Computations and a Uniform Generalized Star-Height Bound](https://github.com/openai/math/blob/main/preprints/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 134) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/134.md`](https://github.com/openai/math/blob/main/lean/docs/134.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**275. [Generalized Star Height at Most Four](https://github.com/openai/math/blob/main/preprints/Generalized-Star-Height-at-Most-Four-September-25-2026/Generalized-Star-Height-at-Most-Four-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 134) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/134.md`](https://github.com/openai/math/blob/main/lean/docs/134.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**276. [Generalized Star Height at Most Three](https://github.com/openai/math/blob/main/preprints/Generalized-Star-Height-at-Most-Three-September-25-2026/article.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 134) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/134.md`](https://github.com/openai/math/blob/main/lean/docs/134.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**277. [Homogeneous depth-five lower bounds for iterated matrix multiplication](https://github.com/openai/math/blob/main/preprints/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026/Homogeneous-depth-five-lower-bounds-for-iterated-matrix-multiplication-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 135) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/135.md`](https://github.com/openai/math/blob/main/lean/docs/135.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**278. [The PCP-for-PPAD conjecture: a quasilinear reduction](https://github.com/openai/math/blob/main/preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 136) | **Formally verified:** No (unformalized)

**279. [Simulating One-Tape Time in Two-Fifths-Power Space](https://github.com/openai/math/blob/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026/article.pdf)**
- **Date:** September 25, 2026 | **Field:** Theoretical computer science (Family 137) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/137.md`](https://github.com/openai/math/blob/main/lean/docs/137.md), 1 Comparator link(s); review `unchecked`)

**280. [Subset Sum in Time O(2^{0.49*n*})](https://github.com/openai/math/blob/main/preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf)**
- **Date:** October 4, 2026 | **Field:** Theoretical computer science (Family 138) | **Formally verified:** No (unformalized)

**281. [A Low-Space Algorithm for Worst-Case Subset Sum](https://github.com/openai/math/blob/main/preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Theoretical computer science (Family 138) | **Formally verified:** No (unformalized)

**282. [Subpolynomial query complexity for well-conditioned log-concave sampling](https://github.com/openai/math/blob/main/preprints/Subpolynomial-query-complexity-for-well-conditioned-log-concave-sampling-September-26-2026/article.pdf)**
- **Date:** September 26, 2026 | **Field:** Theoretical computer science (Family 139) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/139.md`](https://github.com/openai/math/blob/main/lean/docs/139.md), 1 Comparator link(s); review `unchecked`)

**283. [Memory and precision in noiseless Gaussian regression](https://github.com/openai/math/blob/main/preprints/Memory-and-precision-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Theoretical computer science (Family 140) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/140.md`](https://github.com/openai/math/blob/main/lean/docs/140.md), 8 Comparator link(s); review `unchecked`)

**284. [Posterior replicas and conditional information in Gaussian regression](https://github.com/openai/math/blob/main/preprints/Posterior-replicas-and-conditional-information-in-Gaussian-regression-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Theoretical computer science (Family 140) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/140.md`](https://github.com/openai/math/blob/main/lean/docs/140.md), 8 Comparator link(s); review `unchecked`)

**285. [Localization costs and information growth for exact Gaussian observations](https://github.com/openai/math/blob/main/preprints/Localization-costs-and-information-growth-for-exact-Gaussian-observations-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Theoretical computer science (Family 140) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/140.md`](https://github.com/openai/math/blob/main/lean/docs/140.md), 8 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**286. [Projection moments, positive cap domination, and Riesz estimates on the sphere](https://github.com/openai/math/blob/main/preprints/Projection-moments-positive-cap-domination-and-Riesz-estimates-on-the-sphere-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Theoretical computer science (Family 140) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/140.md`](https://github.com/openai/math/blob/main/lean/docs/140.md), 8 Comparator link(s); review `unchecked`)

**287. [Replacing Gaussian observations in memory-constrained inference](https://github.com/openai/math/blob/main/preprints/Replacing-Gaussian-observations-in-memory-constrained-inference-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Theoretical computer science (Family 140) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/140.md`](https://github.com/openai/math/blob/main/lean/docs/140.md), 8 Comparator link(s); review `unchecked`)

**288. [Subsphere methods for memory-sample lower bounds in noiseless Gaussian regression](https://github.com/openai/math/blob/main/preprints/Subsphere-methods-for-memory-sample-lower-bounds-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Theoretical computer science (Family 140) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/140.md`](https://github.com/openai/math/blob/main/lean/docs/140.md), 8 Comparator link(s); review `unchecked`)

**289. [Existential–universal real sentences in the counting hierarchy](https://github.com/openai/math/blob/main/preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/etr-counting-hierarchy.pdf)**
- **Date:** October 4, 2026 | **Field:** Theoretical computer science (Family 141) | **Formally verified:** No (unformalized)

**290. [Deterministic Polynomial Factorization over Prime Fields](https://github.com/openai/math/blob/main/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/Deterministic-Polynomial-Factorization-over-Prime-Fields.pdf)**
- **Date:** October 4, 2026 | **Field:** Theoretical computer science (Family 142) | **Formally verified:** No (unformalized)

**291. [The Exponential Time Hypothesis is False](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf)**
- **Date:** October 25, 2026 | **Field:** Theoretical computer science (Family 378) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/378.md`](https://github.com/openai/math/blob/main/lean/docs/378.md), 1 Comparator link(s); review `unchecked`)

**292. [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)**
- **Date:** November 24, 2026 | **Field:** Theoretical computer science (Family 379) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/107.md`](https://github.com/openai/math/blob/main/lean/docs/107.md), 3 Comparator link(s); review `unchecked`)

**293. [Paths, trees and grids separate Valiant’s hierarchy](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf)**
- **Date:** November 24, 2026 | **Field:** Theoretical computer science (Family 379) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/379.md`](https://github.com/openai/math/blob/main/lean/docs/379.md), 14 Comparator link(s); review `unchecked`)

**294. [Circuit lower bounds for Hamiltonian cycle and the permanent](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf)**
- **Date:** November 24, 2026 | **Field:** Theoretical computer science (Family 379) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/379.md`](https://github.com/openai/math/blob/main/lean/docs/379.md), 14 Comparator link(s); review `unchecked`)

**295. [The logarithmic exponent of finite Fourier transforms](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf)**
- **Date:** November 24, 2026 | **Field:** Theoretical computer science (Family 379) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/130.md`](https://github.com/openai/math/blob/main/lean/docs/130.md), 4 Comparator link(s); review `unchecked`)

**296. [The logarithmic exponent of integer multiplication on tapes](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf)**
- **Date:** November 24, 2026 | **Field:** Theoretical computer science (Family 379) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/109.md`](https://github.com/openai/math/blob/main/lean/docs/109.md), 4 Comparator link(s); review `unchecked`)

**297. [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf)**
- **Date:** November 24, 2026 | **Field:** Theoretical computer science (Family 379) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/107.md`](https://github.com/openai/math/blob/main/lean/docs/107.md), 3 Comparator link(s); review `unchecked`)

**298. [An exponential bound for sunflowers](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf)**
- **Date:** November 24, 2026 | **Field:** Theoretical computer science (Family 379) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/379.md`](https://github.com/openai/math/blob/main/lean/docs/379.md), 14 Comparator link(s); review `unchecked`)

**299. [Strongly polynomial linear programming](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf)**
- **Date:** November 24, 2026 | **Field:** Theoretical computer science (Family 380) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/380.md`](https://github.com/openai/math/blob/main/lean/docs/380.md), 9 Comparator link(s); review `unchecked`)

**300. [Superpolynomial graph diameter of simple polytopes](https://github.com/openai/math/blob/main/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf)**
- **Date:** November 24, 2026 | **Field:** Theoretical computer science (Family 380) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/380.md`](https://github.com/openai/math/blob/main/lean/docs/380.md), 9 Comparator link(s); review `unchecked`)

### Dynamical systems and ergodic theory (12 families, 19 manuscripts)

**301. [Uniform bounds for planar polynomial limit cycles](https://github.com/openai/math/blob/main/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Dynamical systems and ergodic theory (Family 143) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 143 have [`lean/docs/143.md`](https://github.com/openai/math/blob/main/lean/docs/143.md))

**302. [Two limit cycles for quintic Liénard systems](https://github.com/openai/math/blob/main/preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/two-limit-cycles-for-quintic-lienard-systems-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Dynamical systems and ergodic theory (Family 143) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/143.md`](https://github.com/openai/math/blob/main/lean/docs/143.md), 1 Comparator link(s); review `unchecked`)

**303. [A smooth three-torus diffeomorphism with simple Lebesgue spectrum](https://github.com/openai/math/blob/main/preprints/A-smooth-three-torus-diffeomorphism-with-simple-Lebesgue-spectrum-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Dynamical systems and ergodic theory (Family 144) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/144.md`](https://github.com/openai/math/blob/main/lean/docs/144.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**304. [Rokhlin's multiple-mixing problem for one transformation](https://github.com/openai/math/blob/main/preprints/Rokhlins-multiple-mixing-problem-for-one-transformation-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Dynamical systems and ergodic theory (Family 145) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/145.md`](https://github.com/openai/math/blob/main/lean/docs/145.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**305. [Positive Metric Entropy for the Standard Map at Large Parameters](https://github.com/openai/math/blob/main/preprints/Positive-Metric-Entropy-for-the-Standard-Map-at-Large-Parameters-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Dynamical systems and ergodic theory (Family 146) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/146.md`](https://github.com/openai/math/blob/main/lean/docs/146.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**306. [Continuous Phase Foliations Create Analytic Caustic Collars](https://github.com/openai/math/blob/main/preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Dynamical systems and ergodic theory (Family 147) | **Formally verified:** No (unformalized)

**307. [Rigidity of Smooth Billiards with a Continuous Caustic Collar](https://github.com/openai/math/blob/main/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Dynamical systems and ergodic theory (Family 147) | **Formally verified:** No (unformalized)

**308. [The entropy-rate dimension formula for self-similar measures on the line](https://github.com/openai/math/blob/main/preprints/The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Dynamical systems and ergodic theory (Family 148) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/148.md`](https://github.com/openai/math/blob/main/lean/docs/148.md), 2 Comparator link(s); review `unchecked`)

**309. [Uniform Permanence in Weakly Reversible Mass-Action Systems](https://github.com/openai/math/blob/main/preprints/Uniform-Permanence-in-Weakly-Reversible-Mass-Action-Systems-October-5-2026/permanence.pdf)**
- **Date:** October 5, 2026 | **Field:** Dynamical systems and ergodic theory (Family 149) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 149 have [`lean/docs/149.md`](https://github.com/openai/math/blob/main/lean/docs/149.md))

**310. [Boundedness and persistence of weakly reversible mass-action systems](https://github.com/openai/math/blob/main/preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Dynamical systems and ergodic theory (Family 149) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/149.md`](https://github.com/openai/math/blob/main/lean/docs/149.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**311. [Weak mixing of triangular billiards with an irrational angle](https://github.com/openai/math/blob/main/preprints/Weak-mixing-of-triangular-billiards-with-an-irrational-angle-October-5-2026/weak-mixing-triangular-billiards.pdf)**
- **Date:** October 5, 2026 | **Field:** Dynamical systems and ergodic theory (Family 150) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 150 have [`lean/docs/150.md`](https://github.com/openai/math/blob/main/lean/docs/150.md))

**312. [Ergodicity of triangular billiards with an irrational angle](https://github.com/openai/math/blob/main/preprints/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Dynamical systems and ergodic theory (Family 150) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/150.md`](https://github.com/openai/math/blob/main/lean/docs/150.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**313. [A C^1 Counterexample to the Entropy Conjecture](https://github.com/openai/math/blob/main/preprints/A-C1-Counterexample-to-the-Entropy-Conjecture-September-25-2026/article.pdf)**
- **Date:** September 25, 2026 | **Field:** Dynamical systems and ergodic theory (Family 151) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/151.md`](https://github.com/openai/math/blob/main/lean/docs/151.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**314. [A zero-entropy system without a smooth positive-volume model](https://github.com/openai/math/blob/main/preprints/A-finite-entropy-system-without-a-smooth-positive-volume-model-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Dynamical systems and ergodic theory (Family 152) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/152.md`](https://github.com/openai/math/blob/main/lean/docs/152.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**315. [Arithmetic classification and non-Pisot singularity for Bernoulli convolutions](https://github.com/openai/math/blob/main/preprints/Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026/paper.pdf)**
- **Date:** October 3, 2026 | **Field:** Dynamical systems and ergodic theory (Family 153) | **Formally verified:** No (unformalized)

**316. [Pointwise Multiple Ergodic Averages for Mixing Transformations](https://github.com/openai/math/blob/main/preprints/Pointwise-Multiple-Ergodic-Averages-for-Mixing-Transformations-October-4-2026/multiple-ergodic-averages.pdf)**
- **Date:** October 4, 2026 | **Field:** Dynamical systems and ergodic theory (Family 154) | **Formally verified:** No (unformalized)

**317. [Pointwise convergence of fourfold ergodic averages for mixing transformations](https://github.com/openai/math/blob/main/preprints/Pointwise-convergence-of-fourfold-ergodic-averages-for-mixing-transformations-October-4-2026/fourfold-ergodic-averages.pdf)**
- **Date:** October 4, 2026 | **Field:** Dynamical systems and ergodic theory (Family 154) | **Formally verified:** No (unformalized)

**318. [Triple ergodic averages with distinct integer slopes](https://github.com/openai/math/blob/main/preprints/Triple-ergodic-averages-with-distinct-integer-slopes-October-4-2026/triple-ergodic-distinct-slopes.pdf)**
- **Date:** October 4, 2026 | **Field:** Dynamical systems and ergodic theory (Family 154) | **Formally verified:** No (unformalized)

**319. [Pointwise convergence of triple ergodic averages for mixing transformations](https://github.com/openai/math/blob/main/preprints/Pointwise-convergence-of-triple-ergodic-averages-for-mixing-transformations-October-4-2026/pointwise-triple-ergodic-averages-mixing-transformations.pdf)**
- **Date:** October 4, 2026 | **Field:** Dynamical systems and ergodic theory (Family 154) | **Formally verified:** No (unformalized)

### Combinatorics (37 families, 50 manuscripts)

**320. [A translational tile with no fully periodic tiling in dimension three](https://github.com/openai/math/blob/main/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 155) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/155.md`](https://github.com/openai/math/blob/main/lean/docs/155.md), 1 Comparator link(s); review `unchecked`)

**321. [A nine-dimensional counterexample to Borsuk's covering assertion](https://github.com/openai/math/blob/main/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 156) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/156.md`](https://github.com/openai/math/blob/main/lean/docs/156.md), 1 Comparator link(s); review `unchecked`)

**322. [A counterexample to Hadwiger's conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 157) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/157.md`](https://github.com/openai/math/blob/main/lean/docs/157.md), 2 Comparator link(s); review `unchecked`)

**323. [A counterexample to the Colin de Verdière chromatic conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-the-Colin-de-Verdiere-chromatic-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 157) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 157 have [`lean/docs/157.md`](https://github.com/openai/math/blob/main/lean/docs/157.md))

**324. [A linear list-coloring bound in terms of the Hadwiger number](https://github.com/openai/math/blob/main/preprints/A-linear-list-coloring-bound-in-terms-of-the-Hadwiger-number-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 157) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/157.md`](https://github.com/openai/math/blob/main/lean/docs/157.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**325. [The Euclidean plane is not five-colorable](https://github.com/openai/math/blob/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 158) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/158.md`](https://github.com/openai/math/blob/main/lean/docs/158.md), 2 Comparator link(s); review `unchecked`)

**326. [Quasipolynomial Bounds for Arithmetic Progressions](https://github.com/openai/math/blob/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 159) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/159.md`](https://github.com/openai/math/blob/main/lean/docs/159.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**327. [Quantitative Superexponential Bounds for van der Waerden Numbers](https://github.com/openai/math/blob/main/preprints/Quantitative-Superexponential-Bounds-for-van-der-Waerden-Numbers-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 160) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/160.md`](https://github.com/openai/math/blob/main/lean/docs/160.md), 1 Comparator link(s); review `unchecked`)

**328. [A counterexample to Sidorenko's conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 161) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/161.md`](https://github.com/openai/math/blob/main/lean/docs/161.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**329. [Balanced counterexamples to Ryser's conjecture at prime orders](https://github.com/openai/math/blob/main/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Combinatorics (Family 162) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/162.md`](https://github.com/openai/math/blob/main/lean/docs/162.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**330. [A counterexample to Ryser's covering conjecture](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 162) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/162.md`](https://github.com/openai/math/blob/main/lean/docs/162.md), 3 Comparator link(s); review `unchecked`)

**331. [Monochromatic finite sums and products in the positive integers](https://github.com/openai/math/blob/main/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 164) | **Formally verified:** No (unformalized)

**332. [The crossing number of complete graphs](https://github.com/openai/math/blob/main/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 165) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/165.md`](https://github.com/openai/math/blob/main/lean/docs/165.md), 2 Comparator link(s); review `unchecked`)

**333. [The crossing number of complete bipartite graphs](https://github.com/openai/math/blob/main/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 165) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/165.md`](https://github.com/openai/math/blob/main/lean/docs/165.md), 2 Comparator link(s); review `unchecked`)

**334. [The higher-dimensional Erdős distinct-distances conjecture](https://github.com/openai/math/blob/main/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 166) | **Formally verified:** No (unformalized)

**335. [The weak pinned planar distance theorem](https://github.com/openai/math/blob/main/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 167) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/167.md`](https://github.com/openai/math/blob/main/lean/docs/167.md), 2 Comparator link(s); review `unchecked`)

**336. [A power saving for planar unit distances](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 167) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/167.md`](https://github.com/openai/math/blob/main/lean/docs/167.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**337. [Combinatorial invariance of Kazhdan–Lusztig polynomials](https://github.com/openai/math/blob/main/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 168) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/168.md`](https://github.com/openai/math/blob/main/lean/docs/168.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**338. [Elementary positivity of chromatic quasisymmetric functions](https://github.com/openai/math/blob/main/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 169) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/169.md`](https://github.com/openai/math/blob/main/lean/docs/169.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**339. [The sharp logarithmic exponent of r(5,t)](https://github.com/openai/math/blob/main/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 170) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/170.md`](https://github.com/openai/math/blob/main/lean/docs/170.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**340. [Sharp logarithmic exponents for fixed off-diagonal Ramsey numbers](https://github.com/openai/math/blob/main/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 170) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/170.md`](https://github.com/openai/math/blob/main/lean/docs/170.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**341. [The hypercube Ramsey number has linear order](https://github.com/openai/math/blob/main/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 171) | **Formally verified:** No (unformalized)

**342. [A classification of finite Euclidean Ramsey configurations](https://github.com/openai/math/blob/main/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 172) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/172.md`](https://github.com/openai/math/blob/main/lean/docs/172.md), 7 Comparator link(s); review `unchecked`)

**343. [A proof of Seymour’s second-neighborhood conjecture](https://github.com/openai/math/blob/main/preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 173) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/173.md`](https://github.com/openai/math/blob/main/lean/docs/173.md), 1 Comparator link(s); review `unchecked`)

**344. [The strong thin tree conjecture](https://github.com/openai/math/blob/main/preprints/The-strong-thin-tree-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 174) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/174.md`](https://github.com/openai/math/blob/main/lean/docs/174.md), 2 Comparator link(s); review `unchecked`)

**345. [A polynomial-time construction of strong thin trees](https://github.com/openai/math/blob/main/preprints/A-polynomial-time-construction-of-strong-thin-trees-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 174) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/174.md`](https://github.com/openai/math/blob/main/lean/docs/174.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**346. [Graph Decompositions at the Integral Expectation Threshold](https://github.com/openai/math/blob/main/preprints/Graph-Decompositions-at-the-Integral-Expectation-Threshold-October-5-2026/graph-threshold-decompositions.pdf)**
- **Date:** October 5, 2026 | **Field:** Combinatorics (Family 175) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 175 have [`lean/docs/175.md`](https://github.com/openai/math/blob/main/lean/docs/175.md))

**347. [Integral and fractional expectation thresholds are equivalent](https://github.com/openai/math/blob/main/preprints/Integral-and-fractional-expectation-thresholds-are-equivalent-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 175) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/175.md`](https://github.com/openai/math/blob/main/lean/docs/175.md), 2 Comparator link(s); review `unchecked`)

**348. [Talagrand’s discrete-convexity conjecture](https://github.com/openai/math/blob/main/preprints/Talagrands-discrete-convexity-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 175) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/175.md`](https://github.com/openai/math/blob/main/lean/docs/175.md), 2 Comparator link(s); review `unchecked`)

**349. [The second Kahn–Kalai conjecture](https://github.com/openai/math/blob/main/preprints/The-second-Kahn-Kalai-conjecture-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 176) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/176.md`](https://github.com/openai/math/blob/main/lean/docs/176.md), 1 Comparator link(s); review `unchecked`)

**350. [Bounded-degree coboundary expanders in every dimension](https://github.com/openai/math/blob/main/preprints/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 177) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/177.md`](https://github.com/openai/math/blob/main/lean/docs/177.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**351. [Deterministic nonbipartite Ramanujan graphs in every fixed degree](https://github.com/openai/math/blob/main/preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 178) | **Formally verified:** No (unformalized)

**352. [The circulant Hadamard conjecture](https://github.com/openai/math/blob/main/preprints/The-circulant-Hadamard-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Combinatorics (Family 179) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/179.md`](https://github.com/openai/math/blob/main/lean/docs/179.md), 2 Comparator link(s); review `unchecked`)

**353. [Paired states and Hamiltonian cycles in cubic bipartite planar graphs](https://github.com/openai/math/blob/main/preprints/Paired-states-and-Hamiltonian-cycles-in-cubic-bipartite-planar-graphs-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 180) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/180.md`](https://github.com/openai/math/blob/main/lean/docs/180.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**354. [A linear cycle-and-edge decomposition of every graph](https://github.com/openai/math/blob/main/preprints/A-linear-cycle-and-edge-decomposition-of-every-graph-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 181) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/181.md`](https://github.com/openai/math/blob/main/lean/docs/181.md), 1 Comparator link(s); review `unchecked`)

**355. [A power saving for intersective polynomial differences with an exponent depending only on the degree](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-intersective-polynomial-differences-with-an-exponent-depending-only-on-the-degree-October-5-2026/power-saving-intersective-polynomial-differences.pdf)**
- **Date:** October 5, 2026 | **Field:** Combinatorics (Family 182) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 182 have [`lean/docs/182.md`](https://github.com/openai/math/blob/main/lean/docs/182.md))

**356. [A Power Saving for Polynomial Differences at Prime Arguments](https://github.com/openai/math/blob/main/preprints/A-Power-Saving-for-Polynomial-Differences-at-Prime-Arguments-October-5-2026/prime-argument-polynomial-differences.pdf)**
- **Date:** October 5, 2026 | **Field:** Combinatorics (Family 182) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 182 have [`lean/docs/182.md`](https://github.com/openai/math/blob/main/lean/docs/182.md))

**357. [A power saving for square-difference-free sets](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 182) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/182.md`](https://github.com/openai/math/blob/main/lean/docs/182.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**358. [A power saving for planar halving lines](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-planar-halving-lines-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Combinatorics (Family 183) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/183.md`](https://github.com/openai/math/blob/main/lean/docs/183.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**359. [Correspondence coloring graphs with a forbidden clique](https://github.com/openai/math/blob/main/preprints/Correspondence-Coloring-Graphs-with-a-Forbidden-Clique-October-5-2026/correspondence-coloring-forbidden-clique.pdf)**
- **Date:** October 5, 2026 | **Field:** Combinatorics (Family 184) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 184 have [`lean/docs/184.md`](https://github.com/openai/math/blob/main/lean/docs/184.md))

**360. [A logarithmic independence bound for clique-free graphs](https://github.com/openai/math/blob/main/preprints/A-Logarithmic-Independence-Bound-for-Clique-Free-Graphs-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Combinatorics (Family 184) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/184.md`](https://github.com/openai/math/blob/main/lean/docs/184.md), 1 Comparator link(s); review `unchecked`)

**361. [A Counterexample to the Infinite Matroid Packing/Covering Conjecture](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-the-Infinite-Matroid-Packing-Covering-Conjecture-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Combinatorics (Family 185) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/185.md`](https://github.com/openai/math/blob/main/lean/docs/185.md), 2 Comparator link(s); review `unchecked`)

**362. [A uniform influence bound for hypergraph properties](https://github.com/openai/math/blob/main/preprints/A-uniform-influence-bound-for-hypergraph-properties-October-5-2026/hypergraph-influences.pdf)**
- **Date:** October 5, 2026 | **Field:** Combinatorics (Family 186) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 186 have [`lean/docs/186.md`](https://github.com/openai/math/blob/main/lean/docs/186.md))

**363. [A Sharp Threshold Bound for Monotone Graph Properties](https://github.com/openai/math/blob/main/preprints/A-Sharp-Threshold-Bound-for-Monotone-Graph-Properties-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Combinatorics (Family 186) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/186.md`](https://github.com/openai/math/blob/main/lean/docs/186.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**364. [Snaky in 21 Maker moves](https://github.com/openai/math/blob/main/preprints/Snaky-in-21-Maker-moves-September-25-2026/article.pdf)**
- **Date:** September 25, 2026 | **Field:** Combinatorics (Family 187) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/187.md`](https://github.com/openai/math/blob/main/lean/docs/187.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**365. [The sharp terminal leave in random triangle removal](https://github.com/openai/math/blob/main/preprints/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Combinatorics (Family 188) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/188.md`](https://github.com/openai/math/blob/main/lean/docs/188.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**366. [Cycle--clique Ramsey numbers](https://github.com/openai/math/blob/main/preprints/Cycle-clique-Ramsey-numbers-September-25-2026/Cycle-clique-Ramsey-numbers-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Combinatorics (Family 189) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/189.md`](https://github.com/openai/math/blob/main/lean/docs/189.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**367. [Polynomial removal fails for ordered binary matrices](https://github.com/openai/math/blob/main/preprints/Polynomial-removal-fails-for-ordered-binary-matrices-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Combinatorics (Family 190) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/190.md`](https://github.com/openai/math/blob/main/lean/docs/190.md), 1 Comparator link(s); review `unchecked`)

**368. [A power improvement in the Heilbronn triangle lower bound](https://github.com/openai/math/blob/main/preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Combinatorics (Family 191) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/191.md`](https://github.com/openai/math/blob/main/lean/docs/191.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**369. [Unbounded Violations of the Square-Root Degree Bound](https://github.com/openai/math/blob/main/preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026.pdf)**
- **Date:** September 26, 2026 | **Field:** Combinatorics (Family 192) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/192.md`](https://github.com/openai/math/blob/main/lean/docs/192.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

### Algebra (18 families, 29 manuscripts)

**370. [Positivity of Serre's Intersection Multiplicity](https://github.com/openai/math/blob/main/preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 193) | **Formally verified:** No (unformalized)

**371. [Lech's multiplicity conjecture](https://github.com/openai/math/blob/main/preprints/Lechs-multiplicity-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 194) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/194.md`](https://github.com/openai/math/blob/main/lean/docs/194.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**372. [A Complete Local Domain without a Small Cohen–Macaulay Module](https://github.com/openai/math/blob/main/preprints/A-Complete-Local-Domain-Without-a-Small-Cohen-Macaulay-Module-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 195) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/195.md`](https://github.com/openai/math/blob/main/lean/docs/195.md), 1 Comparator link(s); review `unchecked`)

**373. [A Torsion-Free Group Algebra with Zero Divisors](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Group-Algebra-with-Zero-Divisors-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 196) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/196.md`](https://github.com/openai/math/blob/main/lean/docs/196.md), 1 Comparator link(s); review `unchecked`)

**374. [A Torsion-Free Group Algebra That Is Not Directly Finite](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/direct-finiteness.pdf)**
- **Date:** October 4, 2026 | **Field:** Algebra (Family 197) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 197 have [`lean/docs/197.md`](https://github.com/openai/math/blob/main/lean/docs/197.md))

**375. [A Counterexample to Kaplansky's Direct-Finiteness Conjecture in Characteristic Two](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 197) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/197.md`](https://github.com/openai/math/blob/main/lean/docs/197.md), 4 Comparator link(s); review `unchecked`)

**376. [A Counterexample to the Group-Ring Determinant Conjecture](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 197) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/197.md`](https://github.com/openai/math/blob/main/lean/docs/197.md), 4 Comparator link(s); review `unchecked`)

**377. [A Counterexample to Kaplansky's Direct-Finiteness Conjecture in Odd Characteristic](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebra (Family 197) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/197.md`](https://github.com/openai/math/blob/main/lean/docs/197.md), 4 Comparator link(s); review `unchecked`)

**378. [An algebra of infinite little finitistic dimension](https://github.com/openai/math/blob/main/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 198) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/198.md`](https://github.com/openai/math/blob/main/lean/docs/198.md), 2 Comparator link(s); review `unchecked`)

**379. [An explicit counterexample to the Auslander-Reiten conjecture](https://github.com/openai/math/blob/main/preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 199) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/199.md`](https://github.com/openai/math/blob/main/lean/docs/199.md), 2 Comparator link(s); review `unchecked`)

**380. [A counterexample to Tachikawa's second conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 199) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/199.md`](https://github.com/openai/math/blob/main/lean/docs/199.md), 2 Comparator link(s); review `unchecked`)

**381. [The Artinian Lex-Plus-Powers Betti Theorem](https://github.com/openai/math/blob/main/preprints/The-Artinian-Lex-Plus-Powers-Betti-Theorem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 200) | **Formally verified:** No (unformalized)

**382. [Commuting Division-Coefficient Forms and the Artinian Eisenbud--Green--Harris Conjecture](https://github.com/openai/math/blob/main/preprints/Commuting-Division-Coefficient-Forms-and-the-Artinian-Eisenbud-Green-Harris-Conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 200) | **Formally verified:** No (unformalized)

**383. [A Counterexample to Kurosh’s Division-Ring Problem](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 201) | **Formally verified:** No (unformalized)

**384. [The Blockwise Alperin Weight Conjecture](https://github.com/openai/math/blob/main/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Algebra (Family 202) | **Formally verified:** No (unformalized)

**385. [Donovan's Conjecture over Algebraically Closed Fields](https://github.com/openai/math/blob/main/preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebra (Family 203) | **Formally verified:** No (unformalized)

**386. [Integral Donovan Finiteness over Witt Vectors](https://github.com/openai/math/blob/main/preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Algebra (Family 203) | **Formally verified:** No (unformalized)

**387. [Tensor saturation for even spin groups](https://github.com/openai/math/blob/main/preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebra (Family 204) | **Formally verified:** No (unformalized)

**388. [Universal Tensor Squares for Symmetric Groups](https://github.com/openai/math/blob/main/preprints/Universal-Tensor-Squares-for-Symmetric-Groups-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebra (Family 205) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/205.md`](https://github.com/openai/math/blob/main/lean/docs/205.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**389. [A Cyclic Polytabloid Proof of Saxl's Conjecture](https://github.com/openai/math/blob/main/preprints/A-Cyclic-Polytabloid-Proof-of-Saxls-Conjecture-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebra (Family 205) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/205.md`](https://github.com/openai/math/blob/main/lean/docs/205.md), 2 Comparator link(s); review `unchecked`)

**390. [Finite congruence lattices: characterization and undecidability](https://github.com/openai/math/blob/main/preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebra (Family 206) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/206.md`](https://github.com/openai/math/blob/main/lean/docs/206.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**391. [A negative solution to the finite lattice representation problem](https://github.com/openai/math/blob/main/preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebra (Family 206) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 206 have [`lean/docs/206.md`](https://github.com/openai/math/blob/main/lean/docs/206.md))

**392. [The ℓ¹-Bass Conjecture for Discrete Groups](https://github.com/openai/math/blob/main/preprints/The-l1-Bass-Conjecture-for-Discrete-Groups-October-5-2026/l1-bass-conjecture.pdf)**
- **Date:** October 5, 2026 | **Field:** Algebra (Family 207) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 207 have [`lean/docs/207.md`](https://github.com/openai/math/blob/main/lean/docs/207.md))

**393. [The Bass trace conjecture and the characteristic-zero Kaplansky idempotent conjecture](https://github.com/openai/math/blob/main/preprints/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebra (Family 207) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/207.md`](https://github.com/openai/math/blob/main/lean/docs/207.md), 2 Comparator link(s); review `unchecked`)

**394. [Fiber functors for finite symmetric tensor categories in positive characteristic](https://github.com/openai/math/blob/main/preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Algebra (Family 208) | **Formally verified:** No (unformalized)

**395. [An integral counterexample to Gersten's conjecture](https://github.com/openai/math/blob/main/preprints/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Algebra (Family 209) | **Formally verified:** No (unformalized)

**396. [An integral degree-three Gersten counterexample](https://github.com/openai/math/blob/main/preprints/An-Integral-Degree-Three-Gersten-Counterexample-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Algebra (Family 209) | **Formally verified:** No (unformalized)

**397. [Foulkes' conjecture for the sixth symmetric power](https://github.com/openai/math/blob/main/preprints/Foulkes-Conjecture-for-the-Sixth-Symmetric-Power-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Algebra (Family 210) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 210 have [`lean/docs/210.md`](https://github.com/openai/math/blob/main/lean/docs/210.md))

**398. [Quadratic stabilization of the canonical Foulkes--Howe map](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Algebra (Family 210) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/210.md`](https://github.com/openai/math/blob/main/lean/docs/210.md), 1 Comparator link(s); review `unchecked`)

### Probability and statistical mechanics (29 families, 105 manuscripts)

**399. [Random Walks on Critical FK–Ising Maps and Liouville Brownian Motion](https://github.com/openai/math/blob/main/preprints/Random-Walks-on-Critical-FK-Ising-Maps-and-Liouville-Brownian-Motion-October-5-2026/fk-ising-walk-limit.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 211) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 211 have [`lean/docs/211.md`](https://github.com/openai/math/blob/main/lean/docs/211.md))

**400. [Spectral convergence for critical FK–Ising planar maps](https://github.com/openai/math/blob/main/preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/spectral-convergence-critical-fk-ising-planar-maps.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 211) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 211 have [`lean/docs/211.md`](https://github.com/openai/math/blob/main/lean/docs/211.md))

**401. [A Linear Clock for Random Walk on Tree-Weighted Planar Maps](https://github.com/openai/math/blob/main/preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/linear-clock-random-walk-tree-weighted-planar-maps.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 211) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 211 have [`lean/docs/211.md`](https://github.com/openai/math/blob/main/lean/docs/211.md))

**402. [Canonical conformal limits of subcritical FK planar maps](https://github.com/openai/math/blob/main/preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 211) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 211 have [`lean/docs/211.md`](https://github.com/openai/math/blob/main/lean/docs/211.md))

**403. [The critical Liouville quantum sphere and geometric limits of FK maps at q=4](https://github.com/openai/math/blob/main/preprints/The-critical-Liouville-quantum-sphere-and-geometric-limits-of-FK-maps-at-q-equals-4-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 211) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 211 have [`lean/docs/211.md`](https://github.com/openai/math/blob/main/lean/docs/211.md))

**404. [Metric-measure limits of subcritical FK and spanning-tree planar maps](https://github.com/openai/math/blob/main/preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 211) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 211 have [`lean/docs/211.md`](https://github.com/openai/math/blob/main/lean/docs/211.md))

**405. [Brownian continuum random tree limits of finite Fortuin–Kasteleyn maps above four](https://github.com/openai/math/blob/main/preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 211) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/211.md`](https://github.com/openai/math/blob/main/lean/docs/211.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**406. [No bigeodesics in planar first-passage percolation](https://github.com/openai/math/blob/main/preprints/No-bigeodesics-in-planar-first-passage-percolation-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 212) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 212 have [`lean/docs/212.md`](https://github.com/openai/math/blob/main/lean/docs/212.md))

**407. [Strict convexity and differentiability of the planar exponential first-passage limit shape](https://github.com/openai/math/blob/main/preprints/Strict-convexity-and-differentiability-of-the-planar-exponential-first-passage-limit-shape-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 212) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/212.md`](https://github.com/openai/math/blob/main/lean/docs/212.md), 2 Comparator link(s); review `unchecked`)

**408. [Critical bond and site percolation on the cubic lattice](https://github.com/openai/math/blob/main/preprints/Critical-bond-and-site-percolation-on-the-cubic-lattice-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 213) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/213.md`](https://github.com/openai/math/blob/main/lean/docs/213.md), 2 Comparator link(s); review `unchecked`)

**409. [No percolation at criticality on quasi-transitive graphs](https://github.com/openai/math/blob/main/preprints/No-percolation-at-criticality-on-quasi-transitive-graphs-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 213) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/213.md`](https://github.com/openai/math/blob/main/lean/docs/213.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**410. [Nonuniqueness of percolation on nonamenable quasi-transitive graphs](https://github.com/openai/math/blob/main/preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 214) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/214.md`](https://github.com/openai/math/blob/main/lean/docs/214.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**411. [The canonical massive continuum limit of the two-dimensional O(3) model](https://github.com/openai/math/blob/main/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf)**
- **Date:** October 4, 2026 | **Field:** Probability and statistical mechanics (Family 215) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 215 have [`lean/docs/215.md`](https://github.com/openai/math/blob/main/lean/docs/215.md))

**412. [An Isolated Particle Pole for the Two-Dimensional O(3) Spin Field](https://github.com/openai/math/blob/main/preprints/An-Isolated-Particle-Pole-for-the-Two-Dimensional-O3-Spin-Field-October-4-2026/o3-particle-pole.pdf)**
- **Date:** October 4, 2026 | **Field:** Probability and statistical mechanics (Family 215) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 215 have [`lean/docs/215.md`](https://github.com/openai/math/blob/main/lean/docs/215.md))

**413. [Exact mass asymptotics for the two-dimensional O(4) lattice model](https://github.com/openai/math/blob/main/preprints/Exact-mass-asymptotics-for-the-two-dimensional-O4-lattice-model-October-5-2026/exact-mass-o4.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 215) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 215 have [`lean/docs/215.md`](https://github.com/openai/math/blob/main/lean/docs/215.md))

**414. [Sharp mass bounds for the two-dimensional O(4) model](https://github.com/openai/math/blob/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 215) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 215 have [`lean/docs/215.md`](https://github.com/openai/math/blob/main/lean/docs/215.md))

**415. [Exponential decay in two-dimensional classical O(n) models](https://github.com/openai/math/blob/main/preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 215) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/215.md`](https://github.com/openai/math/blob/main/lean/docs/215.md), 1 Comparator link(s); review `unchecked`)

**416. [The critical logarithmic correction for the planar XY model](https://github.com/openai/math/blob/main/preprints/The-critical-logarithmic-correction-for-the-planar-XY-model-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 216) | **Formally verified:** No (unformalized)

**417. [Critical Center Magnetization in the Planar XY Model](https://github.com/openai/math/blob/main/preprints/Critical-Center-Magnetization-in-the-Planar-XY-Model-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 216) | **Formally verified:** No (unformalized)

**418. [The Critical Spin Field of the Planar XY Model](https://github.com/openai/math/blob/main/preprints/The-Critical-Spin-Field-of-the-Planar-XY-Model-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 216) | **Formally verified:** No (unformalized)

**419. [Essential Singularity of the Correlation Length in the Planar XY Model](https://github.com/openai/math/blob/main/preprints/Essential-Singularity-of-the-Correlation-Length-in-the-Planar-XY-Model-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 216) | **Formally verified:** No (unformalized)

**420. [The critical correlation exponent of the planar XY model](https://github.com/openai/math/blob/main/preprints/The-critical-correlation-exponent-of-the-planar-XY-model-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 216) | **Formally verified:** No (unformalized)

**421. [BKT universality for height and planar spin fields](https://github.com/openai/math/blob/main/preprints/BKT-universality-for-height-and-planar-spin-fields-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 216) | **Formally verified:** No (unformalized)

**422. [The low-temperature Sherrington–Kirkpatrick free-energy limiting law](https://github.com/openai/math/blob/main/preprints/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 217) | **Formally verified:** No (unformalized)

**423. [The low-temperature Sherrington–Kirkpatrick fluctuation scale](https://github.com/openai/math/blob/main/preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 217) | **Formally verified:** No (unformalized)

**424. [Quenched SLE₃ limits for general weak random-bond Ising models](https://github.com/openai/math/blob/main/preprints/Quenched-SLE3-limits-for-general-weak-random-bond-Ising-models-October-5-2026/general-weak-random-bond-ising.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 218) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 218 have [`lean/docs/218.md`](https://github.com/openai/math/blob/main/lean/docs/218.md))

**425. [Quenched SLE₃ Universality for the Weak Random-Bond Ising Model](https://github.com/openai/math/blob/main/preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/quenched-sle3-weak-random-bond-ising.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 218) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 218 have [`lean/docs/218.md`](https://github.com/openai/math/blob/main/lean/docs/218.md))

**426. [Logarithmic Relative Fluctuations in the Weakly Disordered Planar Ising Model](https://github.com/openai/math/blob/main/preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/critical-relative-second-moment-weak-random-bond-ising.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 218) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 218 have [`lean/docs/218.md`](https://github.com/openai/math/blob/main/lean/docs/218.md))

**427. [Conformal universality of bulk Ising correlations under weak interactions](https://github.com/openai/math/blob/main/preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 218) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 218 have [`lean/docs/218.md`](https://github.com/openai/math/blob/main/lean/docs/218.md))

**428. [SLE3 universality for weak finite-range Ising interactions](https://github.com/openai/math/blob/main/preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 218) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 218 have [`lean/docs/218.md`](https://github.com/openai/math/blob/main/lean/docs/218.md))

**429. [Buffered comparison and stopping-band resolution in critical Ising](https://github.com/openai/math/blob/main/preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 218) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/218.md`](https://github.com/openai/math/blob/main/lean/docs/218.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**430. [Fixed-energy universality for weak Anderson disorder on random regular graphs](https://github.com/openai/math/blob/main/preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/fixed-energy-universality-weak-anderson-disorder-random-regular-graphs.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 219) | **Formally verified:** No (unformalized)

**431. [GOE bulk universality for fixed-degree random regular graphs](https://github.com/openai/math/blob/main/preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 219) | **Formally verified:** No (unformalized)

**432. [A directional zero–one law for finite-range-dependent random environments](https://github.com/openai/math/blob/main/preprints/A-directional-zero-one-law-for-finite-range-dependent-random-environments-October-5-2026/directional-zero-one-finite-range.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 220) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 220 have [`lean/docs/220.md`](https://github.com/openai/math/blob/main/lean/docs/220.md))

**433. [A directional zero–one law under strict ellipticity](https://github.com/openai/math/blob/main/preprints/A-directional-zero-one-law-under-strict-ellipticity-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 220) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/220.md`](https://github.com/openai/math/blob/main/lean/docs/220.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**434. [Directional transience implies ballisticity](https://github.com/openai/math/blob/main/preprints/Directional-transience-implies-ballisticity-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 220) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/220.md`](https://github.com/openai/math/blob/main/lean/docs/220.md), 3 Comparator link(s); review `unchecked`)

**435. [The Mézard–Parisi formula for diluted spin glasses](https://github.com/openai/math/blob/main/preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 221) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/221.md`](https://github.com/openai/math/blob/main/lean/docs/221.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**436. [The free energy of the Ising random perceptron](https://github.com/openai/math/blob/main/preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/The-free-energy-of-the-Ising-random-perceptron-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 222) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/222.md`](https://github.com/openai/math/blob/main/lean/docs/222.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**437. [Microscopic jamming in the negative spherical perceptron](https://github.com/openai/math/blob/main/preprints/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 222) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 222 have [`lean/docs/222.md`](https://github.com/openai/math/blob/main/lean/docs/222.md))

**438. [The spherical perceptron with bi-orthogonally invariant disorder](https://github.com/openai/math/blob/main/preprints/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 222) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 222 have [`lean/docs/222.md`](https://github.com/openai/math/blob/main/lean/docs/222.md))

**439. [The free energy of the spherical random perceptron](https://github.com/openai/math/blob/main/preprints/The-free-energy-of-the-spherical-random-perceptron-September-24-2026/The-free-energy-of-the-spherical-random-perceptron-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 222) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/222.md`](https://github.com/openai/math/blob/main/lean/docs/222.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**440. [Square-lattice FK interfaces and nested loops for 1 <= q < 4](https://github.com/openai/math/blob/main/preprints/Square-lattice-FK-interfaces-and-nested-loops-for-1-leq-q-lt-4-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 223) | **Formally verified:** No (unformalized)

**441. [Self-dual random-cluster interfaces below one](https://github.com/openai/math/blob/main/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 223) | **Formally verified:** No (unformalized)

**442. [Quenched SLE Universality for Weakly Disordered FK–Ising Interfaces](https://github.com/openai/math/blob/main/preprints/Quenched-SLE-Universality-for-Weakly-Disordered-FK-Ising-Interfaces-October-5-2026/quenched-fk-ising.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 223) | **Formally verified:** No (unformalized)

**443. [Thermal FK–Ising interfaces and massive SLE](https://github.com/openai/math/blob/main/preprints/Thermal-FK-Ising-interfaces-and-massive-SLE-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 223) | **Formally verified:** No (unformalized)

**444. [Natural Occupation Measures for Critical Square-Lattice FK Interfaces](https://github.com/openai/math/blob/main/preprints/Natural-Occupation-Measures-for-Critical-Square-Lattice-FK-Interfaces-October-5-2026/natural-occupation-measures-critical-square-lattice-fk-interfaces.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 223) | **Formally verified:** No (unformalized)

**445. [Conformal Limits of Critical Square-Lattice Random-Cluster Interfaces](https://github.com/openai/math/blob/main/preprints/Conformal-Limits-of-Critical-Square-Lattice-Random-Cluster-Interfaces-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 223) | **Formally verified:** No (unformalized)

**446. [From critical crossings to quenched near-critical universality in Voronoi percolation](https://github.com/openai/math/blob/main/preprints/From-critical-crossings-to-quenched-near-critical-universality-in-Voronoi-percolation-October-5-2026/critical-crossings-quenched-near-critical-universality-voronoi-percolation.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 224) | **Formally verified:** No (unformalized)

**447. [A Pivotal Amplitude for Voronoi Percolation from Cardy's Formula](https://github.com/openai/math/blob/main/preprints/A-Pivotal-Amplitude-for-Voronoi-Percolation-from-Cardys-Formula-October-5-2026/voronoi-pivotal-amplitude.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 224) | **Formally verified:** No (unformalized)

**448. [Cardy’s formula for critical Poisson–Voronoi percolation](https://github.com/openai/math/blob/main/preprints/Cardys-formula-for-critical-Poisson-Voronoi-percolation-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 224) | **Formally verified:** No (unformalized)

**449. [The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1/arcsin(c/2)](https://github.com/openai/math/blob/main/preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 225) | **Formally verified:** No (unformalized)

**450. [The curve scaling limit of half-plane double dimers](https://github.com/openai/math/blob/main/preprints/The-curve-scaling-limit-of-half-plane-double-dimers-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Probability and statistical mechanics (Family 226) | **Formally verified:** No (unformalized)

**451. [Universality of critical quench autocorrelations in the Sherrington–Kirkpatrick model](https://github.com/openai/math/blob/main/preprints/Universality-of-critical-quench-autocorrelations-in-the-Sherrington-Kirkpatrick-model-October-5-2026/main.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 227) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 227 have [`lean/docs/227.md`](https://github.com/openai/math/blob/main/lean/docs/227.md))

**452. [Functional universality of critical SK autocorrelations](https://github.com/openai/math/blob/main/preprints/Functional-universality-of-critical-SK-autocorrelations-October-5-2026/critical-sk-autocorrelations.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 227) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 227 have [`lean/docs/227.md`](https://github.com/openai/math/blob/main/lean/docs/227.md))

**453. [A spectral gap throughout the high-temperature Sherrington–Kirkpatrick phase](https://github.com/openai/math/blob/main/preprints/A-spectral-gap-throughout-the-high-temperature-Sherrington-Kirkpatrick-phase-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 227) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/227.md`](https://github.com/openai/math/blob/main/lean/docs/227.md), 5 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**454. [Cutoff throughout the high-temperature Sherrington–Kirkpatrick phase](https://github.com/openai/math/blob/main/preprints/Cutoff-throughout-the-high-temperature-Sherrington-Kirkpatrick-phase-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 227) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/227.md`](https://github.com/openai/math/blob/main/lean/docs/227.md), 5 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**455. [Critical slowing down in the Sherrington–Kirkpatrick model](https://github.com/openai/math/blob/main/preprints/Critical-slowing-down-in-the-Sherrington-Kirkpatrick-model-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 227) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/227.md`](https://github.com/openai/math/blob/main/lean/docs/227.md), 5 Comparator link(s); review `unchecked`)

**456. [Stretched-exponential barriers for typical SK initial states](https://github.com/openai/math/blob/main/preprints/Stretched-exponential-barriers-for-typical-SK-initial-states-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 227) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/227.md`](https://github.com/openai/math/blob/main/lean/docs/227.md), 5 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**457. [A typical-start upper bound for low-temperature SK Glauber dynamics](https://github.com/openai/math/blob/main/preprints/A-typical-start-upper-bound-for-low-temperature-SK-Glauber-dynamics-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 227) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 227 have [`lean/docs/227.md`](https://github.com/openai/math/blob/main/lean/docs/227.md))

**458. [Critical mixing in the Sherrington–Kirkpatrick model](https://github.com/openai/math/blob/main/preprints/Critical-mixing-in-the-Sherrington-Kirkpatrick-model-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Probability and statistical mechanics (Family 227) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 227 have [`lean/docs/227.md`](https://github.com/openai/math/blob/main/lean/docs/227.md))

**459. [A continuum temperature singularity for a radial pair potential](https://github.com/openai/math/blob/main/preprints/A-continuum-temperature-singularity-for-a-radial-pair-potential-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 228) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/228.md`](https://github.com/openai/math/blob/main/lean/docs/228.md), 3 Comparator link(s); review `unchecked`)

**460. [A radial continuum phase transition with algebraic decay](https://github.com/openai/math/blob/main/preprints/A-radial-continuum-phase-transition-with-algebraic-decay-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Probability and statistical mechanics (Family 228) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/228.md`](https://github.com/openai/math/blob/main/lean/docs/228.md), 3 Comparator link(s); review `unchecked`)

**461. [The Reconstruction Threshold for the Ferromagnetic Four-State Potts Model](https://github.com/openai/math/blob/main/preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/four-state-potts.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 229) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 229 have [`lean/docs/229.md`](https://github.com/openai/math/blob/main/lean/docs/229.md))

**462. [A Capacity Criterion for Four-State Potts Reconstruction on Trees](https://github.com/openai/math/blob/main/preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/four-state-capacity.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 229) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 229 have [`lean/docs/229.md`](https://github.com/openai/math/blob/main/lean/docs/229.md))

**463. [The exact reconstruction threshold for the three-state symmetric channel](https://github.com/openai/math/blob/main/preprints/The-exact-reconstruction-threshold-for-the-three-state-symmetric-channel-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Probability and statistical mechanics (Family 229) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/229.md`](https://github.com/openai/math/blob/main/lean/docs/229.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**464. [An exact Hausdorff gauge for SLE](https://github.com/openai/math/blob/main/preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/An-exact-Hausdorff-gauge-for-SLE-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Probability and statistical mechanics (Family 230) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/230.md`](https://github.com/openai/math/blob/main/lean/docs/230.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**465. [An explicit exact Hausdorff gauge for SLE](https://github.com/openai/math/blob/main/preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 230) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/230.md`](https://github.com/openai/math/blob/main/lean/docs/230.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**466. [The free uniform spanning forest is a factor of IID](https://github.com/openai/math/blob/main/preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Probability and statistical mechanics (Family 231) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/231.md`](https://github.com/openai/math/blob/main/lean/docs/231.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**467. [Gaussian free-field limits of weighted integer Lipschitz heights](https://github.com/openai/math/blob/main/preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Probability and statistical mechanics (Family 232) | **Formally verified:** No (unformalized)

**468. [The Gaussian free field limit of integer Lipschitz heights with two-arc boundary data](https://github.com/openai/math/blob/main/preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Probability and statistical mechanics (Family 232) | **Formally verified:** No (unformalized)

**469. [Uniform real Lipschitz surfaces on the triangular lattice](https://github.com/openai/math/blob/main/preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Probability and statistical mechanics (Family 232) | **Formally verified:** No (unformalized)

**470. [The joint scaling limit of critical Ashkin-Teller currents](https://github.com/openai/math/blob/main/preprints/The-joint-scaling-limit-of-critical-Ashkin-Teller-currents-October-6-2026/main.pdf)**
- **Date:** October 6, 2026 | **Field:** Probability and statistical mechanics (Family 233) | **Formally verified:** No (unformalized)

**471. [All-temperature pressure for orthogonally invariant Ising spin glasses](https://github.com/openai/math/blob/main/preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Probability and statistical mechanics (Family 234) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/234.md`](https://github.com/openai/math/blob/main/lean/docs/234.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**472. [A Limiting Satisfiability Threshold for Every Fixed Clause Size](https://github.com/openai/math/blob/main/preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/article.pdf)**
- **Date:** September 25, 2026 | **Field:** Probability and statistical mechanics (Family 235) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/235.md`](https://github.com/openai/math/blob/main/lean/docs/235.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**473. [Linear Variance of the Random 3-SAT Hitting Time](https://github.com/openai/math/blob/main/preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/linear-variance-of-the-random-3-sat-hitting-time.pdf)**
- **Date:** October 5, 2026 | **Field:** Probability and statistical mechanics (Family 235) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 235 have [`lean/docs/235.md`](https://github.com/openai/math/blob/main/lean/docs/235.md))

**474. [Variance of the Random k-SAT Hitting Time](https://github.com/openai/math/blob/main/preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/article.pdf)**
- **Date:** September 27, 2026 | **Field:** Probability and statistical mechanics (Family 235) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/235.md`](https://github.com/openai/math/blob/main/lean/docs/235.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**475. [Computing the Random 3-SAT Threshold](https://github.com/openai/math/blob/main/preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/article.pdf)**
- **Date:** September 27, 2026 | **Field:** Probability and statistical mechanics (Family 235) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/235.md`](https://github.com/openai/math/blob/main/lean/docs/235.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**476. [The sharp factor-of-IID threshold for the free Ising model on regular trees](https://github.com/openai/math/blob/main/preprints/The-sharp-factor-of-IID-threshold-for-the-free-Ising-model-on-regular-trees-September-26-2026/article.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 236) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/236.md`](https://github.com/openai/math/blob/main/lean/docs/236.md), 1 Comparator link(s); review `unchecked`)

**477. [Radial transfer estimates and polygon length laws for honeycomb walks](https://github.com/openai/math/blob/main/preprints/Radial-transfer-estimates-and-polygon-length-laws-for-honeycomb-walks-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 237 have [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md))

**478. [Critical honeycomb chords with prescribed boundary endpoints](https://github.com/openai/math/blob/main/preprints/Critical-honeycomb-chords-with-prescribed-boundary-endpoints-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md), 4 Comparator link(s); review `unchecked`)

**479. [Cylinder loop weights and planar nesting](https://github.com/openai/math/blob/main/preprints/Cylinder-loop-weights-and-planar-nesting-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 237 have [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md))

**480. [Mass and covering exponents for fixed-length honeycomb walks](https://github.com/openai/math/blob/main/preprints/Mass-and-covering-exponents-for-fixed-length-honeycomb-walks-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 237 have [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md))

**481. [Signed cylinder propagation and marked polygons on the honeycomb lattice](https://github.com/openai/math/blob/main/preprints/Signed-cylinder-propagation-and-marked-polygons-on-the-honeycomb-lattice-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 237 have [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md))

**482. [Cylinder amplitudes and logarithmic bridge-length windows on the honeycomb lattice](https://github.com/openai/math/blob/main/preprints/Cylinder-amplitudes-and-logarithmic-bridge-length-windows-on-the-honeycomb-lattice-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 237 have [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md))

**483. [Marked polygon correlations and one-arc bounds](https://github.com/openai/math/blob/main/preprints/Marked-polygon-correlations-and-one-arc-bounds-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 237 have [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md))

**484. [Disk transfer representations and confined bridge mass](https://github.com/openai/math/blob/main/preprints/Disk-transfer-representations-and-confined-bridge-mass-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 237 have [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md))

**485. [Polynomial vacuum representations and bridge mass for honeycomb walks](https://github.com/openai/math/blob/main/preprints/Polynomial-vacuum-representations-and-bridge-mass-for-honeycomb-walks-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**486. [Renewal and changes of law for critical honeycomb walks](https://github.com/openai/math/blob/main/preprints/Renewal-and-changes-of-law-for-critical-honeycomb-walks-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**487. [Critical strip-crossing mass on the honeycomb lattice](https://github.com/openai/math/blob/main/preprints/Critical-strip-crossing-mass-on-the-honeycomb-lattice-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**488. [Uniform marked-polygon estimates and sharp finite bridge moments](https://github.com/openai/math/blob/main/preprints/Uniform-marked-polygon-estimates-and-sharp-finite-bridge-moments-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 237 have [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md))

**489. [Cap-selected amplitudes and triangle chords for honeycomb walks](https://github.com/openai/math/blob/main/preprints/Cap-selected-amplitudes-and-triangle-chords-for-honeycomb-walks-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 237) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 237 have [`lean/docs/237.md`](https://github.com/openai/math/blob/main/lean/docs/237.md))

**490. [Optimal-order mixing of the Thorp shuffle](https://github.com/openai/math/blob/main/preprints/Optimal-order-mixing-of-the-Thorp-shuffle-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**491. [Random coordinate frames and partial permutation laws](https://github.com/openai/math/blob/main/preprints/Random-coordinate-frames-and-partial-permutation-laws-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 238 have [`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md))

**492. [From partial permutation information to Fourier bounds](https://github.com/openai/math/blob/main/preprints/From-partial-permutation-information-to-Fourier-bounds-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**493. [Conditional information under deterministic coordinate sweeps](https://github.com/openai/math/blob/main/preprints/Conditional-information-under-deterministic-coordinate-sweeps-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 238 have [`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md))

**494. [Conditional permutations in a revealed switching environment](https://github.com/openai/math/blob/main/preprints/Conditional-permutations-in-a-revealed-switching-environment-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**495. [Routing densities and representation contraction for Thorp sweeps](https://github.com/openai/math/blob/main/preprints/Routing-densities-and-representation-contraction-for-Thorp-sweeps-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); review `unchecked`)

**496. [Row–column symmetry and contraction of coordinate sweeps](https://github.com/openai/math/blob/main/preprints/Row-column-symmetry-and-contraction-of-coordinate-sweeps-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**497. [Random-subspace tests and trace smoothing for coordinate sweeps](https://github.com/openai/math/blob/main/preprints/Random-subspace-tests-and-trace-smoothing-for-coordinate-sweeps-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**498. [Compatibility entropy and the spectrum of a Thorp sweep](https://github.com/openai/math/blob/main/preprints/Compatibility-entropy-and-the-spectrum-of-a-Thorp-sweep-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); review `unchecked`)

**499. [Signed tensor densities and diagram budgets for the Thorp shuffle](https://github.com/openai/math/blob/main/preprints/Signed-tensor-densities-and-diagram-budgets-for-coordinate-sweeps-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**500. [Conditional coordinate sweeps and analytic transfer](https://github.com/openai/math/blob/main/preprints/Conditional-coordinate-sweeps-and-analytic-transfer-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); review `unchecked`)

**501. [A strict four-row permanent inequality and permutation moments](https://github.com/openai/math/blob/main/preprints/A-strict-four-row-permanent-inequality-and-permutation-moments-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Probability and statistical mechanics (Family 238) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/238.md`](https://github.com/openai/math/blob/main/lean/docs/238.md), 13 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**502. [The sharp exponential rate of singularity for symmetric Bernoulli matrices](https://github.com/openai/math/blob/main/preprints/The-sharp-exponential-rate-of-singularity-for-symmetric-Bernoulli-matrices-October-3-2026/symmetric-bernoulli-singularity.pdf)**
- **Date:** October 3, 2026 | **Field:** Probability and statistical mechanics (Family 239) | **Formally verified:** No (unformalized)

**503. [The sharp singularity rate for biased symmetric sign matrices](https://github.com/openai/math/blob/main/preprints/The-sharp-singularity-rate-for-biased-symmetric-sign-matrices-October-4-2026/biased-symmetric-sign-singularity.pdf)**
- **Date:** October 4, 2026 | **Field:** Probability and statistical mechanics (Family 239) | **Formally verified:** No (unformalized)

### Mathematical logic (6 families, 8 manuscripts)

**504. [A CH obstruction to a prescribed categoricity threshold](https://github.com/openai/math/blob/main/preprints/A-CH-Obstruction-to-a-Prescribed-Categoricity-Threshold-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical logic (Family 240) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/240.md`](https://github.com/openai/math/blob/main/lean/docs/240.md), 1 Comparator link(s); review `unchecked`)

**505. [Eventual categoricity for abstract elementary classes](https://github.com/openai/math/blob/main/preprints/Eventual-Categoricity-for-Abstract-Elementary-Classes-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical logic (Family 240) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 240 have [`lean/docs/240.md`](https://github.com/openai/math/blob/main/lean/docs/240.md))

**506. [Rigidity of the Turing degrees](https://github.com/openai/math/blob/main/preprints/Rigidity-of-the-Turing-degrees-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical logic (Family 241) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/241.md`](https://github.com/openai/math/blob/main/lean/docs/241.md), 1 Comparator link(s); review `unchecked`)

**507. [Single-fold Diophantine representations](https://github.com/openai/math/blob/main/preprints/Single-fold-Diophantine-representations-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical logic (Family 242) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/242.md`](https://github.com/openai/math/blob/main/lean/docs/242.md), 1 Comparator link(s); review `unchecked`)

**508. [Choiceless polynomial time with counting does not capture polynomial time](https://github.com/openai/math/blob/main/preprints/Choiceless-polynomial-time-with-counting-does-not-capture-polynomial-time-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Mathematical logic (Family 243) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/243.md`](https://github.com/openai/math/blob/main/lean/docs/243.md), 2 Comparator link(s); review `unchecked`)

**509. [Witnessed symmetric choice is strictly stronger than choiceless polynomial time with counting](https://github.com/openai/math/blob/main/preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical logic (Family 243) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/243.md`](https://github.com/openai/math/blob/main/lean/docs/243.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**510. [The Partition Principle does not imply Choice](https://github.com/openai/math/blob/main/preprints/The-Partition-Principle-does-not-imply-Choice-September-24-2026/partition-principle-without-choice.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical logic (Family 244) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/244.md`](https://github.com/openai/math/blob/main/lean/docs/244.md), 2 Comparator link(s); review `unchecked`)

**511. [Weak and strong normalization in pure type systems](https://github.com/openai/math/blob/main/preprints/Weak-and-strong-normalization-in-pure-type-systems-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Mathematical logic (Family 245) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/245.md`](https://github.com/openai/math/blob/main/lean/docs/245.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

### Group theory (14 families, 22 manuscripts)

**512. [A Modulus Proof of Cannon’s Conjecture](https://github.com/openai/math/blob/main/preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 246) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/246.md`](https://github.com/openai/math/blob/main/lean/docs/246.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**513. [An infinite finitely presented residually finite 2-group](https://github.com/openai/math/blob/main/preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/residually-finite-torsion.pdf)**
- **Date:** October 5, 2026 | **Field:** Group theory (Family 247) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 247 have [`lean/docs/247.md`](https://github.com/openai/math/blob/main/lean/docs/247.md))

**514. [An infinite finitely presented periodic group](https://github.com/openai/math/blob/main/preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 247) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/247.md`](https://github.com/openai/math/blob/main/lean/docs/247.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**515. [Thompson's group F is nonamenable](https://github.com/openai/math/blob/main/preprints/Thompsons-group-F-is-nonamenable-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 248) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/248.md`](https://github.com/openai/math/blob/main/lean/docs/248.md), 1 Comparator link(s); review `unchecked`)

**516. [A finitely generated counterexample to the Eilenberg–Ganea conjecture](https://github.com/openai/math/blob/main/preprints/A-finitely-generated-counterexample-to-the-Eilenberg-Ganea-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 249) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/249.md`](https://github.com/openai/math/blob/main/lean/docs/249.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**517. [Finite algebraic envelopes and the Boone–Higman conjecture](https://github.com/openai/math/blob/main/preprints/Finite-algebraic-envelopes-and-the-Boone-Higman-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 250) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/250.md`](https://github.com/openai/math/blob/main/lean/docs/250.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**518. [Simple F∞ overgroups of groups with decidable word problem](https://github.com/openai/math/blob/main/preprints/Simple-F-infinity-overgroups-of-groups-with-decidable-word-problem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 250) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/250.md`](https://github.com/openai/math/blob/main/lean/docs/250.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**519. [A universal group of type F∞](https://github.com/openai/math/blob/main/preprints/A-universal-group-of-type-F-infinity-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 250) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/250.md`](https://github.com/openai/math/blob/main/lean/docs/250.md), 3 Comparator link(s); review `unchecked`)

**520. [Unitarizability implies amenability for discrete groups](https://github.com/openai/math/blob/main/preprints/Unitarizability-Implies-Amenability-for-Countable-Groups-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 251) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/251.md`](https://github.com/openai/math/blob/main/lean/docs/251.md), 2 Comparator link(s); review `unchecked`)

**521. [Strong Ulam Stability Characterizes Amenability](https://github.com/openai/math/blob/main/preprints/Strong-Ulam-Stability-Characterizes-Amenability-October-5-2026/strong-ulam-stability.pdf)**
- **Date:** October 5, 2026 | **Field:** Group theory (Family 251) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 251 have [`lean/docs/251.md`](https://github.com/openai/math/blob/main/lean/docs/251.md))

**522. [A torsion-free hyperbolic group that is not residually finite](https://github.com/openai/math/blob/main/preprints/a-torsion-free-hyperbolic-group-that-is-not-residually-finite-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 252) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/252.md`](https://github.com/openai/math/blob/main/lean/docs/252.md), 1 Comparator link(s); review `unchecked`)

**523. [An infinite finitely presented simple amenable group](https://github.com/openai/math/blob/main/preprints/An-Infinite-Finitely-Presented-Simple-Amenable-Group-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 253) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/253.md`](https://github.com/openai/math/blob/main/lean/docs/253.md), 1 Comparator link(s); review `unchecked`)

**524. [Harmonic heights and the Artin K(pi,1) conjecture](https://github.com/openai/math/blob/main/preprints/Harmonic-heights-and-the-Artin-K-pi-1-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 254) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/254.md`](https://github.com/openai/math/blob/main/lean/docs/254.md), 3 Comparator link(s); review `unchecked`)

**525. [An Artin group with no geometric CAT(0) action](https://github.com/openai/math/blob/main/preprints/An-Artin-group-with-no-geometric-CAT-0-action-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 254) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/254.md`](https://github.com/openai/math/blob/main/lean/docs/254.md), 3 Comparator link(s); review `unchecked`)

**526. [Parabolic intersections in Artin groups](https://github.com/openai/math/blob/main/preprints/Parabolic-intersections-in-Artin-groups-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Group theory (Family 254) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/254.md`](https://github.com/openai/math/blob/main/lean/docs/254.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**527. [Quasi-isometric recognition of virtually polycyclic groups](https://github.com/openai/math/blob/main/preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Group theory (Family 255) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/255.md`](https://github.com/openai/math/blob/main/lean/docs/255.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**528. [Nonsingular systems of equations over arbitrary groups](https://github.com/openai/math/blob/main/preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/nonsingular-systems-over-arbitrary-groups.pdf)**
- **Date:** October 5, 2026 | **Field:** Group theory (Family 256) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 256 have [`lean/docs/256.md`](https://github.com/openai/math/blob/main/lean/docs/256.md))

**529. [The Kervaire theorem for groups](https://github.com/openai/math/blob/main/preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/The-Kervaire-Theorem-for-Groups-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Group theory (Family 256) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/256.md`](https://github.com/openai/math/blob/main/lean/docs/256.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**530. [A hyperbolic group with no geometric CAT(0) action](https://github.com/openai/math/blob/main/preprints/A-hyperbolic-group-with-no-geometric-CAT0-action-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Group theory (Family 257) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/257.md`](https://github.com/openai/math/blob/main/lean/docs/257.md), 1 Comparator link(s); review `unchecked`)

**531. [Baumslag-Solitar-free one-relator groups are hyperbolic](https://github.com/openai/math/blob/main/preprints/Baumslag-Solitar-free-one-relator-groups-are-hyperbolic-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Group theory (Family 258) | **Formally verified:** No (unformalized)

**532. [Virtual compact specialness of hyperbolic one-relator groups](https://github.com/openai/math/blob/main/preprints/Virtual-compact-specialness-of-hyperbolic-one-relator-groups-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Group theory (Family 258) | **Formally verified:** No (unformalized)

**533. [A group without fixed price](https://github.com/openai/math/blob/main/preprints/A-group-without-fixed-price-October-5-2026/unequal-costs-rank-100-amalgam.pdf)**
- **Date:** October 5, 2026 | **Field:** Group theory (Family 259) | **Formally verified:** No (unformalized)

### Mathematical physics (25 families, 59 manuscripts)

**534. [The spacetime Penrose inequality with charge and original-data rigidity](https://github.com/openai/math/blob/main/preprints/The-spacetime-Penrose-inequality-with-charge-and-original-data-rigidity-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**535. [A Charged Reduction of the Spacetime Penrose Inequality in Spatial Dimensions at Least Four](https://github.com/openai/math/blob/main/preprints/A-Charged-Reduction-of-the-Spacetime-Penrose-Inequality-in-Spatial-Dimensions-at-Least-Four-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**536. [Spacetime Penrose inequalities: enclosing area, charge, and rigidity](https://github.com/openai/math/blob/main/preprints/Spacetime-Penrose-inequalities-enclosing-area-charge-and-rigidity-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**537. [The Kerr–Newman Penrose Inequality for Axisymmetric Electrovacuum Exteriors](https://github.com/openai/math/blob/main/preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**538. [Electromagnetic tails and the Kerr–Newman Penrose inequality](https://github.com/openai/math/blob/main/preprints/Electromagnetic-tails-and-the-Kerr-Newman-Penrose-inequality-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**539. [The nonmaximal anti-de Sitter Penrose Inequality and original-data rigidity](https://github.com/openai/math/blob/main/preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**540. [The Penrose inequality for maximal asymptotically hyperbolic initial data](https://github.com/openai/math/blob/main/preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**541. [A local Penrose inequality for conformal perturbations of Schwarzschild–anti-de Sitter data](https://github.com/openai/math/blob/main/preprints/A-local-Penrose-inequality-for-conformal-perturbations-of-Schwarzschild-anti-de-Sitter-data-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**542. [The spacetime Penrose inequality and enclosing area](https://github.com/openai/math/blob/main/preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**543. [Conformal flow and the Riemannian Penrose inequality with minimizing frontiers](https://github.com/openai/math/blob/main/preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**544. [Equality and rigidity in the spacetime Penrose inequality](https://github.com/openai/math/blob/main/preprints/Equality-and-rigidity-in-the-spacetime-Penrose-inequality-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**545. [Boundary graph deformations for the spacetime Penrose inequality](https://github.com/openai/math/blob/main/preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 260 have [`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md))

**546. [Area-controlled end replacement and the Bondi Penrose inequality in the CKS class](https://github.com/openai/math/blob/main/preprints/Area-controlled-end-replacement-and-the-Bondi-Penrose-inequality-in-the-CKS-class-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Mathematical physics (Family 260) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/260.md`](https://github.com/openai/math/blob/main/lean/docs/260.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**547. [Absolutely Continuous Spectrum for Weak-Disorder Anderson Models in Dimensions at Least Three](https://github.com/openai/math/blob/main/preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Mathematical physics (Family 261) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 261 have [`lean/docs/261.md`](https://github.com/openai/math/blob/main/lean/docs/261.md))

**548. [Pure-Point Spectrum for the Two-Dimensional Anderson Model at Every Positive Disorder](https://github.com/openai/math/blob/main/preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Mathematical physics (Family 261) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/261.md`](https://github.com/openai/math/blob/main/lean/docs/261.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**549. [Equality cases in the sharp one-dimensional matrix Lieb–Thirring inequality](https://github.com/openai/math/blob/main/preprints/Equality-cases-in-the-sharp-one-dimensional-matrix-Lieb-Thirring-inequality-October-5-2026/sharp-one-dimensional-lieb-thirring-inequalities-matrix-potentials.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 262) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 262 have [`lean/docs/262.md`](https://github.com/openai/math/blob/main/lean/docs/262.md))

**550. [Sharp one-dimensional Lieb–Thirring inequalities for matrix potentials](https://github.com/openai/math/blob/main/preprints/Sharp-one-dimensional-Lieb-Thirring-inequalities-for-matrix-potentials-October-5-2026/sharp-matrix-lieb-thirring.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 262) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 262 have [`lean/docs/262.md`](https://github.com/openai/math/blob/main/lean/docs/262.md))

**551. [Sharp one-dimensional Lieb–Thirring constants](https://github.com/openai/math/blob/main/preprints/Sharp-One-Dimensional-Lieb-Thirring-Constants-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Mathematical physics (Family 262) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/262.md`](https://github.com/openai/math/blob/main/lean/docs/262.md), 1 Comparator link(s); review `unchecked`)

**552. [Uniform excess charge for Coulomb molecules and the outer radius of neutral atoms](https://github.com/openai/math/blob/main/preprints/Uniform-excess-charge-for-Coulomb-molecules-and-the-outer-radius-of-neutral-atoms-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 263) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 263 have [`lean/docs/263.md`](https://github.com/openai/math/blob/main/lean/docs/263.md))

**553. [Generalized ionization energies for full Coulomb atoms](https://github.com/openai/math/blob/main/preprints/Generalized-ionization-energies-for-full-Coulomb-atoms-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 263) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/263.md`](https://github.com/openai/math/blob/main/lean/docs/263.md), 2 Comparator link(s); review `unchecked`)

**554. [Generalized outer-electron radii of neutral Coulomb atoms](https://github.com/openai/math/blob/main/preprints/Generalized-outer-electron-radii-of-neutral-Coulomb-atoms-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 263) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/263.md`](https://github.com/openai/math/blob/main/lean/docs/263.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**555. [Generic Future Inextendibility with Square-Integrable Connection Near a Fixed Kerr Spacetime](https://github.com/openai/math/blob/main/preprints/Generic-Future-Inextendibility-with-Square-Integrable-Connection-Near-a-Fixed-Kerr-Spacetime-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Mathematical physics (Family 264) | **Formally verified:** No (unformalized)

**556. [Generic C1 Future Inextendibility Near Rotating Subextremal Kerr Spacetimes](https://github.com/openai/math/blob/main/preprints/Generic-C1-Future-Inextendibility-Near-Rotating-Subextremal-Kerr-Spacetimes-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Mathematical physics (Family 264) | **Formally verified:** No (unformalized)

**557. [Quantitative Near-Kerr Evolution and Generic C2 Future Inextendibility](https://github.com/openai/math/blob/main/preprints/Quantitative-Near-Kerr-Evolution-and-Generic-C2-Future-Inextendibility-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Mathematical physics (Family 264) | **Formally verified:** No (unformalized)

**558. [A two-dimensional area law from a global spectral gap](https://github.com/openai/math/blob/main/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 265) | **Formally verified:** No (unformalized)

**559. [Polynomial PEPS approximation of gapped square-grid ground states](https://github.com/openai/math/blob/main/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 265) | **Formally verified:** No (unformalized)

**560. [The maximum number of mutually unbiased bases in dimension six](https://github.com/openai/math/blob/main/preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 266) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/266.md`](https://github.com/openai/math/blob/main/lean/docs/266.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**561. [Exact Fourier certificates for complex Hadamard matrices of order six](https://github.com/openai/math/blob/main/preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 266) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/266.md`](https://github.com/openai/math/blob/main/lean/docs/266.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**562. [Bose–Einstein condensation at positive temperature in the dilute hard-sphere gas](https://github.com/openai/math/blob/main/preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/positive-temperature-hard-spheres.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 267) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 267 have [`lean/docs/267.md`](https://github.com/openai/math/blob/main/lean/docs/267.md))

**563. [Quantum Depletion and Momentum Distribution in the Dilute Hard-Sphere Bose Gas](https://github.com/openai/math/blob/main/preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/Quantum-Depletion-in-the-Dilute-Hard-Sphere-Bose-Gas.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 267) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 267 have [`lean/docs/267.md`](https://github.com/openai/math/blob/main/lean/docs/267.md))

**564. [Quantum Depletion for Fixed Bounded Repulsive Potentials](https://github.com/openai/math/blob/main/preprints/Quantum-Depletion-for-Fixed-Bounded-Repulsive-Potentials-October-5-2026/fixed-repulsion-quantum-depletion.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 267) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 267 have [`lean/docs/267.md`](https://github.com/openai/math/blob/main/lean/docs/267.md))

**565. [A density-uniform condensate bound for dilute Bose gases](https://github.com/openai/math/blob/main/preprints/A-density-uniform-condensate-bound-for-dilute-Bose-gases-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Mathematical physics (Family 267) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 267 have [`lean/docs/267.md`](https://github.com/openai/math/blob/main/lean/docs/267.md))

**566. [Ground-state condensation in the dilute hard-sphere gas](https://github.com/openai/math/blob/main/preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 267) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/267.md`](https://github.com/openai/math/blob/main/lean/docs/267.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**567. [The periodic spin-one Haldane gap](https://github.com/openai/math/blob/main/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 268) | **Formally verified:** No (unformalized)

**568. [A boundary-field gap for the spin-one Heisenberg chain](https://github.com/openai/math/blob/main/preprints/A-boundary-field-gap-for-the-spin-one-Heisenberg-chain-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 268) | **Formally verified:** No (unformalized)

**569. [Uniform Stability of the Spherical Laughlin Gap](https://github.com/openai/math/blob/main/preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/uniform-stability-spherical-laughlin-gap.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 269) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/269.md`](https://github.com/openai/math/blob/main/lean/docs/269.md), 4 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**570. [A Fock-space inequality and the Laughlin spectral gap](https://github.com/openai/math/blob/main/preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 269) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/269.md`](https://github.com/openai/math/blob/main/lean/docs/269.md), 4 Comparator link(s); review `unchecked`)

**571. [The unique threshold bound state of the SU(N) BFSS model](https://github.com/openai/math/blob/main/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 270) | **Formally verified:** No (unformalized)

**572. [Positive eigenvalues of the relative SU(2) BFSS Hamiltonian](https://github.com/openai/math/blob/main/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 270) | **Formally verified:** No (unformalized)

**573. [Bloch's Law for Finite-Range Heisenberg Ferromagnets in Three Dimensions](https://github.com/openai/math/blob/main/preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/bloch-law-heisenberg.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 271) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 271 have [`lean/docs/271.md`](https://github.com/openai/math/blob/main/lean/docs/271.md))

**574. [The first lattice correction to Bloch's law](https://github.com/openai/math/blob/main/preprints/The-first-lattice-correction-to-Blochs-law-October-5-2026/first-lattice-correction-bloch-law.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 271) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 271 have [`lean/docs/271.md`](https://github.com/openai/math/blob/main/lean/docs/271.md))

**575. [The spherical magnetization law for the three-dimensional quantum Heisenberg ferromagnet](https://github.com/openai/math/blob/main/preprints/The-spherical-magnetization-law-for-the-three-dimensional-quantum-Heisenberg-ferromagnet-October-5-2026/spherical-magnetization.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 271) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 271 have [`lean/docs/271.md`](https://github.com/openai/math/blob/main/lean/docs/271.md))

**576. [Spontaneous magnetization in the quantum Heisenberg ferromagnet](https://github.com/openai/math/blob/main/preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 271) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/271.md`](https://github.com/openai/math/blob/main/lean/docs/271.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**577. [Entanglement with zero distillable secret key in local dimension ten](https://github.com/openai/math/blob/main/preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Mathematical physics (Family 272) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/272.md`](https://github.com/openai/math/blob/main/lean/docs/272.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**578. [The entropy photon-number inequality](https://github.com/openai/math/blob/main/preprints/The-entropy-photon-number-inequality-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 273) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/273.md`](https://github.com/openai/math/blob/main/lean/docs/273.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**579. [Product-projection localization and the QAC0 parity lower bound](https://github.com/openai/math/blob/main/preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 274) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/274.md`](https://github.com/openai/math/blob/main/lean/docs/274.md), 4 Comparator link(s); review `unchecked`)

**580. [Regular trajectories, pruning and quantum parity](https://github.com/openai/math/blob/main/preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 274) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/274.md`](https://github.com/openai/math/blob/main/lean/docs/274.md), 4 Comparator link(s); review `unchecked`)

**581. [Continuum Coulomb hardness with binary nuclear charges](https://github.com/openai/math/blob/main/preprints/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 275) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/275.md`](https://github.com/openai/math/blob/main/lean/docs/275.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**582. [QMA-hardness of continuum Coulomb energy with unit nuclear charges](https://github.com/openai/math/blob/main/preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 275) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/275.md`](https://github.com/openai/math/blob/main/lean/docs/275.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**583. [Classical capacity and entropy inequalities for generalized amplitude damping](https://github.com/openai/math/blob/main/preprints/Classical-capacity-and-entropy-inequalities-for-generalized-amplitude-damping-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Mathematical physics (Family 276) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/276.md`](https://github.com/openai/math/blob/main/lean/docs/276.md), 1 Comparator link(s); review `unchecked`)

**584. [Threshold parallel repetition for finite-dimensional entangled games](https://github.com/openai/math/blob/main/preprints/Threshold-parallel-repetition-for-finite-dimensional-entangled-games-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Mathematical physics (Family 277) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/277.md`](https://github.com/openai/math/blob/main/lean/docs/277.md), 1 Comparator link(s); review `unchecked`)

**585. [A Coulomb ground-state density without Kohn-Sham ensemble representation](https://github.com/openai/math/blob/main/preprints/A-Coulomb-Ground-State-Density-without-Kohn-Sham-Ensemble-Representation-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Mathematical physics (Family 278) | **Formally verified:** No (unformalized)

**586. [Exact quantum factoring over a fixed finite gate set](https://github.com/openai/math/blob/main/preprints/Exact-quantum-factoring-over-a-fixed-finite-gate-set-September-25-2026/main.pdf)**
- **Date:** September 25, 2026 | **Field:** Mathematical physics (Family 279) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/279.md`](https://github.com/openai/math/blob/main/lean/docs/279.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**587. [Strongly rational unitary vertex operator algebras and conformal nets](https://github.com/openai/math/blob/main/preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Mathematical physics (Family 280) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/280.md`](https://github.com/openai/math/blob/main/lean/docs/280.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**588. [QAOA attains the SK ground-state energy in the thermodynamic-first limit](https://github.com/openai/math/blob/main/preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Mathematical physics (Family 281) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/281.md`](https://github.com/openai/math/blob/main/lean/docs/281.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**589. [Full support of the zero-temperature Sherrington-Kirkpatrick order parameter](https://github.com/openai/math/blob/main/preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/main.pdf)**
- **Date:** September 27, 2026 | **Field:** Mathematical physics (Family 281) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/281.md`](https://github.com/openai/math/blob/main/lean/docs/281.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**590. [Scale and conformal symmetry in four-dimensional operational quantum field theory](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Mathematical physics (Family 282) | **Formally verified:** No (unformalized)

**591. [Polynomial-Time Unitary Synthesis from a Boolean Oracle](https://github.com/openai/math/blob/main/preprints/Polynomial-Time-Unitary-Synthesis-from-a-Boolean-Oracle-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 283) | **Formally verified:** No (unformalized)

**592. [A Nearly Quartic Separation Between Randomized and Quantum Query Complexity](https://github.com/openai/math/blob/main/preprints/A-Nearly-Quartic-Separation-Between-Randomized-and-Quantum-Query-Complexity-October-5-2026/quartic-query-separation.pdf)**
- **Date:** October 5, 2026 | **Field:** Mathematical physics (Family 284) | **Formally verified:** No (unformalized)

### Operator algebras (19 families, 31 manuscripts)

**593. [A torsion-free counterexample to reduced Baum–Connes injectivity](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Counterexample-to-Reduced-Baum-Connes-Injectivity-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 285) | **Formally verified:** No (unformalized)

**594. [A torsion-free counterexample to the Kadison–Kaplansky projection conjecture](https://github.com/openai/math/blob/main/preprints/A-Torsion-Free-Counterexample-to-the-Kadison-Kaplansky-Projection-Conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 285) | **Formally verified:** No (unformalized)

**595. [An irrational-trace counterexample to reduced Baum–Connes](https://github.com/openai/math/blob/main/preprints/An-Irrational-Trace-Counterexample-to-Reduced-Baum-Connes-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 285) | **Formally verified:** No (unformalized)

**596. [Arithmeticity of twisted finite correspondences for lattices over local fields](https://github.com/openai/math/blob/main/preprints/Arithmeticity-of-twisted-finite-correspondences-for-lattices-over-local-fields-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 286) | **Formally verified:** No (unformalized)

**597. [The arithmetic category and stable recovery of lattice factors](https://github.com/openai/math/blob/main/preprints/The-arithmetic-category-and-stable-recovery-of-lattice-factors-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 286) | **Formally verified:** No (unformalized)

**598. [An isomorphism of the free group factors](https://github.com/openai/math/blob/main/preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/An-isomorphism-of-the-free-group-factors-September-23-2026.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 287) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/287.md`](https://github.com/openai/math/blob/main/lean/docs/287.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**599. [Kadison's similarity theorem through uniform derivation estimates](https://github.com/openai/math/blob/main/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 288) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/288.md`](https://github.com/openai/math/blob/main/lean/docs/288.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**600. [Universal strong Kadison–Kastler stability](https://github.com/openai/math/blob/main/preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 289) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/289.md`](https://github.com/openai/math/blob/main/lean/docs/289.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**601. [Near Inclusions of von Neumann Algebras Without Small Spatial Embeddings](https://github.com/openai/math/blob/main/preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/near-inclusions.pdf)**
- **Date:** October 5, 2026 | **Field:** Operator algebras (Family 289) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 289 have [`lean/docs/289.md`](https://github.com/openai/math/blob/main/lean/docs/289.md))

**602. [Close Separable C*-Algebras Without Spatial Conjugacy](https://github.com/openai/math/blob/main/preprints/Close-Separable-Cstar-Algebras-Without-Spatial-Conjugacy-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Operator algebras (Family 289) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 289 have [`lean/docs/289.md`](https://github.com/openai/math/blob/main/lean/docs/289.md))

**603. [Expected amenable subalgebras preserving core commutants](https://github.com/openai/math/blob/main/preprints/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 290) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 290 have [`lean/docs/290.md`](https://github.com/openai/math/blob/main/lean/docs/290.md))

**604. [Bounded recovery for modular spectral averages](https://github.com/openai/math/blob/main/preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/Bounded-recovery-for-modular-spectral-averages-September-23-2026.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 290) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/290.md`](https://github.com/openai/math/blob/main/lean/docs/290.md), 1 Comparator link(s); review `unchecked`)

**605. [Equivariant Jiang–Su Stability for Amenable Actions in the Unital Stably Finite Case](https://github.com/openai/math/blob/main/preprints/Equivariant-Jiang-Su-Stability-for-Amenable-Actions-in-the-Unital-Stably-Finite-Case-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Operator algebras (Family 291) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 291 have [`lean/docs/291.md`](https://github.com/openai/math/blob/main/lean/docs/291.md))

**606. [Cuntz comparison and Jiang–Su absorption](https://github.com/openai/math/blob/main/preprints/Cuntz-comparison-and-Jiang-Su-absorption-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 291) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 291 have [`lean/docs/291.md`](https://github.com/openai/math/blob/main/lean/docs/291.md))

**607. [Nuclear dimension and Jiang–Su stability without elementary subquotients](https://github.com/openai/math/blob/main/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 291) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 291 have [`lean/docs/291.md`](https://github.com/openai/math/blob/main/lean/docs/291.md))

**608. [Tracial projection methods and uniform property Gamma](https://github.com/openai/math/blob/main/preprints/Tracial-projection-methods-and-uniform-property-Gamma-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 291) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/291.md`](https://github.com/openai/math/blob/main/lean/docs/291.md), 1 Comparator link(s); review `unchecked`)

**609. [An explicit obstruction to nuclear norm-ultrapower embeddings](https://github.com/openai/math/blob/main/preprints/An-explicit-obstruction-to-nuclear-norm-ultrapower-embeddings-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 292) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/292.md`](https://github.com/openai/math/blob/main/lean/docs/292.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**610. [Invariant-projection counterexamples for every irrational rotation](https://github.com/openai/math/blob/main/preprints/Invariant-projection-counterexamples-for-every-irrational-rotation-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Operator algebras (Family 293) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/293.md`](https://github.com/openai/math/blob/main/lean/docs/293.md), 7 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**611. [Backward intertwiners and a transitive commutant](https://github.com/openai/math/blob/main/preprints/Backward-intertwiners-and-a-transitive-commutant-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Operator algebras (Family 293) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/293.md`](https://github.com/openai/math/blob/main/lean/docs/293.md), 7 Comparator link(s); review `unchecked`)

**612. [A counterexample to Kaplansky's quasitrace conjecture and failure of tensor-product stable finiteness](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 294) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/294.md`](https://github.com/openai/math/blob/main/lean/docs/294.md), 2 Comparator link(s); review `unchecked`)

**613. [Vanishing of higher bounded Hochschild cohomology](https://github.com/openai/math/blob/main/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 295) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/295.md`](https://github.com/openai/math/blob/main/lean/docs/295.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**614. [Relative generation and the generator problem for finite factors](https://github.com/openai/math/blob/main/preprints/Relative-generation-and-the-generator-problem-for-finite-factors-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Operator algebras (Family 296) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/296.md`](https://github.com/openai/math/blob/main/lean/docs/296.md), 2 Comparator link(s); review `unchecked`)

**615. [A counterexample to Naimark's problem in ZFC](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf)**
- **Date:** September 24, 2026 | **Field:** Operator algebras (Family 297) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/297.md`](https://github.com/openai/math/blob/main/lean/docs/297.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**616. [A finite-entropy separation of microstates and nonmicrostates free entropy](https://github.com/openai/math/blob/main/preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Operator algebras (Family 298) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/298.md`](https://github.com/openai/math/blob/main/lean/docs/298.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**617. [The Kirchberg–Rørdam character criterion](https://github.com/openai/math/blob/main/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Operator algebras (Family 299) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/299.md`](https://github.com/openai/math/blob/main/lean/docs/299.md), 1 Comparator link(s); review `unchecked`)

**618. [Approximation Paving over Arbitrary Maximal Abelian Subalgebras](https://github.com/openai/math/blob/main/preprints/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Operator algebras (Family 300) | **Formally verified:** No (unformalized)

**619. [Quadratic Strong-Operator Paving over Arbitrary Maximal Abelian Subalgebras](https://github.com/openai/math/blob/main/preprints/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Operator algebras (Family 300) | **Formally verified:** No (unformalized)

**620. [The trace cone classifies Razak–Jacelon stabilizations](https://github.com/openai/math/blob/main/preprints/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026/The-trace-cone-classifies-Razak-Jacelon-stabilizations-September-25-2026.pdf)**
- **Date:** September 25, 2026 | **Field:** Operator algebras (Family 301) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/301.md`](https://github.com/openai/math/blob/main/lean/docs/301.md), 1 Comparator link(s); review `unchecked`)

**621. [Filtered products and boundary-preserving compression in complex cobordism](https://github.com/openai/math/blob/main/preprints/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Operator algebras (Family 302) | **Formally verified:** No (unformalized)

**622. [Radius of comparison equals half the mean dimension](https://github.com/openai/math/blob/main/preprints/Radius-of-comparison-equals-half-the-mean-dimension-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Operator algebras (Family 302) | **Formally verified:** No (unformalized)

**623. [Weak pure infiniteness and O-infinity absorption](https://github.com/openai/math/blob/main/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Operator algebras (Family 303) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/303.md`](https://github.com/openai/math/blob/main/lean/docs/303.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

### Topology (19 families, 32 manuscripts)

**624. [The Hilbert–Smith conjecture in every finite dimension](https://github.com/openai/math/blob/main/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Topology (Family 304) | **Formally verified:** No (unformalized)

**625. [A boundary-only obstruction to four-dimensional disk embedding](https://github.com/openai/math/blob/main/preprints/A-boundary-only-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Topology (Family 305) | **Formally verified:** No (unformalized)

**626. [A marked tensor obstruction to four-dimensional disk embedding](https://github.com/openai/math/blob/main/preprints/A-marked-tensor-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Topology (Family 305) | **Formally verified:** No (unformalized)

**627. [A PD4 group without an aspherical manifold model](https://github.com/openai/math/blob/main/preprints/A-PD4-group-without-an-aspherical-manifold-model-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Topology (Family 305) | **Formally verified:** No (unformalized)

**628. [Purely cosmetic surgery on knots in the three-sphere](https://github.com/openai/math/blob/main/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Topology (Family 306) | **Formally verified:** No (unformalized)

**629. [Failure of rational injectivity for maximal coarse assembly](https://github.com/openai/math/blob/main/preprints/Failure-of-rational-injectivity-for-maximal-coarse-assembly-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Topology (Family 307) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 307 have [`lean/docs/307.md`](https://github.com/openai/math/blob/main/lean/docs/307.md))

**630. [A counterexample to the coarse Novikov conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-the-coarse-Novikov-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Topology (Family 307) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/307.md`](https://github.com/openai/math/blob/main/lean/docs/307.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**631. [Finite Smith–Toda Complexes at Varying Primes](https://github.com/openai/math/blob/main/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Topology (Family 308) | **Formally verified:** No (unformalized)

**632. [A finite Smith–Toda complex V(4) at the prime 1009](https://github.com/openai/math/blob/main/preprints/A-finite-Smith-Toda-complex-V4-at-the-prime-1009-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Topology (Family 308) | **Formally verified:** No (unformalized)

**633. [The Kervaire invariant problem at the prime three](https://github.com/openai/math/blob/main/preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Topology (Family 309) | **Formally verified:** No (unformalized)

**634. [Rational homology and Quillen's conjecture](https://github.com/openai/math/blob/main/preprints/Rational-homology-and-Quillens-conjecture-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Topology (Family 310) | **Formally verified:** No (unformalized)

**635. [Stabilizer orbits and thick tensor ideals of dualizable K(n)-local spectra](https://github.com/openai/math/blob/main/preprints/Stabilizer-Orbits-and-Thick-Tensor-Ideals-of-Dualizable-Kn-Local-Spectra-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Topology (Family 311) | **Formally verified:** No (unformalized)

**636. [The Grothendieck homotopy hypothesis via elementary expansions](https://github.com/openai/math/blob/main/preprints/The-Grothendieck-homotopy-hypothesis-via-elementary-expansions-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Topology (Family 312) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/312.md`](https://github.com/openai/math/blob/main/lean/docs/312.md), 1 Comparator link(s); review `unchecked`)

**637. [Finite generation for the K(n)-local sphere](https://github.com/openai/math/blob/main/preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/Finite-generation-for-the-Kn-local-sphere-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Topology (Family 313) | **Formally verified:** No (unformalized)

**638. [Cyclic length and chromatic fixed-point loss](https://github.com/openai/math/blob/main/preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Topology (Family 314) | **Formally verified:** No (unformalized)

**639. [The Singer conjecture in dimension four](https://github.com/openai/math/blob/main/preprints/The-Singer-conjecture-in-dimension-four-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Topology (Family 315) | **Formally verified:** No (unformalized)

**640. [The Stable Hurewicz Image of the Sphere at Two](https://github.com/openai/math/blob/main/preprints/The-Stable-Hurewicz-Image-of-the-Sphere-at-Two-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Topology (Family 316) | **Formally verified:** No (unformalized)

**641. [Thomason Model Structures in Every Strict Higher Dimension](https://github.com/openai/math/blob/main/preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Topology (Family 317) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/317.md`](https://github.com/openai/math/blob/main/lean/docs/317.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**642. [Filtered chromatic splitting at generic primes](https://github.com/openai/math/blob/main/preprints/Filtered-chromatic-splitting-at-generic-primes-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Topology (Family 318) | **Formally verified:** No (unformalized)

**643. [The height-three chromatic overlap: an explicit filtration and its attachments](https://github.com/openai/math/blob/main/preprints/The-height-three-chromatic-overlap-an-explicit-filtration-and-its-attachments-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Topology (Family 318) | **Formally verified:** No (unformalized)

**644. [A rational obstruction to strong chromatic splitting at height three](https://github.com/openai/math/blob/main/preprints/A-rational-obstruction-to-strong-chromatic-splitting-at-height-three-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Topology (Family 318) | **Formally verified:** No (unformalized)

**645. [Failure of finite assembly for a chromatic overlap at the prime three](https://github.com/openai/math/blob/main/preprints/Failure-of-finite-assembly-for-a-chromatic-overlap-at-the-prime-three-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Topology (Family 318) | **Formally verified:** No (unformalized)

**646. [Counterexamples to weak chromatic splitting: sphere kernels and descent exponents](https://github.com/openai/math/blob/main/preprints/Counterexamples-to-weak-chromatic-splitting-sphere-kernels-and-descent-exponents-September-27-2026/paper.pdf)**
- **Date:** September 27, 2026 | **Field:** Topology (Family 318) | **Formally verified:** No (unformalized)

**647. [Counterexamples to the Hahn-Wilson conjecture at height two](https://github.com/openai/math/blob/main/preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Topology (Family 319) | **Formally verified:** No (unformalized)

**648. [Nonhomeomorphic closed aspherical four-manifolds with the same homotopy type](https://github.com/openai/math/blob/main/preprints/Nonhomeomorphic-closed-aspherical-four-manifolds-with-the-same-homotopy-type-October-4-2026/paper.pdf)**
- **Date:** October 4, 2026 | **Field:** Topology (Family 320) | **Formally verified:** No (unformalized)

**649. [A Counterexample to Wall's D(2) Problem](https://github.com/openai/math/blob/main/preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/wall-d2-counterexample.pdf)**
- **Date:** October 6, 2026 | **Field:** Topology (Family 321) | **Formally verified:** No (unformalized)

**650. [Exotic four-spheres detected by Khovanov homology](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf)**
- **Date:** December 4, 2026 | **Field:** Topology (Family 381) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/381.md`](https://github.com/openai/math/blob/main/lean/docs/381.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**651. [Gluing, sweep operators and skein width in dimension four](https://github.com/openai/math/blob/main/preprints/Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026/paper.pdf)**
- **Date:** December 4, 2026 | **Field:** Topology (Family 381) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/381.md`](https://github.com/openai/math/blob/main/lean/docs/381.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**652. [A smoothly knotted two-sphere with infinite cyclic knot group](https://github.com/openai/math/blob/main/preprints/A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026/paper.pdf)**
- **Date:** December 4, 2026 | **Field:** Topology (Family 381) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/381.md`](https://github.com/openai/math/blob/main/lean/docs/381.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**653. [Polynomial monopole degrees and infinitely many exotic four-spheres](https://github.com/openai/math/blob/main/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/paper.pdf)**
- **Date:** December 4, 2026 | **Field:** Topology (Family 381) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/381.md`](https://github.com/openai/math/blob/main/lean/docs/381.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**654. [The exact Yamabe invariant of an exotic four-sphere](https://github.com/openai/math/blob/main/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf)**
- **Date:** December 4, 2026 | **Field:** Topology (Family 381) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/381.md`](https://github.com/openai/math/blob/main/lean/docs/381.md), 1 Comparator link(s); review `unchecked`)

**655. [The connected-sum monoid of smooth homotopy four-spheres](https://github.com/openai/math/blob/main/preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/paper.pdf)**
- **Date:** December 4, 2026 | **Field:** Topology (Family 381) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/381.md`](https://github.com/openai/math/blob/main/lean/docs/381.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

### Functional analysis (11 families, 19 manuscripts)

**656. [A positive solution to Tingley’s problem](https://github.com/openai/math/blob/main/preprints/A-positive-solution-to-Tingleys-problem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Functional analysis (Family 322) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/322.md`](https://github.com/openai/math/blob/main/lean/docs/322.md), 1 Comparator link(s); review `unchecked`)

**657. [Relative independence of the separable quotient problem](https://github.com/openai/math/blob/main/preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Functional analysis (Family 323) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/323.md`](https://github.com/openai/math/blob/main/lean/docs/323.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**658. [Lipschitz Equivalent Separable Banach Spaces Need Not Be Linearly Isomorphic](https://github.com/openai/math/blob/main/preprints/Lipschitz-Equivalent-Separable-Banach-Spaces-Need-Not-Be-Linearly-Isomorphic-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Functional analysis (Family 324) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/324.md`](https://github.com/openai/math/blob/main/lean/docs/324.md), 2 Comparator link(s); review `unchecked`)

**659. [Bi-Lipschitz Absorption of c0 Without a Linear Copy of c0](https://github.com/openai/math/blob/main/preprints/Bi-Lipschitz-Absorption-of-c0-Without-a-Linear-Copy-of-c0-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Functional analysis (Family 324) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/324.md`](https://github.com/openai/math/blob/main/lean/docs/324.md), 2 Comparator link(s); review `unchecked`)

**660. [A direct proof of the complete Crouzeix inequality](https://github.com/openai/math/blob/main/preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Functional analysis (Family 325) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/325.md`](https://github.com/openai/math/blob/main/lean/docs/325.md), 5 Comparator link(s); review `unchecked`)

**661. [The complete Crouzeix theorem: optimal similarity and a common positive boundary representation](https://github.com/openai/math/blob/main/preprints/The-complete-Crouzeix-theorem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Functional analysis (Family 325) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/325.md`](https://github.com/openai/math/blob/main/lean/docs/325.md), 5 Comparator link(s); review `unchecked`)

**662. [The cotype–cotype conjecture under the approximation property](https://github.com/openai/math/blob/main/preprints/The-cotype-cotype-conjecture-under-the-approximation-property-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Functional analysis (Family 326) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/326.md`](https://github.com/openai/math/blob/main/lean/docs/326.md), 1 Comparator link(s); review `unchecked`)

**663. [Nontrivial Markov Type Forces Superreflexivity](https://github.com/openai/math/blob/main/preprints/Nontrivial-Markov-Type-Forces-Superreflexivity-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Functional analysis (Family 327) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/327.md`](https://github.com/openai/math/blob/main/lean/docs/327.md), 1 Comparator link(s); review `unchecked`)

**664. [Fixed Points of Nonexpansive Maps in Reflexive Banach Spaces](https://github.com/openai/math/blob/main/preprints/Fixed-Points-of-Nonexpansive-Maps-in-Reflexive-Banach-Spaces-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Functional analysis (Family 328) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/328.md`](https://github.com/openai/math/blob/main/lean/docs/328.md), 1 Comparator link(s); review `unchecked`)

**665. [Counterexamples to the duality conjecture for metric entropy](https://github.com/openai/math/blob/main/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Functional analysis (Family 329) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/329.md`](https://github.com/openai/math/blob/main/lean/docs/329.md), 1 Comparator link(s); review `unchecked`)

**666. [A uniformly discrete counterexample to bounded approximation in Lipschitz-free spaces](https://github.com/openai/math/blob/main/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf)**
- **Date:** September 26, 2026 | **Field:** Functional analysis (Family 330) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/330.md`](https://github.com/openai/math/blob/main/lean/docs/330.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**667. [Asymptotic midpoint uniform convexity and unbounded diamond distortion in a reflexive tree space](https://github.com/openai/math/blob/main/preprints/Asymptotic-midpoint-uniform-convexity-and-unbounded-diamond-distortion-in-a-reflexive-tree-space-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Functional analysis (Family 331) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/331.md`](https://github.com/openai/math/blob/main/lean/docs/331.md), 7 Comparator link(s); review `unchecked`)

**668. [Midpoint lenses in segment spaces](https://github.com/openai/math/blob/main/preprints/Midpoint-lenses-in-segment-spaces-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Functional analysis (Family 331) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/331.md`](https://github.com/openai/math/blob/main/lean/docs/331.md), 7 Comparator link(s); review `unchecked`)

**669. [Distortion of countably branching diamonds from midpoint and tree energies](https://github.com/openai/math/blob/main/preprints/Diamond-distortion-from-midpoint-and-tree-energies-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Functional analysis (Family 331) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/331.md`](https://github.com/openai/math/blob/main/lean/docs/331.md), 7 Comparator link(s); review `unchecked`)

**670. [Exact asymptotic moduli in a Daugavet subspace of L1](https://github.com/openai/math/blob/main/preprints/Exact-asymptotic-moduli-in-a-Daugavet-subspace-of-L1-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Functional analysis (Family 331) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/331.md`](https://github.com/openai/math/blob/main/lean/docs/331.md), 7 Comparator link(s); review `unchecked`)

**671. [Midpoint convexity from bounded tree potentials and path costs](https://github.com/openai/math/blob/main/preprints/Midpoint-convexity-from-bounded-tree-potentials-and-path-costs-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Functional analysis (Family 331) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/331.md`](https://github.com/openai/math/blob/main/lean/docs/331.md), 7 Comparator link(s); review `unchecked`)

**672. [Independent products in real L1: asymptotic midpoint convexity without AUC renormings](https://github.com/openai/math/blob/main/preprints/Independent-products-in-real-L1-asymptotic-midpoint-convexity-without-AUC-renormings-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Functional analysis (Family 331) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/331.md`](https://github.com/openai/math/blob/main/lean/docs/331.md), 7 Comparator link(s); review `unchecked`)

**673. [Midpoint convexity from two recursive potentials](https://github.com/openai/math/blob/main/preprints/Midpoint-convexity-from-two-recursive-potentials-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Functional analysis (Family 331) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/331.md`](https://github.com/openai/math/blob/main/lean/docs/331.md), 7 Comparator link(s); review `unchecked`)

**674. [Metric Markov Cotype Two of *ℓ*_{1}](https://github.com/openai/math/blob/main/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/l1-markov-cotype.pdf)**
- **Date:** October 5, 2026 | **Field:** Functional analysis (Family 332) | **Formally verified:** No (unformalized)

### Differential geometry (29 families, 49 manuscripts)

**675. [Smooth isometric immersions of closed surfaces into Euclidean four-space](https://github.com/openai/math/blob/main/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 333) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/333.md`](https://github.com/openai/math/blob/main/lean/docs/333.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**676. [A Smooth Metric with No Local Isometric Immersion into Three-Space](https://github.com/openai/math/blob/main/preprints/A-Smooth-Metric-with-No-Local-Isometric-Immersion-into-Three-Space-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 334) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/334.md`](https://github.com/openai/math/blob/main/lean/docs/334.md), 1 Comparator link(s); review `unchecked`)

**677. [An integral scalar curvature bound for real simplicial volume](https://github.com/openai/math/blob/main/preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/v126-proof.pdf)**
- **Date:** October 5, 2026 | **Field:** Differential geometry (Family 335) | **Formally verified:** No (unformalized)

**678. [Positive scalar curvature forces rational inessentiality](https://github.com/openai/math/blob/main/preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 335) | **Formally verified:** No (unformalized)

**679. [Spectral scalar curvature and uniform Urysohn width](https://github.com/openai/math/blob/main/preprints/Spectral-scalar-curvature-and-uniform-Urysohn-width-October-5-2026/main.pdf)**
- **Date:** October 5, 2026 | **Field:** Differential geometry (Family 336) | **Formally verified:** No (unformalized)

**680. [Spectral scalar curvature and Urysohn width in dimension three](https://github.com/openai/math/blob/main/preprints/Spectral-scalar-curvature-and-Urysohn-width-in-dimension-three-October-5-2026/spectral-urysohn-three-manifolds.pdf)**
- **Date:** October 5, 2026 | **Field:** Differential geometry (Family 336) | **Formally verified:** No (unformalized)

**681. [Positive scalar curvature and uniform codimension-two width](https://github.com/openai/math/blob/main/preprints/Positive-scalar-curvature-and-uniform-codimension-two-width-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 336) | **Formally verified:** No (unformalized)

**682. [Generalized Cartan–Hadamard isoperimetry and Euclidean equality rigidity](https://github.com/openai/math/blob/main/preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 337) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 337 have [`lean/docs/337.md`](https://github.com/openai/math/blob/main/lean/docs/337.md))

**683. [Sharp integral fillings in CAT(0) spaces](https://github.com/openai/math/blob/main/preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 337) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/337.md`](https://github.com/openai/math/blob/main/lean/docs/337.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**684. [Uniformization of complete Kähler manifolds with positive bisectional curvature](https://github.com/openai/math/blob/main/preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 338) | **Formally verified:** No (unformalized)

**685. [Entropy equality and local symmetry in negative curvature](https://github.com/openai/math/blob/main/preprints/Entropy-equality-and-local-symmetry-in-negative-curvature-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 339) | **Formally verified:** No (unformalized)

**686. [A counterexample to the nearby Lagrangian conjecture](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-the-nearby-Lagrangian-conjecture-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 340) | **Formally verified:** No (unformalized)

**687. [Deforming hypersymplectic four-manifolds to hyperkähler triples](https://github.com/openai/math/blob/main/preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-October-7-2026/paper.pdf)**
- **Date:** October 7, 2026 | **Field:** Differential geometry (Family 341) | **Formally verified:** No (unformalized)

**688. [Taming implies compatibility on four-manifolds](https://github.com/openai/math/blob/main/preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026/paper.pdf)**
- **Date:** October 6, 2026 | **Field:** Differential geometry (Family 342) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 342 have [`lean/docs/342.md`](https://github.com/openai/math/blob/main/lean/docs/342.md))

**689. [Symplectic Ball Packings in Higher Dimensions](https://github.com/openai/math/blob/main/preprints/Symplectic-Ball-Packings-in-Higher-Dimensions-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 343) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/343.md`](https://github.com/openai/math/blob/main/lean/docs/343.md), 2 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**690. [The metric Blaschke theorem](https://github.com/openai/math/blob/main/preprints/The-metric-Blaschke-theorem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 344) | **Formally verified:** No (unformalized)

**691. [Infinitely many closed geodesic images on every Riemannian sphere](https://github.com/openai/math/blob/main/preprints/Infinitely-many-closed-geodesic-images-on-every-Riemannian-sphere-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 345) | **Formally verified:** No (unformalized)

**692. [A Codimension-One Bound for the Singular Set of a Stationary Integral Varifold](https://github.com/openai/math/blob/main/preprints/A-Codimension-One-Bound-for-the-Singular-Set-of-a-Stationary-Integral-Varifold-October-5-2026/varifold-singular-dimension.pdf)**
- **Date:** October 5, 2026 | **Field:** Differential geometry (Family 346) | **Formally verified:** No (unformalized)

**693. [Almost-everywhere regularity of stationary integral varifolds](https://github.com/openai/math/blob/main/preprints/Almost-everywhere-regularity-of-stationary-integral-varifolds-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 346) | **Formally verified:** No (unformalized)

**694. [Hamiltonian Fixed Points Below the Stable Morse Number in Dimension Twenty-Two](https://github.com/openai/math/blob/main/preprints/Hamiltonian-Fixed-Points-Below-the-Stable-Morse-Number-in-Dimension-Twenty-Two-October-5-2026/hamiltonian-fixed-points-below-stable-morse-number.pdf)**
- **Date:** October 5, 2026 | **Field:** Differential geometry (Family 347) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 347 have [`lean/docs/347.md`](https://github.com/openai/math/blob/main/lean/docs/347.md))

**695. [Sharpness of the Cyclic Integral Floer Bound Below the Stable Morse Number](https://github.com/openai/math/blob/main/preprints/Sharpness-of-the-Cyclic-Integral-Floer-Bound-Below-the-Stable-Morse-Number-October-5-2026/sharp-cyclic-integral-floer-bound-below-stable-morse-number.pdf)**
- **Date:** October 5, 2026 | **Field:** Differential geometry (Family 347) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 347 have [`lean/docs/347.md`](https://github.com/openai/math/blob/main/lean/docs/347.md))

**696. [Hamiltonian Fixed Points Below the Stable Morse Number](https://github.com/openai/math/blob/main/preprints/Hamiltonian-Fixed-Points-Below-the-Stable-Morse-Number-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Differential geometry (Family 347) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 347 have [`lean/docs/347.md`](https://github.com/openai/math/blob/main/lean/docs/347.md))

**697. [A nondegenerate counterexample to the Morse-number Arnold bound](https://github.com/openai/math/blob/main/preprints/A-nondegenerate-counterexample-to-the-Morse-number-Arnold-bound-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 347) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 347 have [`lean/docs/347.md`](https://github.com/openai/math/blob/main/lean/docs/347.md))

**698. [Three fixed points on the symplectic quadric threefold](https://github.com/openai/math/blob/main/preprints/A-degenerate-counterexample-to-the-critical-number-Arnold-bound-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 347) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/347.md`](https://github.com/openai/math/blob/main/lean/docs/347.md), 1 Comparator link(s); review `unchecked`)

**699. [Zero-Plane Rigidity for Einstein Four-Manifolds](https://github.com/openai/math/blob/main/preprints/Zero-Plane-Rigidity-for-Einstein-Four-Manifolds-October-4-2026/einstein-boundary.pdf)**
- **Date:** October 4, 2026 | **Field:** Differential geometry (Family 348) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 348 have [`lean/docs/348.md`](https://github.com/openai/math/blob/main/lean/docs/348.md))

**700. [An L² Einstein Gap for Nonnegatively Curved Four-Manifolds](https://github.com/openai/math/blob/main/preprints/An-L2-Einstein-Gap-for-Nonnegatively-Curved-Four-Manifolds-October-5-2026/einstein-gap.pdf)**
- **Date:** October 5, 2026 | **Field:** Differential geometry (Family 348) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 348 have [`lean/docs/348.md`](https://github.com/openai/math/blob/main/lean/docs/348.md))

**701. [Positively curved Einstein four-manifolds](https://github.com/openai/math/blob/main/preprints/Positively-curved-Einstein-four-manifolds-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 348) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/348.md`](https://github.com/openai/math/blob/main/lean/docs/348.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**702. [The Solomon–Yau least-volume theorem](https://github.com/openai/math/blob/main/preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 349) | **Formally verified:** No (unformalized)

**703. [Sharp nodal length on smooth surfaces](https://github.com/openai/math/blob/main/preprints/Sharp-nodal-length-on-smooth-surfaces-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 350) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/350.md`](https://github.com/openai/math/blob/main/lean/docs/350.md), 3 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**704. [Smooth counterexamples to Yau's nodal upper bound in dimensions three and four](https://github.com/openai/math/blob/main/preprints/Smooth-counterexamples-to-Yaus-nodal-upper-bound-in-dimensions-three-and-four-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 350) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/350.md`](https://github.com/openai/math/blob/main/lean/docs/350.md), 3 Comparator link(s); review `unchecked`)

**705. [Power-law violations of Yau's nodal upper bound](https://github.com/openai/math/blob/main/preprints/Power-law-violations-of-Yaus-nodal-upper-bound-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Differential geometry (Family 350) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/350.md`](https://github.com/openai/math/blob/main/lean/docs/350.md), 3 Comparator link(s); review `unchecked`)

**706. [A closed Ricci flow with bounded scalar curvature and finite-time curvature blowup](https://github.com/openai/math/blob/main/preprints/A-closed-Ricci-flow-with-bounded-scalar-curvature-and-finite-time-curvature-blowup-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 351) | **Formally verified:** No (unformalized)

**707. [Bounded scalar curvature and smooth extension of four-dimensional Ricci flow](https://github.com/openai/math/blob/main/preprints/Bounded-scalar-curvature-and-smooth-extension-of-four-dimensional-Ricci-flow-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 351) | **Formally verified:** No (unformalized)

**708. [Path selection and an elliptic inequality on degenerating Ricci-flat trees](https://github.com/openai/math/blob/main/preprints/Path-selection-and-an-elliptic-inequality-on-degenerating-Ricci-flat-trees-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 351) | **Formally verified:** No (unformalized)

**709. [A finite-time singularity of Calabi flow on projective space](https://github.com/openai/math/blob/main/preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 352) | **Formally verified:** No (unformalized)

**710. [A Smooth Nonquadratic Entire Affine Maximal Graph in Dimension Ten](https://github.com/openai/math/blob/main/preprints/Smooth-Nonquadratic-Affine-Maximal-Graph-in-Dimension-Ten-October-5-2026/affine-maximal-dimension-ten.pdf)**
- **Date:** October 5, 2026 | **Field:** Differential geometry (Family 353) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 353 have [`lean/docs/353.md`](https://github.com/openai/math/blob/main/lean/docs/353.md))

**711. [The affine Bernstein theorem in dimensions three through nine](https://github.com/openai/math/blob/main/preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 353) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/353.md`](https://github.com/openai/math/blob/main/lean/docs/353.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**712. [The Isoperimetric Conjecture for the Cubic Flat Three-Torus](https://github.com/openai/math/blob/main/preprints/The-Isoperimetric-Conjecture-for-the-Cubic-Flat-Three-Torus-September-24-2026/article.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 354) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/354.md`](https://github.com/openai/math/blob/main/lean/docs/354.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**713. [Uniqueness of tangent flows at the first singular time of embedded surface mean-curvature flow](https://github.com/openai/math/blob/main/preprints/Tangent-flow-uniqueness-2026-09-24/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 355) | **Formally verified:** No (unformalized)

**714. [Gigli’s distributional curvature characterization of Alexandrov spaces](https://github.com/openai/math/blob/main/preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 356) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 356 have [`lean/docs/356.md`](https://github.com/openai/math/blob/main/lean/docs/356.md))

**715. [Weak Hessian bounds along every geodesic in RCD spaces](https://github.com/openai/math/blob/main/preprints/Weak-Hessian-bounds-along-every-geodesic-in-RCD-spaces-September-24-2026/weak-hessian-geodesics.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 356) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/356.md`](https://github.com/openai/math/blob/main/lean/docs/356.md), 1 Comparator link(s); review `unchecked`)

**716. [Bi-Lipschitz Coordinates at Regular Points of Noncollapsed RCD Spaces](https://github.com/openai/math/blob/main/preprints/Bi-Lipschitz-Coordinates-at-Regular-Points-of-Noncollapsed-RCD-Spaces-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Differential geometry (Family 357) | **Formally verified:** No (unformalized)

**717. [A Three-Manifold Without Conjugate Points and Without a Nonpositively Curved Metric](https://github.com/openai/math/blob/main/preprints/A-Three-Manifold-Without-Conjugate-Points-and-Without-a-Nonpositively-Curved-Metric-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Differential geometry (Family 358) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/358.md`](https://github.com/openai/math/blob/main/lean/docs/358.md), 1 Comparator link(s); review `unchecked`)

**718. [A negatively pinched Kähler threefold without bounded holomorphic coordinates](https://github.com/openai/math/blob/main/preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Differential geometry (Family 359) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/359.md`](https://github.com/openai/math/blob/main/lean/docs/359.md), 1 Comparator link(s); review `unchecked`)

**719. [One-sided negative sectional curvature and the holomorphic Liouville property](https://github.com/openai/math/blob/main/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Differential geometry (Family 359) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 359 have [`lean/docs/359.md`](https://github.com/openai/math/blob/main/lean/docs/359.md))

**720. [Global Support and Convex Injectivity Domains under Weak MTW](https://github.com/openai/math/blob/main/preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Differential geometry (Family 360) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/360.md`](https://github.com/openai/math/blob/main/lean/docs/360.md), 2 Comparator link(s); review `unchecked`)

**721. [Uniform Bi-Holder Transport from Weak MTW](https://github.com/openai/math/blob/main/preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Differential geometry (Family 360) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/360.md`](https://github.com/openai/math/blob/main/lean/docs/360.md), 2 Comparator link(s); review `unchecked`)

**722. [A counterexample to integer-degree harmonic dimension comparison](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Differential geometry (Family 361) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/361.md`](https://github.com/openai/math/blob/main/lean/docs/361.md), 1 Comparator link(s); review `unchecked`)

**723. [A Three-Dimensional Counterexample to Integer-Degree Harmonic Dimension Comparison](https://github.com/openai/math/blob/main/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf)**
- **Date:** September 26, 2026 | **Field:** Differential geometry (Family 361) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 361 have [`lean/docs/361.md`](https://github.com/openai/math/blob/main/lean/docs/361.md))

### Partial differential equations (16 families, 29 manuscripts)

**724. [Global classical solutions of the three-dimensional relativistic Vlasov–Maxwell system](https://github.com/openai/math/blob/main/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Partial differential equations (Family 362) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/362.md`](https://github.com/openai/math/blob/main/lean/docs/362.md), 1 Comparator link(s); review `unchecked`)

**725. [Nonuniqueness with local conservation for the hard-sphere Boltzmann equation](https://github.com/openai/math/blob/main/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Partial differential equations (Family 363) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 363 have [`lean/docs/363.md`](https://github.com/openai/math/blob/main/lean/docs/363.md))

**726. [Nonuniqueness for the periodic hard-sphere Boltzmann equation](https://github.com/openai/math/blob/main/preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Partial differential equations (Family 363) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/363.md`](https://github.com/openai/math/blob/main/lean/docs/363.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**727. [The Boltzmann–Grad limit for stable radial potentials on regular kinetic intervals](https://github.com/openai/math/blob/main/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Partial differential equations (Family 364) | **Formally verified:** No (unformalized)

**728. [Hard-sphere fluctuations on the regular Boltzmann lifespan](https://github.com/openai/math/blob/main/preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Partial differential equations (Family 364) | **Formally verified:** No (unformalized)

**729. [Determination of a metric and a unitary connection from one boundary patch](https://github.com/openai/math/blob/main/preprints/Determination-of-a-metric-and-a-unitary-connection-from-one-boundary-patch-October-5-2026/paper.pdf)**
- **Date:** October 5, 2026 | **Field:** Partial differential equations (Family 365) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 365 have [`lean/docs/365.md`](https://github.com/openai/math/blob/main/lean/docs/365.md))

**730. [Smooth anisotropic uniqueness in the Calderón problem from one boundary patch](https://github.com/openai/math/blob/main/preprints/Smooth-Anisotropic-Uniqueness-in-the-Calderon-Problem-from-One-Boundary-Patch-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Partial differential equations (Family 365) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 365 have [`lean/docs/365.md`](https://github.com/openai/math/blob/main/lean/docs/365.md))

**731. [Nonuniqueness for bounded measurable scalar conductivities in three dimensions](https://github.com/openai/math/blob/main/preprints/Nonuniqueness-for-Bounded-Measurable-Scalar-Conductivities-in-Three-Dimensions-September-23-2026/paper.pdf)**
- **Date:** September 23, 2026 | **Field:** Partial differential equations (Family 365) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/365.md`](https://github.com/openai/math/blob/main/lean/docs/365.md), 1 Comparator link(s); review `unchecked`)

**732. [Interior regularity of planar Mumford–Shah minimizers](https://github.com/openai/math/blob/main/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Partial differential equations (Family 366) | **Formally verified:** No (unformalized)

**733. [The critical dimension for one-phase Bernoulli minimizers](https://github.com/openai/math/blob/main/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf)**
- **Date:** September 24, 2026 | **Field:** Partial differential equations (Family 367) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/367.md`](https://github.com/openai/math/blob/main/lean/docs/367.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**734. [Strong diffeomorphic approximation in three dimensions for 1≤p≤2](https://github.com/openai/math/blob/main/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Partial differential equations (Family 368) | **Formally verified:** No (unformalized)

**735. [Strong diffeomorphic approximation in three dimensions for p>2](https://github.com/openai/math/blob/main/preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Partial differential equations (Family 368) | **Formally verified:** No (unformalized)

**736. [Strict hot spots and absence of interior critical points on smooth simply connected planar domains](https://github.com/openai/math/blob/main/preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/main.pdf)**
- **Date:** September 24, 2026 | **Field:** Partial differential equations (Family 369) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/369.md`](https://github.com/openai/math/blob/main/lean/docs/369.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**737. [The Subcritical Hénon–Lane–Emden Conjecture](https://github.com/openai/math/blob/main/preprints/The-Subcritical-Henon-Lane-Emden-Conjecture-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Partial differential equations (Family 370) | **Formally verified:** Yes — Lean 4 (`formalization.yaml` + [`lean/docs/370.md`](https://github.com/openai/math/blob/main/lean/docs/370.md), 1 Comparator link(s); review `unchecked`)

**738. [Stable self-similar blowup for a supercritical defocusing Schrödinger equation on the torus](https://github.com/openai/math/blob/main/preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/paper.pdf)**
- **Date:** September 24, 2026 | **Field:** Partial differential equations (Family 371) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/371.md`](https://github.com/openai/math/blob/main/lean/docs/371.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**739. [Global Uniqueness for the Smooth Isotropic Elasticity Inverse Problem](https://github.com/openai/math/blob/main/preprints/Global-Uniqueness-for-the-Smooth-Isotropic-Elasticity-Inverse-Problem-September-24-2026/article.pdf)**
- **Date:** September 24, 2026 | **Field:** Partial differential equations (Family 372) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/372.md`](https://github.com/openai/math/blob/main/lean/docs/372.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**740. [A counterexample to the Monge ansatz for the three-marginal Coulomb cost](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-the-Monge-ansatz-for-the-three-marginal-Coulomb-cost-September-25-2026/paper.pdf)**
- **Date:** September 25, 2026 | **Field:** Partial differential equations (Family 373) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/373.md`](https://github.com/openai/math/blob/main/lean/docs/373.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**741. [Sharp One-Third Stability of Brenier Maps](https://github.com/openai/math/blob/main/preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/article.pdf)**
- **Date:** September 25, 2026 | **Field:** Partial differential equations (Family 374) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/374.md`](https://github.com/openai/math/blob/main/lean/docs/374.md), 1 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**742. [A positive resolution of De Giorgi's conjecture in dimension eight](https://github.com/openai/math/blob/main/preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/article.pdf)**
- **Date:** September 26, 2026 | **Field:** Partial differential equations (Family 375) | **Formally verified:** No (unformalized)

**743. [Finite Instructions and Solenoidal Shear Flows](https://github.com/openai/math/blob/main/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Partial differential equations (Family 376) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 376 have [`lean/docs/376.md`](https://github.com/openai/math/blob/main/lean/docs/376.md))

**744. [A Fixed Particle Test for Computation in a Forced Viscous Flow](https://github.com/openai/math/blob/main/preprints/A-Fixed-Particle-Test-for-Computation-in-a-Forced-Viscous-Flow-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Partial differential equations (Family 376) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 376 have [`lean/docs/376.md`](https://github.com/openai/math/blob/main/lean/docs/376.md))

**745. [Universal Computation with Eventually Stationary Navier–Stokes Forcing](https://github.com/openai/math/blob/main/preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Partial differential equations (Family 376) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 376 have [`lean/docs/376.md`](https://github.com/openai/math/blob/main/lean/docs/376.md))

**746. [Geometric Programs for Solenoidal Forcing](https://github.com/openai/math/blob/main/preprints/Geometric-Programs-for-Solenoidal-Forcing-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Partial differential equations (Family 376) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/376.md`](https://github.com/openai/math/blob/main/lean/docs/376.md), 6 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**747. [Prefix Instructions and Incompressible Flows](https://github.com/openai/math/blob/main/preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Partial differential equations (Family 376) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 376 have [`lean/docs/376.md`](https://github.com/openai/math/blob/main/lean/docs/376.md))

**748. [Computation under Rapidly Vanishing Navier–Stokes Forcing](https://github.com/openai/math/blob/main/preprints/Computation-under-Rapidly-Vanishing-Navier-Stokes-Forcing-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Partial differential equations (Family 376) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/376.md`](https://github.com/openai/math/blob/main/lean/docs/376.md), 6 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**749. [Velocity-Field Detection of Computation in Forced Navier–Stokes Flows](https://github.com/openai/math/blob/main/preprints/Velocity-Field-Detection-of-Computation-in-Forced-Navier-Stokes-Flows-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Partial differential equations (Family 376) | **Formally verified:** Partial / Linked — Lean 4 ([`lean/docs/376.md`](https://github.com/openai/math/blob/main/lean/docs/376.md), 6 Comparator link(s); not in `formalization.yaml` sources; review `unchecked`)

**750. [Scalar Potentials and Slow Clocks for Forced Fluid Computation](https://github.com/openai/math/blob/main/preprints/Scalar-Potentials-and-Slow-Clocks-for-Forced-Fluid-Computation-September-27-2026/manuscript.pdf)**
- **Date:** September 27, 2026 | **Field:** Partial differential equations (Family 376) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 376 have [`lean/docs/376.md`](https://github.com/openai/math/blob/main/lean/docs/376.md))

**751. [Incompressible Box Transport and Finite Computation](https://github.com/openai/math/blob/main/preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026/manuscript.pdf)**
- **Date:** October 6, 2026 | **Field:** Partial differential equations (Family 376) | **Formally verified:** No direct Lean proof (sibling manuscript(s) in family 376 have [`lean/docs/376.md`](https://github.com/openai/math/blob/main/lean/docs/376.md))

**752. [Uniform Interior C^{1,α} Estimates for Infinity-Harmonic Functions](https://github.com/openai/math/blob/main/preprints/Uniform-Interior-C1alpha-Estimates-for-Infinity-Harmonic-Functions-October-4-2026/interior-c1-infinity-harmonic.pdf)**
- **Date:** October 4, 2026 | **Field:** Partial differential equations (Family 377) | **Formally verified:** No (unformalized)

---

## 5. Archived, Withdrawn, and Superseded Directories in `preprints/` (31 directories)

These 31 directories exist under `github.com/openai/math/preprints/` outside the active 752-manuscript `CONTENTS.md` map (3 withdrawn papers from Oct 6–7, 2026; 1 Nov 23 preprint subsumed on Nov 24; and 27 earlier editions retained for version history after Oct 6–7 revisions).

**A1. [A pointwise 2-converse for elliptic curves with rational two-torsion](https://github.com/openai/math/tree/main/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-September-24-2026)**
- **Date:** September 24, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A2. [Abelian covers, Gale correspondences, and the Hodge conjecture for powers](https://github.com/openai/math/tree/main/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026)**
- **Date:** September 30, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A3. [Withdrawal notice: Algebraicity of Kuga-Satake Correspondences for K3 Surfaces](https://github.com/openai/math/tree/main/preprints/Algebraicity-of-Kuga-Satake-Correspondences-for-K3-Surfaces-October-3-2026)**
- **Date:** October 3, 2026 | **Status:** Withdrawn (Oct 6–7, 2026) | **Formally verified:** No / Archived
- **Summary:** **Withdrawn on October 6, 2026.** The proof relies on an adaptation of the flawed stabilization-trace construction in [Algebraicity of Weil classes on split abelian eightfolds](https://github.com/openai/math/blob/main/preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026/paper.pdf). The sign error in that construction prevents the required signed-double-point cancellation, leaving the claimed algebraicity theorem unproved.

**A4. [Withdrawal notice: Algebraicity of Weil classes on split abelian eightfolds](https://github.com/openai/math/tree/main/preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026)**
- **Date:** September 18, 2026 | **Status:** Withdrawn (Oct 6–7, 2026) | **Formally verified:** No / Archived
- **Summary:** **Withdrawn on October 6, 2026.** The proof contains a sign error in the stabilization-trace argument used to obtain negative double points: assigning each reverse stabilization trace sign $+1$ instead of $-1$ (from opposite source orientations of the two cusp branches) yields $I_{\mathrm{new}} = I(f_1) - m = -2m \ne 0$ rather than $0$.

**A5. [Conditional good minimal models for compact Kähler fourfolds](https://github.com/openai/math/tree/main/preprints/Conditional-good-minimal-models-for-compact-Kahler-fourfolds-October-5-2026)**
- **Date:** October 5, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A6. [Deforming hypersymplectic four-manifolds to hyperkähler triples](https://github.com/openai/math/tree/main/preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-September-23-2026)**
- **Date:** September 23, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A7. [Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank](https://github.com/openai/math/tree/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-3-2026)**
- **Date:** October 3, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A8. [Finite ordinary minimal model programs on compact Kähler fourfolds](https://github.com/openai/math/tree/main/preprints/Finite-ordinary-minimal-model-programs-on-compact-Kahler-fourfolds-October-5-2026)**
- **Date:** October 5, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A9. [Fontaine–Mazur modularity at the prime 2](https://github.com/openai/math/tree/main/preprints/Fontaine-Mazur-modularity-at-the-prime-2-September-23-2026)**
- **Date:** September 23, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A10. [Gaussian free-field limits of weighted integer Lipschitz heights](https://github.com/openai/math/tree/main/preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-September-25-2026)**
- **Date:** September 25, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A11. [Goldfeld's analytic density conjecture and the 2-converse for elliptic curves](https://github.com/openai/math/tree/main/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-September-23-2026)**
- **Date:** September 23, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A12. [Hilbert's tenth problem over the rational numbers](https://github.com/openai/math/tree/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-September-24-2026)**
- **Date:** September 24, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A13. [Incompressible Box Transport and Finite Computation](https://github.com/openai/math/tree/main/preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026)**
- **Date:** September 27, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A14. [Log abundance for compact Kähler spaces under logarithmic Iitaka subadditivity](https://github.com/openai/math/tree/main/preprints/Log-abundance-for-compact-Kahler-spaces-under-logarithmic-Iitaka-subadditivity-October-4-2026)**
- **Date:** October 4, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A15. [Milne's rationality conjecture for abelian varieties](https://github.com/openai/math/tree/main/preprints/Milnes-rationality-conjecture-for-abelian-varieties-September-23-2026)**
- **Date:** September 23, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A16. [Numerical semiampleness of nef adjoint classes on compact Kähler manifolds](https://github.com/openai/math/tree/main/preprints/Numerical-semiampleness-of-nef-adjoint-classes-on-compact-Kahler-manifolds-October-4-2026)**
- **Date:** October 4, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A17. [Taming implies compatibility on four-manifolds](https://github.com/openai/math/tree/main/preprints/Taming-implies-compatibility-on-four-manifolds-September-23-2026)**
- **Date:** September 23, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A18. [Termination of generalized-canonical flips on compact Kähler fourfolds](https://github.com/openai/math/tree/main/preprints/Termination-of-generalized-canonical-flips-on-compact-Kahler-fourfolds-October-5-2026)**
- **Date:** October 5, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A19. [Termination of generalized log canonical flips on compact Kähler fourfolds](https://github.com/openai/math/tree/main/preprints/Termination-of-generalized-log-canonical-flips-on-compact-Kahler-fourfolds-October-5-2026)**
- **Date:** October 5, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A20. [The Gaussian free field limit of integer Lipschitz heights with two-arc boundary data](https://github.com/openai/math/tree/main/preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-September-25-2026)**
- **Date:** September 25, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A21. [The Selmer converse for elliptic curves at every prime](https://github.com/openai/math/tree/main/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-September-24-2026)**
- **Date:** September 24, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A22. [The joint scaling limit of critical Ashkin–Teller currents](https://github.com/openai/math/tree/main/preprints/The-joint-scaling-limit-of-critical-Ashkin-Teller-currents-September-25-2026)**
- **Date:** September 25, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A23. [The mean analytic rank of quadratic twists of elliptic curves](https://github.com/openai/math/tree/main/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-September-23-2026)**
- **Date:** September 23, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A24. [The p-adic section conjecture](https://github.com/openai/math/tree/main/preprints/The-p-adic-section-conjecture-September-24-2026)**
- **Date:** September 24, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A25. [The rational Hodge conjecture for CM abelian varieties](https://github.com/openai/math/tree/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026)**
- **Date:** September 30, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A26. [Withdrawal notice: The rational Hodge conjecture for products of K3 surfaces](https://github.com/openai/math/tree/main/preprints/The-rational-Hodge-conjecture-for-products-of-K3-surfaces-October-4-2026)**
- **Date:** October 4, 2026 | **Status:** Withdrawn (Oct 6–7, 2026) | **Formally verified:** No / Archived
- **Summary:** **Withdrawn on October 6, 2026.** The proof relies on an adaptation of the flawed stabilization-trace construction in [Algebraicity of Weil classes on split abelian eightfolds](https://github.com/openai/math/blob/main/preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026/paper.pdf). The sign error in that construction prevents the required signed-double-point cancellation, leaving the claimed rational Hodge theorem for products of projective K3 surfaces unproved.

**A27. [The two-primary Birch–Swinnerton-Dyer formula in Selmer corank at most one](https://github.com/openai/math/tree/main/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-September-24-2026)**
- **Date:** September 24, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A28. [Uniform real Lipschitz surfaces on the triangular lattice](https://github.com/openai/math/tree/main/preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-September-25-2026)**
- **Date:** September 25, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A29. [Unrestricted pro-modularity at the prime two](https://github.com/openai/math/tree/main/preprints/Unrestricted-pro-modularity-at-the-prime-two-October-4-2026)**
- **Date:** October 4, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.

**A30. [VP and VNP are different](https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026)**
- **Date:** November 23, 2026 | **Status:** Superseded (Nov 24, 2026) | **Formally verified:** No / Archived
- **Summary:** Subsumed by the November 24, 2026 family 379 preprints (*Paths, trees and grids separate Valiant’s hierarchy* and *Circuit lower bounds for Hamiltonian cycle and the permanent*); original manuscript preserved unchanged.

**A31. [Weil classes and Hodge classes on abelian powers](https://github.com/openai/math/tree/main/preprints/Weil-classes-and-Hodge-classes-on-abelian-powers-September-30-2026)**
- **Date:** September 30, 2026 | **Status:** Earlier edition (superseded by Oct 6–7, 2026 revision) | **Formally verified:** No / Archived
- **Summary:** Earlier archived edition retained for version history after the October 6–7, 2026 proof fixes / citation updates; see current edition in the active catalog above.
