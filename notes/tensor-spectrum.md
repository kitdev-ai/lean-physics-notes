# Analysis of *Euclidean geometry in the asymptotic spectrum of tensors*

> **Status.** A reading of an AI-generated, unrefereed preprint from `github.com/openai/math`. Theorem statements are reported **as claimed by that preprint** and are **unverified** by us unless a sentence says otherwise; Lean references point to OpenAI's own formalization, whose review status is `unchecked`. Short quotations are cited to their sources.

- **Preprint:** OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, November 24, 2026 edition (86 pp.)
- **Source:** [`preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf`](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) (LaTeX source in `build/main.tex` + section files; family 379 in `github.com/openai/math`)
- **Related Lean docs:** [`lean/docs/379.md`](https://github.com/openai/math/blob/main/lean/docs/379.md), [`lean/docs/107.md`](https://github.com/openai/math/blob/main/lean/docs/107.md), [`SpectralFlatLaw.lean`](https://github.com/openai/math/blob/main/lean/OAI/LinearAlgebra/SpectralBooks/SpectralFlatLaw.lean), [`Theorem.lean`](https://github.com/openai/math/blob/main/lean/OAI/LinearAlgebra/SpectralBooks/Theorem.lean)

---

## 1. Setup and Main Results (Stated Precisely)

### Algebraic setup (Section 2)

Fix an arbitrary field $k$ and a finite set $J$ of $|J| \ge 2$ *parties* (sites). A $J$-tensor $T$ lives in $\bigotimes_{j \in J} V_j$ for finite-dimensional $k$-vector spaces $V_j$ (with chosen bases and bilinear contraction). Tensors carry:

- **Restriction preorder** $X \le Y$: local $k$-linear maps $A_j : V_j \to W_j$ (one at each party $j \in J$) transform $Y$ into $X$.
- **Direct sum** $X \oplus Y$ (block-diagonal at every party) and **tensor product** $X \otimes Y$ (grouping factors at each party). Modulo mutual restriction, tensors form a commutative semiring $S_J$ with integer $r$ represented by the $J$-party diagonal tensor $\Delta_J(r) = \sum_{s=1}^r \bigotimes_{j \in J} e_s$.
- **Strassen spectral point** $F : S_J \to \mathbb{R}_{\ge 0}$: monotone under restriction ($X \le Y \implies F(X) \le F(Y)$), additive under $\oplus$, multiplicative under $\otimes$, with $F(0)=0$ and $F(1)=1$ (so $F(\Delta_J(r)) = r$).
- **Price and wire metric:** Taking base-2 logarithms gives the *price* $H(T) = \log_2 F(T)$ (with $H(0) = -\infty$), which is additive under $\otimes$ and nonincreasing under local linear maps. For any nonempty $S \subseteq J$ and $q \ge 1$, let $\Delta_S(q) = \sum_{j=1}^q \bigotimes_{s \in S} e_j$ (with 1D trivial factors outside $S$); for $a \ne b$, $E_{ab}(q) = \Delta_{\{a,b\}}(q)$ is a $q$-dimensional *wire*. Then
  $$\delta(S) := H(\Delta_S(2)), \qquad d(a,b) := H(E_{ab}(2)), \qquad H(\Delta_S(q)) = \delta(S)\log_2 q.$$
  Contracting two wires at a shared endpoint makes $d$ a pseudometric on $J$. Identifying distance-zero sites yields a **spectral space**: a metric space $(X, d)$ equipped with compatible prices $H(T; x)$ for all finite placements $x = (x_1, \dots, x_r) \in X^r$ of tensor indices such that $H(E_{uv}(2)) = d(u,v)$ and, on every finite $S \subset X$ of positive diameter, $H(T; x) = \delta(S)\log_2 F_S(T)$ for a single spectral point $F_S$ on $S$.
- **Normalized mean width:** For a nonempty finite $S$ in a Euclidean/Hilbert space,
  $$W(S) := \sqrt{2\pi}\,\mathbb{E}\!\left[\max_{s \in S} \langle g, s \rangle\right],$$
  where $g$ is a standard Gaussian vector in $\operatorname{span}(S - a)$ ($a \in S$). This equals the average projection length of $\operatorname{conv}(S)$ over unit directions, normalized so that a segment $[u,v]$ has $W(\{u,v\}) = \|u - v\|$, a singleton has $W(\{u\}) = 0$, and a planar convex polygon $P$ has $W(P) = \tfrac{1}{2}\operatorname{per}(P)$ (for a triangle, half its perimeter).

### Top-line theorems

- **Theorem 1.1 (Euclidean prices, p. 2 & p. 84):** Let $k$ be any field and $K$ any real Hilbert space (of arbitrary, possibly uncountable dimension). There exists a compatible assignment $H(T; x)$ to every finite tensor $T$ over $k$ and every placement $x = (x_1, \dots, x_r) \in K^r$ of its indices such that:
  1. $H(E_{uv}(2)) = \|u - v\|$, and more generally $H(\Delta_S(q)) = W(S)\log_2 q$ for every nonempty finite $S \subset K$ and integer $q \ge 1$.
  2. For every finite $S \subset K$ of positive diameter, there is a Strassen spectral point $F_S$ on $S$ such that $H(T; x) = W(S)\log_2 F_S(T)$ for every tensor placed in $S$, and enlarging $S$ leaves $H(T; x)$ unchanged.
  3. For every nonzero $T$, $H(T; x)$ depends on $x$ only through the labeled pairwise distances $\|x_i - x_j\|$ (isometry invariance), is jointly convex in $x$ (Theorem 6.1), and is positively homogeneous: $H(T; tx) = t H(T; x)$ for $t \ge 0$ (making $x \mapsto H(T; x)$ a seminorm on $K^r$ modulo common translation, with $H(T; Lx) \le \|L\|\,H(T; x)$ for every bounded linear operator $L : K \to K$, Section 6).

- **Theorem 1.2 (Existence of spectral flats, p. 3 & p. 84):** Over every field $k$, there exists a *spectral flat* of every positive finite dimension $d$—i.e., an isometric copy of $\mathbb{R}^d$ equipped with compatible spectral prices over $k$ whose binary wires cost their Euclidean lengths.

### Key structural theorems along the way

| Result | Precise statement | Section |
|---|---|---|
| **Lemma 2.1** (Closure) | Price upper bounds $H(U; x) \le B$ are preserved under Zariski closure (degeneration / border rank closure). | §2.2 |
| **Lemma 2.2 & 2.3** (Strict spectral comparison & base change) | $F(X) < F(Y)$ for all $F \implies \exists K,\, X^m \le K Y^m$ for all $m \ge 1$; joint spectral values of $k$-tensors are invariant under field extensions $k \subseteq K$. | §2.4 |
| **Theorem 3.1** (Exact extension) | Any spectral point $F$ on $J$ extends to $J \cup \{p\}$ realizing any split $\lambda_a + \lambda_b = d_F(a,b)$; moreover, for integer weights $w_i \ge 0$, $\sup_{h \ge 1, T \ne 0} \tfrac{\log_2 F(T)}{h} = \min_{F' \text{ ext. } F} \sum_i w_i d_{F'}(p, i)$ (star-center minimax). | §3.1 |
| **Prop. 3.3 & Cor. 3.4** (Joint convexity & geodesic extension) | Moving marked indices simultaneously along geodesic intervals $z_i = [a_i, b_i]_{t_i}$ satisfies $H(T; z) \le \mathbb{E}_\mu H(T; x)$ for *any* coupling $\mu$ with marginals $t_i$. Every spectral space embeds price-preservingly into a complete uniquely geodesic spectral space with $d([a,b]_t, [c,e]_t) \le (1-t)d(a,c) + t d(b,e)$. | §3.2–3.3 |
| **Theorem 4.1** (Shifted crossing) | For $t, u > 0$, $S = t^2 + u^2$, $|\delta| < S$, there exist $d_X = 2^{nt+o(n)}$, $d_Y = 2^{nu+o(n)}$ and an integral decomposition $E_{X_+X_-}(d_X) E_{Y_+Y_-}(d_Y) = T_+ + T_-$ over $\mathbb{Z}$ whose crossing flattening ranks are $\le 2^{n\sqrt{S+\delta}+o(n)}$ on $X_+Y_+ \mid X_-Y_-$ and $\le 2^{n\sqrt{S-\delta}+o(n)}$ on $X_+Y_- \mid X_-Y_+$. | §4.1 |
| **Lemma 4.2** (Norm rigidity) | If every finite subset of a nonempty open set in a real normed plane $V$ is realized up to scale as a spectral wire metric over $k$, then the norm comes from an inner product (parallelogram law). | §4.2 |
| **Theorem 4.3** (Nonpositive curvature) | Every complete geodesic spectral space $X$ is **CAT(0)** (Alexandrov nonpositively curved), satisfying $d(z,x)^2 + d(z,y)^2 \ge 2d(z,m)^2 + \tfrac{1}{2}d(x,y)^2$ and the 4-point inequality $d(A,C)^2 + d(B,D)^2 \le d(A,B)^2 + d(B,C)^2 + d(C,D)^2 + d(D,A)^2$. Hence Euclidean cube corners fill isometrically to cubes (§4.4). | §4.3–4.4 |
| **Prop. 5.2** (Copying a common label) | Appending a copy of a $q$-valued label already shared on $I$ to $z \notin I$ costs at most $(\delta(I \cup \{z\}) - \delta(I))\log_2 q$; in particular $\delta$ is **intersecting-submodular**: $\delta(A\cup B) + \delta(A\cap B) \le \delta(A) + \delta(B)$ for $A \cap B \ne \emptyset$. | §5.1 |
| **Theorem 5.3** (Mean-width rigidity) | On *every* Euclidean spectral flat $\mathbb{R}^D$, the diagonal price is uniquely forced: $\delta(V) = W(V)$ for all nonempty finite $V \subset \mathbb{R}^D$. | §5.2 |
| **Theorem 6.1 & Cor. 6.2** (Hilbert extension & sharp crossing) | Flats in all finite dimensions imply an isometry-invariant homogeneous spectral price system on any real Hilbert space $K$. Conversely, a spectral plane forces the common unshifted crossing rank exponent to be sharp: $\lim_{n\to\infty} \tfrac{\log_2 R_n}{n} = \sqrt{t^2 + u^2}$ over every field (even in Zariski closure). | §6 |
| **Theorem 9.2, 10.1, Prop. 11.2, Theorem 13.1, Prop. 14.1, Theorem 15.1** | Contradiction machinery assuming a maximal finite flat dimension $k$ over a prime field $\mathbb{F}_p$: cube exclusion $\implies$ multidirectional routing protocols, $O(2^h h^{1+r})$ approximate tagged-permutation networks, Mendel–Naor bounded-degree CAT(0) port graphs, iterated $2^{-T}$ wire-network compression, and $V/(\log V)^A$ amortized simulation of universal weighted RAM ticks, leading to a diagonal contradiction $Z(a) - \widehat{Z}(a) = I$ in §16. | §7–16 |

---

## 2. Methods

The proof splits into three sharply distinct parts with remarkably eclectic ingredients:

1. **Part I — Algebra $\to$ Metric / Convex / CAT(0) Geometry (§§2–6):**
   - **Strassen Positivstellensatz & Hahn–Banach / extreme states (Lemma 2.2):** Localizes the tensor semiring $S_J$ at nonzero tensors, separates via a rational convex cone $P$, and chooses an extreme positive functional to get multiplicative spectral points.
   - **Exterior-algebra interpolation (§3.2–3.3):** Uses the canonical anticommutation relation $D_j L_i + L_i D_j = \delta_{ij} I$ on $\bigwedge^b k^Q$ (over $\mathbb{Z}$, valid in all characteristics including char 2) to split moving a tensor leg along a geodesic into two branches with tunable binomial dimensions $R_\pm / R = Q^{\pm s + o(1)}$, proving log-convexity (Lemma 3.2) and via a binary-splitting recursion on difference tables, **synchronized joint convexity** under arbitrary couplings (Prop. 3.3).
   - **Free-fermion vertex superalgebra crossing identity (§4.1):** Generalizes Anthropic's [12] / Khoruzhii's [17] crossing decomposition to a *shifted* parameter $\delta$ using normal-ordered free-fermion fields $Y_I(z) = \,:\!\prod_{i\in I} \partial_z^{(i)}\psi(z)\!:$ over $\mathbb{Z}$ and Cauchy–Binet unimodularity of Pascal-matrix minors $P^{[m]}$. Crucially, the number of fermionic Fock states of energy $\le H$ scales as $\log_2 D(H) \sim c\sqrt{H}$ (by the 1D Fermi–Dirac partition function $Z(\lambda) = \prod_{i\ge 0}(1+e^{-\lambda(i+1/2)})$), which is where the **quadratic** norm $\sqrt{t^2 + u^2}$ comes from!
   - **Alexandrov / Reshetnyak blowup to CAT(0) (§4.2–4.3):** Applying the shifted crossing identity to dual norm derivatives forces the parallelogram law on any realized normed plane (Lemma 4.2). Blowing up geodesics via pointed ultralimits produces linearly diverging sectors that must be Euclidean, yielding the squared midpoint inequality (Lemma 4.4) and CAT(0) curvature (Theorem 4.3).
   - **Convex geometry & Behrend AP-free sets for mean width (§5):** Degeneration of quadratic weights in a Laurent parameter gives intersecting submodularity (Prop. 5.2). A 3-AP-free Behrend set gives the triangle upper bound $\delta(\{a,b,z\}) \le \tfrac{1}{2}\operatorname{per}(abz)$. Minkowski sum subadditivity + segment additivity + $T + (-T)$ cancellation gives exact additivity on triangles, and uniform density of triangle support functions in $C(S^{D-1})$ (Lemma 5.4, proved via Gaussian averaging and Riesz/Hahn–Banach, recovering Schneider's theorem) forces $\delta(V) = W(V)$ on all polytopes.
   - **Gaussian concentration on high-dimensional frames (§6):** Random Gaussian linear embeddings $G/\sqrt{N}$ into $\mathbb{R}^N$ concentrate Lipschitz tensor prices around their rotation-invariant means (variance $O(N^{-1})$), and polar projection + Tychonoff compactness extracts a single isometry-invariant price system on an arbitrary real Hilbert space $K$.

2. **Parts II & III — Proof by Contradiction for Arbitrarily High-Dimensional Flats (§§7–16):**
   - **Field transfer & cube exclusion (§7):** Ultralimits / mod-$p$ reduction reduces failure of Theorem 1.2 to a finite prime field $\mathbb{F}$ with a maximal realized flat dimension $k \ge 1$. Filling cubes in CAT(0) spaces implies the Euclidean $(k+1)$-cube metric is uniformly excluded from all spectral spaces over $\mathbb{F}$.
   - **Dual convex-optimization routing with catalysts (§§8–10):** Introduces *borrowed catalyst wires* along $\pm M e_j$ ($j=1,\dots,k$) and an error notion $H(X - f \otimes I_X) \le h_X - D$ ("gap $D$"). Using an adaptive Bregman-divergence probing game (Prop. 9.3) and local CAT(0) splitting ($\mathbb{R}^k \times Y \implies Y = \{\text{pt}\}$ by cube exclusion, Lemma 9.5), any permutation routes via a multidirectional protocol (Theorem 9.2). Pruning low-catalyst terms, expander compaction (Lemma 10.2), sparse error amplification (Lemma 10.3), and stable radix packing (Prop. 10.4) yield trivalent approximations of tagged permutations $\mathrm{Tag}(h,h)$ of size $O(2^h h^{1+r})$ (Theorem 10.1).
   - **Mendel–Naor nonlinear spectral gap & wire compression (§§11–14):** Cube exclusion on the $\mathbb{F}_2$-Grassmannian produces a strict quadratic-distance gap (Lemma 11.3), which via balanced replacement products and CAT(0) barycenter walks (Mendel–Naor [20–22]) yields bounded-degree **port graphs** with uniform CAT(0) Poincaré inequalities (Prop. 11.2). Combined with a 6-party CAT(0) energy-saving motif ($31/16 < 2$, Lemma 12.2) converted into exact wire identities via Strassen comparison (Theorem 12.1), iterated compression shrinks wire width by $2^{-T}$ (Theorem 13.1), yielding exact descent with $\mathrm{Tag}(h,h)$ gates (Prop. 14.1).
   - **Ryan Williams–style diagonal contradiction (§§15–16):** Substituting approximate $\mathrm{Tag}(h,h)$ gates and reusing catalyst wires along $k$-dimensional grid "rails" (Lens estimate, Lemma 15.2) yields amortized simulation of universal weighted RAM "ticks" of size $V$ in amortized size $V/(\log V)^A$ (Theorem 15.1). Distributing the accelerated evaluator's trace across the exact grid via another compressor pass (Lemma 16.1) lets a self-referential controller program $a$ force $Z(a) = \widehat{Z}(a) + I$, contradicting $H(Z(a) - \widehat{Z}(a)) < H(I)$!

---

## 3. What Is Proved vs. Conjectured, and Formal Verification Status

- **Conjectures inside the paper:** None. The preprint poses no explicit open conjectures or future-work problems; every major statement in §§1–16 is presented as a complete proof of Theorems 1.1 and 1.2.
- **What is non-unique or non-constructive:**
  - **Non-uniqueness for non-diagonal tensors:** Theorem 5.3 uniquely determines $\delta(S) = W(S)$ on Euclidean flats, but Theorem 1.1 / Theorem 6.1 only prove *existence* (not uniqueness) of an isometry-invariant price $H(T; x)$ for general tensors $T$.
  - **Heavy use of Axiom of Choice:** Well-ordering (Lemma 2.2), ultrafilters (§2.3, §3.1, §4.3, §7, §9.3), and Tychonoff subnets (§6) make the spectral price systems completely non-constructive.
- **Lean 4 formalization status (checked directly in `github.com/openai/math`):**
  - Per [`lean/docs/379.md`](https://github.com/openai/math/blob/main/lean/docs/379.md), the Lean library (`lean/OAI/LinearAlgebra/SpectralBooks/` and `lean/OAI/Hierarchy/`) formalizes:
    - **Part I core:** Strassen spectral points, strict comparison, geodesic extension, shifted fermionic crossing (`Fermion.truncatedIdentity`, `Fermion.asymptoticFactorizations`), norm rigidity (`HasFiniteSpectralRealizationsOn.innerProductSpace`), CAT(0) curvature (`SpectralPlacementPrices.catZero`, `exists_complete_catZero_extension`), and the finite-dimensional mean-width law (`SpectralFlatLaw.flatDiagonalLaw_chart`, `flatDiagonalLaw_isometry`).
    - **Finite-dimensional spectral flats (Theorem 1.2):** `lean/docs/379.md` explicitly reports: *"Over every field, Lean constructs prices for tensors whose indices lie at sites in Euclidean space of any finite dimension. A bit shared by two sites costs their distance."* The `lean/OAI/Hierarchy/` directory indeed contains `CubeExclusion.lean`, `Catalyst*.lean`, `CompressionBlock.lean`, `CollapseDescent.lean`, `Correction*.lean`, `CheapISA*.lean`, and hundreds of `Descent*.lean` files implementing Parts II–III.
    - **Downstream Comparator-checked applications:** Comparator challenges exist for exact matrix multiplication exponents $\omega(F;1,1,1) = 9/4$, $\alpha(F) = 1/2$, rectangular $\omega(F;a,b,c)$ (`MatrixExponent.lean`), $\mathrm{VF}\subsetneq\mathrm{VBP}\subsetneq\mathrm{VP}\subsetneq\mathrm{VNP}$ (`ArithmeticHierarchy.lean`, `VPVNP.lean`), Erdős–Rado fixed-base sunflowers (`Sunflower.lean`), exact DFT $\Omega(n\sqrt{\log n})$ / $O_\varepsilon(n(\log n)^{1/2+\varepsilon})$ (`ExactFourier.lean`, `UniformFourier.lean`), and multitape integer multiplication (`NearSquareRootMultiplication.lean`, `MultitapeWeakETH.lean`).
  - **What is NOT formalized in Lean (explicit caveats):**
    1. **Infinite-dimensional Hilbert space extension (Theorem 1.1 / Section 6):** `lean/docs/379.md` explicitly notes: *"The paper's extension to infinite-dimensional real Hilbert spaces remains unformalized."*
    2. **No standalone Comparator challenge for Theorem 1.1 or Theorem 1.2:** The Comparator table in `lean/docs/379.md` only checks downstream complexity/combinatorics theorems, not an independent top-level `ComparatorChallenges/` specification of Theorem 1.1 or Theorem 1.2. (We have not compiled or run `comparator` locally in this notes-only repo, so Lean proof soundness is as-reported by OpenAI, not independently machine-rechecked here.)
    3. **Independent human vetting:** Released November 24, 2026 (three weeks prior to this review); full human audit of the 86-page proof and its Lean specifications is still at an early stage.

---

## 4. How It Was Produced

- **Author & compute pipeline:** Per [`openai/math/README.md`](https://github.com/openai/math/blob/main/README.md), the repository manuscripts were produced by an **unnamed internal OpenAI reasoning model** ("on average, each result used three hours of ChatGPT Pro thinking compute with that model"), framed by OpenAI as *"raw research data, rather than polished academic papers."* The preprint carries the single author `OpenAI` and was released in the November 24, 2026 wave alongside six companion complexity/combinatorics papers (family 379).
- **Notable cross-AI and human-AI citation lineage:** Strikingly, this preprint explicitly builds on *both* human literature and **prior October–November 2026 AI/human preprints**:
  - `[12]` Claude (Anthropic), *A $2^{o(n)}$ time algorithm for 3-SAT*, Hexagon preprint 2610.00577v1 (Oct 27, 2026), Appendix B — credited in §4.1 as the origin of the crossing decomposition!
  - `[17]` Kirill Khoruzhii, *Crossing decomposition for subquadratic noncommutative circuits*, Lemmata (Nov 2/4, 2026) — credited for the integral fermionic crossing construction!
  - `[23]` OpenAI, *The Exponential Time Hypothesis is False* (Oct 25, 2026) and `[24]` OpenAI, *An Upper Bound of 9/4 for the Matrix Multiplication Exponent* (Oct 2, 2026) — prior OpenAI AI outputs cited for wire packing and shared-leg copying.
  - Later, on December 11–14, 2026, OpenAI extended this exact framework into *Arithmetic tensor geometry* (families 382–385) claiming transcendence/Diophantine results (Schanuel, $abc$, Vojta, Beal, ERH).

---

## 5. Connections to Physics and Complexity Theory

1. **Quantum information — asymptotic SLOCC/LOCC entanglement transformations:**
   - Over $k = \mathbb{C}$, a $J$-tensor $T \in \bigotimes_{j \in J} \mathbb{C}^{d_j}$ represents an unnormalized multipartite pure quantum state $|\psi\rangle$. Local linear maps ($X \le Y$) are precisely **SLOCC (Stochastic Local Operations and Classical Communication)** transformations (invertible local operators for equivalence; general local matrices for post-selected probabilistic conversion).
   - A binary wire $E_{ab}(2) = |00\rangle_{ab} + |11\rangle_{ab}$ is an unnormalized **EPR/Bell pair** shared between parties $a$ and $b$, while the shared-bit diagonal $\Delta_S(q) = \sum_{i=1}^q |i\cdots i\rangle_S$ is an unnormalized **$|S|$-party GHZ state** of local dimension $q$.
   - Strassen's asymptotic spectrum $\Delta(\mathcal{T}_J)$ characterizes **asymptotic SLOCC convertibility**: $X^{\otimes n} \le Y^{\otimes (n + o(n))}$ iff $F(X) \le F(Y)$ for all spectral points $F$ (Christandl–Vrana–Zuiddam [9, 10]; Wigderson–Zuiddam [39]). Previously, the only known universal spectral points over $\mathbb{C}$ were the CVZ **quantum functionals** (built from von Neumann entropies maximized over moment/entanglement polytopes, recently shown by Sakabe–Doğan–Walter [32] to coincide with Strassen's support functionals for order-3 tensors).
   - **What this paper adds to quantum resource theory:** Over $\mathbb{C}$ (and in fact over *any* field), it constructs entirely new universal spectral points for arbitrary party counts $J$ whose EPR-pair valuations are **Euclidean distances** $\|x_a - x_b\|$ in arbitrarily high dimension $d$, and whose multipartite GHZ valuations are uniquely forced to be the **mean width** $W(S)$ of the parties' convex hull!
   - **Concrete quantum-information consequence:** For example, on $m$ parties arranged as vertices of a convex planar $m$-gon with pairwise distances $\|x_i - x_j\|$, the paper implies universal asymptotic SLOCC monotones where $1$ ebit between $i$ and $j$ has value $\|x_i - x_j\|$ while an $m$-party GHZ state has value $\tfrac{1}{2}\operatorname{per}(\text{polygon})$. This bounds asymptotic rates of **multipartite GHZ distillation / dilution** and **graph-state / EPR-network interconversion** under SLOCC (e.g., converting a graph of EPR pairs into GHZ states or other multipartite entangled states, extending [9] and [7]). Note, however, that these are **SLOCC** monotones (not general **LOCC** monotones, since SLOCC allows arbitrary non-unitary local contractions rather than trace-preserving quantum instruments; LOCC rate theory uses Nielsen/majorization and entanglement entropy, which is strictly finer than SLOCC).

2. **Free fermions, Clifford algebras, and 1+1D CFT asymptotics (methodological physics connection):**
   - The key algebraic engine forcing Euclidean/CAT(0) geometry (Theorem 4.1) is literally the **chiral free-fermion vertex superalgebra** $\psi(z) = \sum_{i \ge 0}(c_i z^i + a_i z^{-i-1})$ (citing Kac–Wang [16] and Meinrenken [19]). The crucial quadratic scaling $\sqrt{t^2 + u^2}$ comes directly from the **Cardy / Hardy–Ramanujan entropy law** of a 1D chiral free fermion: $S(H) = \log_2 D(H) \sim c\sqrt{H}$ with $A = \int_0^\infty \ln(1+e^{-x})\,dx = \pi^2/12$! This is an unexpected bridge between 2D conformal field theory / fermionic Fock space asymptotics and Strassen's tensor spectrum over arbitrary fields (even characteristic 2!).

3. **Matrix multiplication complexity and arithmetic circuits:**
   - The $n \times n$ matrix multiplication tensor $\langle n, n, n \rangle$ is a **triangle of three independent wires** $E_{12}(n) \otimes E_{23}(n) \otimes E_{31}(n)$ (Figure 1, right). In any Euclidean spectral plane, its price equals the perimeter $P$ of the triangle, whereas a single shared-label diagonal $\Delta_{\{1,2,3\}}(n)$ costs $P/2$ (Figure 1, left) — giving the trivial bound $\omega \ge 2$ on a single flat.
   - To break past $\omega = 2$ to the exact exponent **$\omega = 9/4$** (companion paper [27], formalized in `ExactExponent.lean`), OpenAI glues Euclidean half-planes along a spine into a **3-page CAT(0) spectral book** (see `SpectralBookTheorem.lean` and `DoublingTheorem.lean`), exploiting the CAT(0) curvature rigidity proved in Part I of this paper!
   - Companion papers also apply high-dimensional spectral flats to separate **Valiant's hierarchy** ($\mathrm{VF} \subsetneq \mathrm{VBP} \subsetneq \mathrm{VP} \subsetneq \mathrm{VNP}$), prove superpolynomial circuit lower bounds for the **permanent** and **Hamiltonian cycle**, pin down the logarithmic exponent of **finite Fourier transforms** and **integer multiplication**, and prove an exponential bound for **sunflowers** (the Erdős–Rado conjecture).

---

## 6. Evaluation of the Circulating "Hilbert Space Prior to Spacetime" Claim

> **Claim under evaluation:** *"If correct, OpenAI's new tensor geometry results suggest that distance, Euclidean geometry and curvature constraints can emerge from algebraic information laws. This lends some mathematical support to the hypothesis that Hilbert space is ontologically prior to spacetime."*

### Verdict: **Overstated** (first sentence partially supported with heavy caveats; second sentence **unsupported / category error**)

#### (1) What geometry the paper actually finds, and in which space
The paper does **not** find geometry in physical spacetime or in a quantum state space. Its geometry lives on the **set of party/site labels $J$** (where tensor indices are placed), endowed with the **wire-price metric** $d_F(a,b) = \log_2 F(E_{ab}(2))$ induced by a Strassen spectral point $F$ (and its metric completion/geodesic extension into a "spectral space").
- Specifically: Part I proves that *any* spectral space embeds into a complete geodesic **CAT(0)** (Alexandrov nonpositively curved) space (Theorem 4.3), that any normed plane realized by wire prices must be **Euclidean** (Lemma 4.2), and that on any Euclidean flat the multi-party diagonal price is the **mean width** $W(S)$ (Theorem 5.3).
- Parts II–III prove that Euclidean flats of **every** finite dimension $d \ge 1$ exist over every field $k$ (Theorem 1.2), and Section 6 extends this to **any** prescribed real Hilbert space $K$ (including uncountable-dimensional ones, Theorem 1.1).
- There is no Lorentzian signature, no time coordinate, no causal structure, no locality dynamics, no Einstein equations, and no preferred dimension (like $3$ or $3+1$).

#### (2) Does the geometry come from purely algebraic data, or does it presuppose Hilbert-space structure?
Here the two sentences of the claim must be separated sharply:
- **What genuinely emerges from pure algebra (supporting a qualified version of Sentence 1):** Metric structure ($d_F$), geodesics (Cor. 3.4), Euclidean norm rigidity (Lemma 4.2), and CAT(0) curvature (Theorem 4.3) genuinely emerge **without presupposing any inner product or Hilbert space**! They follow solely from Strassen's algebraic tensor axioms (restriction monotonicity, $\oplus$-additivity, $\otimes$-multiplicativity) over an **arbitrary field $k$**—including $\mathbb{F}_2$—via the integral exterior-algebra / free-fermion crossing identity (Theorem 4.1), whose $S(H) \propto \sqrt{H}$ state-counting asymptotics inject quadratic ($L^2$) geometry.
- **Why Sentence 2 commits a category error ("Hilbert space" equivocation):**
  1. **Wrong Hilbert space:** In Theorem 1.1 (*"Let $k$ be any field and $K$ any real Hilbert space"*), the real Hilbert space $K$ is **not** a quantum state Hilbert space $\mathcal{H} = \bigotimes_i \mathcal{H}_i$. It is an **externally prescribed geometric arena** into which index labels $x_1, \dots, x_r \in K$ are placed (it plays the role of *target space*, not quantum state space!).
  2. **No inner product on the tensor spaces:** The tensors themselves live in vector spaces over an arbitrary field $k$ (e.g., $\mathbb{F}_p$). There is no complex structure, no Hermitian inner product on states, no unitarity, no Born rule, and no quantum state $|\psi\rangle$. Far from showing that a *quantum* Hilbert space generates geometry, the theorem shows that Euclidean/CAT(0) valuation geometry arises from **field-independent multilinear algebra**, requiring no Hilbert space on states at all!
  3. **No emergence of a unique space:** Theorem 1.2 / 1.1 show that *every* Euclidean space $\mathbb{R}^d$ and *every* real Hilbert space $K$ embeds in the spectrum. This is a universality theorem about dual functionals on the tensor semiring, not the emergence of physical spacetime from a state.

#### (3) Does the paper itself make any physics or spacetime claim?
**No—none whatsoever.** A full-text search of all 86 pages shows:
- Zero occurrences of `spacetime`, `physics`, `gravity`, `holography`, `cosmology`, `ontology`, `emergent`, `LOCC`, or `SLOCC`.
- `physical` appears only 3 times, purely as a CS/routing metaphor ("physical alternatives", "physical slots", "physical modules" in §10).
- `quantum` appears once in the body—only in the literature review (§1.2, p. 3): *"Christandl, Vrana and Zuiddam constructed quantum functionals yielding spectral points over the complex field [10]."*—and in three bibliography titles ([7], [16], [32]).
- The paper explicitly states its own motivation and applications in the Abstract (p. 1) and Introduction (§1.2, p. 3):
  > *"Over any field, we assign costs to tensors with indices placed in a real Hilbert space so that a bit shared by two sites costs exactly their distance... Companion papers use these costs to compare tensors with the networks that produce them, yielding lower bounds for arithmetic circuits and an exponential bound on the size of sunflower-free set families."* (Abstract, p. 1)
  > *"The other papers in this collection use different aspects of this framework. Shared labels occur in the sunflower argument [29], and high-dimensional placements distinguish cuts of arithmetic computations [26]. Spectral comparison and network compression enter the circuit lower bounds [28]. Further applications concern Fourier transforms, integer multiplication on tapes, and matrix multiplication [25, 27, 30]."* (§1.2, p. 3)

#### (4) Comparison with real spacetime-from-entanglement physics

| Feature | Ryu–Takayanagi (2006) / Van Raamsdonk (2010) | Cao–Carroll–Michalakis (2017, *Space from Hilbert Space*) | OpenAI Tensor Spectrum Paper (2026) |
|---|---|---|---|
| **Starting object** | Specific holographic CFT state $\|\psi\rangle$ in AdS/CFT | Specific redundancy-constrained state $\|\psi\rangle \in \mathcal{H} = \bigotimes_i \mathcal{H}_i$ (complex Hilbert space + factorization) | The semiring of **all** finite tensors over an **arbitrary field** $k$ (no state, no inner product) |
| **How distance is defined** | Bulk geodesic/minimal-surface area $S(A)=\operatorname{Area}(\gamma_A)/4G_N$; Van Raamsdonk: more entanglement $\iff$ closer | Mutual-information metric $d(A,B) = -\ell\log(I(A:B)/I_0)$ + Multidimensional Scaling (MDS) | Wire valuation $d_F(a,b) = \log_2 F(E_{ab}(2))$ of a universal SLOCC monotone $F$ |
| **Entanglement–distance polarity** | **Inverse:** stronger entanglement $\implies$ *shorter* distance | **Inverse:** larger $I(A:B)$ $\implies$ *shorter* distance | **Direct (opposite):** an EPR wire $E_{ab}(2)$ has price *proportional* to $d(a,b)$ (larger distance = higher resource price / transport cost) |
| **Curvature / dynamics** | Hyperbolic AdS bulk; linearized Einstein equations from entanglement first law | Emergent spatial curvature; spatial linearized Einstein eqs. from entanglement perturbations | Universal **CAT(0)** nonpositive curvature of spectral wire spaces; **no dynamics, no time, no Einstein equations** |
| **Dimensionality** | Fixed by CFT/bulk duality | Emergent low dimension selected by MDS from state's correlation graph | **Every** finite dimension $d$ and **any** Hilbert space $K$ realized simultaneously |

#### Summary of Verdict
The first sentence of the claim captures a **real and genuinely surprising mathematical phenomenon**: pure algebraic tensor-restriction axioms over any field force metric, Euclidean-norm, and CAT(0) curvature constraints on asymptotic resource valuations (via free-fermion $S \sim \sqrt{H}$ asymptotics). However, extrapolating this to **"Hilbert space is ontologically prior to spacetime" is unsupported and rests on a terminological confusion**: the paper's "real Hilbert space" is the *target index-placement space* (not a quantum state space), its algebraic axioms require *no Hilbert space on states at all*, the paper makes *zero* spacetime or physics claims, its wire-distance polarity is *opposite* to entanglement-emergent-geometry programs (Van Raamsdonk, Cao–Carroll–Michalakis), and it constructs universal resource valuations rather than a dynamical physical spacetime.
