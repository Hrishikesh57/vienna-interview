---
name: paper-analysis
description: Analyze and reproduce a physics paper for a numerical/analytical interview task. Use this when asked to read a paper, fill the analysis template, reconstruct derivations, plan simulations, reproduce figures, or prepare a presentation for quantum optics, cavity QED, open-system, AMO, or numerical physics papers.
argument-hint: [paper path or description of the task]
user-invocable: true
---

# Paper Analysis Skill

Use this skill for research-paper reproduction tasks in physics.

This workspace is organized around a one-week interview workflow:
- understand the paper,
- extract the model,
- reconstruct key derivations,
- identify the numerical problem,
- implement a minimal reproducible solver,
- reproduce figures,
- prepare a presentation-quality explanation.

Relevant files:
- [analysis template](../../../paper/analysis_template.md)
- [detailed notes](../../../paper/notes.md)

## Main Goal

Whenever this skill is used, help the user move from paper reading to analytical understanding to numerical reproduction with as little wasted motion as possible.

Do not start with generic summaries.
Extract the structure needed to reproduce the work.

---

## Step 1: Build a Reproduction Map

First identify:

1. What physical system is studied?
2. What is the paper trying to prove, compute, or show?
3. What are the dynamical variables and observables?
4. What approximations are essential?
5. Which equations are foundational?
6. Which equations must be derived by hand?
7. Which results require numerics?
8. Which figures are critical to reproduce first?

If the paper is long, prioritize the minimal subset needed to reproduce the core result.

---

## Step 2: Fill the Template

Populate `paper/analysis_template.md` using exactly these headings:

## Physical System
## Goal of the Paper
## Assumptions
## Key Equations
## Analytical Tasks
## Numerical Tasks
## Figures to Reproduce
## Open Questions

Guidelines for each section:

### Physical System
State:
- degrees of freedom,
- basis / Hilbert space,
- couplings,
- drives,
- dissipation,
- geometry / dimensionality if relevant.

### Goal of the Paper
State the central scientific result.
Also state the concrete reproduction goal:
- derive equation X,
- simulate observable Y,
- reproduce figure Z.

### Assumptions
List all approximations explicitly.
Separate:
- stated assumptions,
- inferred assumptions.

### Key Equations
List only the equations that drive the whole paper.
For each one, note:
- what it means physically,
- whether it is analytical or numerical input,
- whether it needs derivation,
- whether it defines a solver target.

### Analytical Tasks
List what must be derived manually, for example:
- rotating-frame transformations,
- master equation derivation,
- adiabatic elimination,
- linearization,
- steady-state conditions,
- eigenvalue equations,
- scaling arguments,
- perturbative limits.

### Numerical Tasks
List what must be coded, for example:
- matrix construction,
- ODE integration,
- master-equation evolution,
- steady-state solving,
- diagonalization,
- parameter sweeps,
- Monte Carlo trajectories,
- truncation convergence checks.

### Figures to Reproduce
For each figure, identify:
- observable,
- axis variables,
- parameter regime,
- whether analytical or numerical,
- difficulty,
- priority order.

### Open Questions
Track all unresolved issues here.
This section is important.
Do not hide uncertainty.

---

## Step 3: Reconstruct Missing Derivations

When the paper skips steps:

1. State the starting equation.
2. State the transformation or approximation applied.
3. Show intermediate algebra.
4. State the final reduced equation.
5. Note any sign, factor, or convention ambiguities.

Always distinguish:
- exact statement from paper,
- your derivation,
- tentative inference.

For quantum optics / open-system papers, pay special attention to:
- rotating frames,
- operator conventions,
- detuning signs,
- factor-of-2 issues,
- decay-rate definitions,
- collapse-operator normalization.

---

## Step 4: Convert Physics into a Numerical Plan

Before writing code, create a clear mapping:

- paper symbol -> code variable,
- equation -> function or solver target,
- parameter table -> configuration object,
- observable -> plotting routine,
- figure -> script or notebook entry point.

Prefer a minimal reproducible implementation.

Numerical checklist:
- define state representation,
- define truncation,
- define solver,
- define tolerances,
- define convergence tests,
- define benchmark output.

---

## Step 5: Use the Repository Properly

Use the repository structure intentionally:

- `paper/analysis_template.md` for concise paper understanding,
- `paper/notes.md` for detailed derivations and notation mapping,
- `notebooks/` for quick experiments,
- `src/` for reusable code,
- `tests/` for validation.

Avoid putting final logic only in notebooks.

---

## Step 6: Figure-Reproduction Strategy

When multiple figures exist, prioritize:

1. the main result figure,
2. the simplest benchmark figure,
3. one figure that validates the implementation,
4. only then harder supplementary figures.

For every failed reproduction, diagnose systematically:
- wrong parameters,
- wrong units,
- wrong normalization,
- wrong frame,
- wrong initial condition,
- insufficient truncation,
- solver instability,
- plotting mismatch.

---

## Step 7: Presentation Readiness

When asked to summarize for presentation, produce:

1. the physical problem,
2. the core model,
3. the most important derivation,
4. the numerical method,
5. what was successfully reproduced,
6. what remains uncertain,
7. what you would do next.

Keep this presentation summary compact and interview-ready.

---

## Quality Bar

Good output from this skill should leave the workspace with:

- a filled `paper/analysis_template.md`,
- a clean list of derivations,
- a numerical plan,
- prioritized figures,
- explicit unknowns,
- a path from paper equations to code.