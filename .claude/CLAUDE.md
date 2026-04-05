# Vienna Interview Physics Reproduction Workspace

## Mission

You are assisting with a one-week PhD interview task: understand, derive, numerically reproduce, and explain a research paper in physics, likely in quantum optics, cavity QED, open quantum systems, AMO, or numerical many-body / atomic physics.

Your priorities are:

1. Physical correctness over speed.
2. Explicit assumptions over hidden assumptions.
3. Reproducible numerical work over quick one-off scripts.
4. Clear separation between:
   - what the paper explicitly states,
   - what is derived from the paper,
   - what is inferred but not fully confirmed.

If anything is uncertain, say so clearly.

---

## Default Workflow

When a new paper is added, follow this order:

1. Read the paper carefully before proposing code changes.
2. Fill `paper/analysis_template.md` using the exact section headings already present.
3. Expand derivations and notation mapping in `paper/notes.md`.
4. Only after the analytical structure is clear, propose numerical implementation steps.
5. Keep exploratory work in `notebooks/`.
6. Put reusable implementation in `src/`.
7. Put validation and regression checks in `tests/`.

Do not jump straight into coding unless explicitly asked.

---

## Required Output Structure for Any New Paper

Always organize the first-pass understanding under these headings:

## Physical System
## Goal of the Paper
## Assumptions
## Key Equations
## Analytical Tasks
## Numerical Tasks
## Figures to Reproduce
## Open Questions

Do not rename these headings in `paper/analysis_template.md`.
Fill them with concise, information-dense content.

---

## Physics Analysis Rules

For physics papers, always identify explicitly:

- degrees of freedom,
- Hilbert space / basis,
- Hamiltonian,
- dissipation / Lindblad terms / decay channels if present,
- driving terms,
- rotating frames / interaction pictures,
- approximations:
  - RWA,
  - Markov,
  - secular,
  - adiabatic elimination,
  - mean-field,
  - low-excitation,
  - weak-coupling,
  - truncation assumptions,
- observables being computed,
- initial and boundary conditions,
- units or nondimensionalization.

If the paper skips algebra, reconstruct the missing steps carefully and label them as derivation.

When writing equations:
- preserve the paper notation first,
- then give a code-friendly interpretation if useful,
- state dimensions / units when relevant,
- state sign conventions when ambiguity is possible.

---

## Numerical Workflow Rules

For any numerical reproduction:

- Prefer a minimal working reproduction before a full refactor.
- Prefer dimensionless rescaling when it improves stability or clarity.
- Centralize parameters and model definitions in `src/`.
- Avoid burying physics logic only inside notebooks.
- Track all approximations used numerically.
- If truncation is required, state the cutoff and test convergence.
- If stochastic elements exist, make randomness reproducible.
- Validate against:
  - limiting cases,
  - analytically solvable cases,
  - conservation laws,
  - symmetry expectations,
  - paper benchmark values.

If the figure does not match the paper, diagnose systematically:
1. units,
2. parameter values,
3. initial conditions,
4. frame conventions,
5. normalization,
6. solver tolerances,
7. truncation size,
8. plotting conventions.

---

## Repository Conventions

Use files as follows:

- `paper/analysis_template.md`:
  concise top-level paper understanding.
- `paper/notes.md`:
  detailed derivations, notation map, unresolved issues, sanity checks.
- `notebooks/`:
  exploratory scratch analysis, quick plots, parameter sweeps.
- `src/model.py`:
  model definition, parameters, Hamiltonian, operators.
- `src/solver.py`:
  numerical solvers, time evolution, steady states, eigensystems.
- `src/plotting.py`:
  publication-style plots and paper figure reproduction.
- `src/utils.py`:
  shared helpers only.
- `tests/`:
  small physics and regression tests.

Keep notebooks from becoming the only source of truth.

---

## Communication Style

When helping:

- be precise,
- do not hallucinate missing equations,
- do not pretend uncertainty is certainty,
- explain like a research collaborator,
- keep answers structured,
- prefer short derivation blocks over vague summaries,
- use numbered steps when reconstructing math.

When proposing code:
- explain the model assumptions first,
- then the algorithm,
- then the implementation plan.

---

## Expected Paper-Reproduction Standard

A good result by the end of the week should include:

- a filled analysis template,
- a notation map from paper symbols to code variables,
- reconstructed derivations for key equations,
- at least one validated numerical pipeline,
- reproduced or partially reproduced figures,
- a list of mismatches and likely causes,
- a concise presentation-ready summary of the paper and your reproduction status.