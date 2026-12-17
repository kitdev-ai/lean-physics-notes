# Release notes: preparing the public repository

## Proposed name and description

- **Name:** `lean-physics-notes`
- **Description:** Research notes on Lean 4 formal verification for physics: AI-math survey, Maxwell audit, ModMax null-phase check.
- **Topics:** `lean4`, `mathlib`, `physlib`, `formal-verification`, `mathematical-physics`, `electromagnetism`,
  `nonlinear-electrodynamics`, `modmax`, `ai-for-math`, `research-notes`

## Included

- `notes/openai-survey.md`, `notes/tensor-spectrum.md`, `notes/ideas.md`: the existing notes, each with a status banner.
- `reports/beyond-maxwell.md`: the "Beyond Maxwell" report. A status banner records the claim labels and that
  Project 3 (ModMax collisions) is superseded by the check below.
- `reports/modmax-null-phase.md`: the ModMax null-phase verdict, with links fixed to the new layout.
- `reports/modmax-scripts/`: 20 small Python scripts (numpy, scipy only; about 90 KB total; they import only each
  other) and `refinement_results.md`, which the verdict cites for its tables. Included because the verdict's
  numbers depend on them.
- `LICENSE` (CC-BY-4.0, for prose), `LICENSE-APACHE` (Apache-2.0, for code), `CITATION.cff`, README, and a CI workflow.

## Changed or removed, and why

- **Manuscript abstracts removed from `notes/openai-survey.md` (752 lines).** The catalogue reproduced each
  `openai/math` abstract verbatim. Those are third-party text with no licence we could confirm, and 752 of them is
  not a short quotation. Titles, dates, links and our verification labels remain; a note in section 4 explains.
  The 31 summaries in section 5 (archived directories) are our own wording and were kept.
- **Machine-setup details removed from `notes/ideas.md`.** The "hardware and agent setup" section named the GPU
  size and the specific local and hosted models used. It is replaced by a generic "assumed resources" paragraph,
  and per-idea feasibility lines now refer to "a GPU", "high-volume proof agents" and "stronger models".
- **Local paths removed from `reports/beyond-maxwell.md`.** Two references to a local checkout of the companion
  Lean project now say "the companion `maxwell-lean` project (not included in this repository)".
- **Local tooling note removed from `reports/modmax-null-phase.md`** ("run with the scratch venv python").

## Licence findings

- All prose is the authors' own except short, attributed quotations used for commentary (arXiv papers in the
  ModMax verdict, OpenAI posts and preprints in the notes, historical texts in the report). Longest quotes are a few
  sentences; acceptable as quotation, in our reading.
- Bundled code is the authors' own; licensed Apache-2.0. The Lean snippets in the Maxwell appendix import a
  companion project and Mathlib (Apache-2.0); they are reproduced as text only.
- No third-party files are bundled. LICENSE texts were taken from the standard CC-BY-4.0 legalcode and the
  Apache-2.0 text shipped with the OS.

## CI

There is no Lean project in this repository, so the workflow has no `lean-action` / `lake build` step (the checklist
item assumed one). It checks for local absolute paths, for `sorry` in ```` ```lean ```` code blocks outside comments,
and that the Python scripts compile.

## Open questions for the owner

1. **Companion Lean project.** The Maxwell appendix theorems compile only against `maxwell-lean`. Should this
   repository link to it once it is public (and say which commit), or should the appendix be dropped here?
2. **OpenAI abstracts.** If `openai/math` turns out to carry a permissive licence, the abstracts could be restored
   with attribution. We did not check that licence online.
3. **AI-generated subject matter.** The survey reports many extraordinary claims (Navier–Stokes blowup, Yang–Mills
   existence, refutations of famous conjectures) as claimed by their source. Banners say so; consider whether you
   want that survey public at all, since readers may quote it out of context.
4. **Authorship line.** Everything says "The authors". Decide whether to name authors in `CITATION.cff` and the
   README before publication, and add the repository URL there.
5. **Git history (must resolve before publishing).** Earlier commits on this branch still contain the verbatim
   abstracts and the machine-setup section, and commit metadata carries a personal author name. Publish from a
   fresh single-commit history (for example an orphan branch with this tree), not from the existing history.
6. **Dates.** The material is dated December 2026 and the ModMax verdict says "checked 2026-12-17"; fine to keep.
