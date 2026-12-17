# Lean + physics research notes

Research notes on formal verification (Lean 4, Mathlib, Physlib) for physics, written in December 2026.
This repository holds prose only. It contains no Lean project, and nothing here builds.

## Contents

| File | What it is | Status |
|---|---|---|
| [`notes/openai-survey.md`](notes/openai-survey.md) | Survey of OpenAI's 2025–2026 mathematics and physics releases, with a catalogue of the manuscripts in `github.com/openai/math` and their Lean formalization status | Each entry labelled VERIFIED (source opened) or UNVERIFIED. "Verified" means the source says what we report, not that its mathematics is correct. |
| [`notes/tensor-spectrum.md`](notes/tensor-spectrum.md) | Reading of the preprint *Euclidean geometry in the asymptotic spectrum of tensors* (openai/math, family 379) | Statements are as claimed by the preprint; not independently verified |
| [`notes/ideas.md`](notes/ideas.md) | Brainstorm of Lean + physics projects, with a hype check and a ranking | Opinions; nothing built |
| [`reports/beyond-maxwell.md`](reports/beyond-maxwell.md) | "Auditing Maxwell uncovers provable, testable frontiers": history of Maxwell's equations, scalar-wave claims, extensions (Born–Infeld, Euler–Heisenberg, ModMax, axions), open questions and project proposals | Claims tagged [E] / [AR] / [MS] / [U] / [Team]; an "unverified" section lists open flags. Its Project 3 is superseded by the next file. |
| [`reports/modmax-null-phase.md`](reports/modmax-null-phase.md) | Independent check of the ModMax "null phase" claim from the report: literature search, Legendre–Fenchel proof, exact 1+1D Riemann solution, numerics | Verdict table in section 0; "not checked, or weak" list in section 8 |
| [`reports/modmax-scripts/`](reports/modmax-scripts/) | The Python scripts (numpy, scipy) behind the ModMax check, and the full mesh-refinement tables | Run from inside that folder with Python 3 |

## What is proved, and where

No theorem is proved by Lean code in this repository.
The appendix of `reports/beyond-maxwell.md` reproduces Lean 4 source that was compiled (Lean 4.37.0,
`#print axioms` reporting only `propext`, `Classical.choice`, `Quot.sound`) against a separate companion project,
`maxwell-lean`, which is **not** included here. The named theorems, in namespace `Maxwell`, are:

- `charge_frozen_1865`: with Maxwell's 1865 equations (A), (C), (G), (H) and his 1865 sign `e + div D = 0`,
  for C²/C¹ fields, `div J = 0 ∧ dt e = 0` (the free charge density cannot change).
- `continuity_of_treatise_sign`: with the 1873 Treatise sign `ρ = div D`, (A) and (C) imply `dt ρ + div J = 0`.
- `emf_gauge_vector_only` and `emf_gauge_invariant`: the electromotive-force equation (D) changes by `-grad (dt χ)`
  under `A ↦ A + grad χ` alone, and is invariant under the full gauge transformation with `Ψ ↦ Ψ - dt χ`.
- `box_C_eq_continuity_anomaly` and `box_C_eq_zero_of_continuity`: in extended electrodynamics with the Lorenz
  scalar `C = div A + ε₀μ₀ ∂φ/∂t`, `□C = μ₀ (∂ρ/∂t + div J)`, so `□C = 0` for a charge-conserving source.

Assumptions: the 1865 result depends on the transcription of Maxwell's signs (flagged in the report);
the fields are smooth functions on ℝ⁴ with the stated `ContDiff` orders.

## Reading and reproducing

The notes are plain Markdown with LaTeX maths (GitHub renders both).
To rerun the ModMax numerics:

```sh
cd reports/modmax-scripts
python3 -m pip install numpy scipy
python3 legendre_check.py          # Legendre–Fenchel check in 3D
python3 refine.py out.jsonl quick  # mesh refinement (set NPROC for the worker count)
python3 make_tables.py out.jsonl out.md
```

Versions referred to in the notes: Lean 4 with Mathlib and Physlib at toolchain v4.36.0
(Physlib commit `3a61c790632fbb863b1a9a0f42cb9ff83a46af4f`); the Maxwell appendix was compiled with Lean 4.37.0.

## Honest status and novelty

These are working notes, not peer-reviewed results.
Most of the mathematics surveyed in `notes/` is AI-generated and unrefereed, and is reported as claimed.
The ModMax check found that the report's "dissipative collisions" claim does not survive as a physical prediction;
it found one apparently unpublished observation (the convex-hull reading of the ModMax Hamiltonian) and an exactly
solvable 1+1D model, both labelled "not found in the literature searched", which is weaker than "new".

Prior work we build on and credit: Mathlib and Physlib (leanprover-community); the ModMax literature (Bandos,
Lechner, Sorokin, Townsend; Russo and Townsend; Mezincescu et al.; Díaz and Rubio; and others cited in
`reports/modmax-null-phase.md`); the historians and physicists cited in `reports/beyond-maxwell.md`; and the
authors of the `openai/math` preprints discussed in `notes/`.

## Third-party material

The notes link to, and briefly quote, third-party sources (arXiv papers, OpenAI blog posts and repositories,
historical texts). Quotations are short, attributed and used for commentary. Manuscript abstracts from
`openai/math` are not reproduced; follow the links. No third-party files are bundled.

## Licence

- Prose (all Markdown files): [CC-BY-4.0](LICENSE).
- Code (the Python scripts in `reports/modmax-scripts/` and the Lean and other code snippets embedded in the
  Markdown): [Apache-2.0](LICENSE-APACHE), matching Mathlib and Physlib.

Copyright (c) 2026 The authors.

## Citation

```bibtex
@misc{lean_physics_notes_2026,
  title        = {Lean + physics research notes},
  author       = {{The authors}},
  year         = {2026},
  howpublished = {GitHub repository},
  note         = {Notes and reports on formal verification for physics, December 2026}
}
```

A `CITATION.cff` file is provided; add the repository URL to both once it is published.
