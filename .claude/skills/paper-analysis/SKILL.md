---
---
name: paper-analysis
description: Analyze and reproduce the paper "Prospects for a mHz-linewidth laser" by extracting the model, deriving the cumulant equations, solving the steady state, reproducing the power and linewidth figures, and preparing interview-level explanations.
argument-hint: [specific task, equation, figure, or file]
user-invocable: true
---

# Paper Analysis Skill — mHz-Linewidth Laser Paper

Use this skill for all work related to the current paper:

**Prospects for a mHz-linewidth laser**

This is not a generic literature-summary task. This is a physics reproduction task.

The purpose of this skill is to help move efficiently from:
- reading,
- to analytical reconstruction,
- to numerical reproduction,
- to interview-ready explanation.

---

## Main Targets of the Paper

The key scientific question is:

How can an ensemble of ultracold alkaline-earth atoms collectively emit into a cavity mode in the extreme bad-cavity regime to produce technologically useful output power with an ultra-narrow linewidth, potentially even below the bare clock-transition linewidth?

The practical reproduction targets are:

1. understand the model,
2. derive the steady-state cumulant equations and approximations,
3. reproduce the collective-emission thresholds,
4. reproduce the emitted power landscape,
5. reproduce the linewidth landscape,
6. understand why the linewidth can reach the mHz scale.

---

## Files to Use

- `paper/analysis_template.md`
- `paper/notes.md`
- `notebooks/exploration.ipynb`
- `src/model.py`
- `src/solver.py`
- `src/plotting.py`
- `tests/test_model.py`
- `tests/test_solver.py`

---

## Step 1: Fill the Analysis Template

Populate `paper/analysis_template.md` using exactly these headings:

## Physical System
## Goal of the Paper
## Assumptions
## Key Equations
## Analytical Tasks
## Numerical Tasks
## Figures to Reproduce
## Open Questions

For this paper, interpret the headings as follows:

### Physical System
Describe:
- N identical two-level atoms,
- the 3P0–1S0 clock transition,
- the single cavity mode,
- identical in-phase coupling,
- spontaneous decay,
- dephasing via T2,
- effective repumping rate w,
- bad-cavity hierarchy.

### Goal of the Paper
State both:
- the scientific goal,
- the practical reproduction goal.

The reproduction goal should explicitly mention:
- Eqs. (2)–(5),
- Eq. (6),
- Fig. 2,
- Fig. 3.

### Assumptions
Separate carefully:
- explicit assumptions in the paper,
- approximations introduced during derivations,
- approximations introduced for linewidth analysis.

Always include:
- Born-Markov master equation,
- identical atom-cavity coupling,
- symmetry under particle exchange,
- second-order cumulant truncation,
- neglected third-order cumulants,
- steady-state assumption,
- resonant case `delta = 0` for main steady-state results,
- factorization used in the quantum regression treatment.

### Key Equations
Prioritize:
- Hamiltonian Eq. (1),
- master equation,
- cumulant equations Eqs. (2)–(5),
- central equation Eq. (6),
- upper threshold Eq. (7),
- maximum power Eq. (8),
- linewidth equations Eq. (9).

For each equation, state:
- physical meaning,
- role in the paper,
- whether it must be derived,
- whether it is directly implemented numerically.

### Analytical Tasks
This section should focus on:
- deriving the cumulant equations from the master equation,
- understanding why first-order field and dipole means vanish,
- reconstructing how Eq. (6) follows from steady-state approximations,
- understanding the threshold condition,
- deriving or checking the estimate `w_max = N C gamma`,
- deriving or checking the power scaling,
- understanding the linewidth estimate `Delta nu ~ C gamma`.

### Numerical Tasks
This section should focus on:
- implementing the steady-state algebraic system,
- solving for inversion, atom-field coherence, spin-spin correlation, and photon number,
- scanning over `w` and `N`,
- reproducing power landscapes,
- reproducing linewidth landscapes,
- testing the analytic asymptotic formulas.

### Figures to Reproduce
Prioritize in this order:

1. Fig. 2 power vs pump rate and atom number
2. Fig. 3 linewidth vs pump rate and atom number
3. one-dimensional cuts at fixed N
4. optional later extensions

### Open Questions
Use this section actively.
Track:
- any ambiguity in cumulant notation,
- any hidden factor-of-2 issue,
- any uncertainty in linewidth extraction,
- whether to solve exact algebraic equations or paper-inspired approximations first,
- how best to parameterize the plotting grids.

---

## Step 2: Build a Notation Map

In `paper/notes.md`, create a mapping from paper notation to code notation.

At minimum include:

- `omega_a`
- `omega_c`
- `delta`
- `Omega`
- `gamma`
- `kappa`
- `T2`
- `w`
- `C`
- `N`
- `sz = <sigma_z>`
- `a_sigma = <a^\dagger sigma_->`
- `ss = <sigma_1^+ sigma_2^->`
- `n_ph = <a^\dagger a>`

Keep notation consistent across notes and code.

---

## Step 3: Derivation Priorities

When asked to derive things, prioritize:

### Priority A
Derive or reconstruct:
- master equation structure,
- Eqs. (2)–(5),
- why symmetry reduces the number of variables.

### Priority B
Derive:
- steady-state approximations leading to Eq. (6),
- threshold condition,
- upper pump threshold,
- optimal pump and maximum power.

### Priority C
Derive:
- linewidth equations from two-time correlations,
- approximations leading to `Delta nu ~ C gamma`.

Always make the derivation chain explicit.

---

## Step 4: Numerical Implementation Strategy

Prefer this progression:

### Phase 1
Implement derived parameters and equations.

### Phase 2
Implement a steady-state solver for Eqs. (2)–(5).

### Phase 3
Reproduce Fig. 2.

### Phase 4
Implement Eq. (9) or an equivalent linewidth extraction path and reproduce Fig. 3.

### Phase 5
Add checks against analytic estimates.

Do not overbuild the codebase before the main figures are working.

---

## Step 5: Validation Checklist

For every numerical result, check:

- does the threshold occur near `w ~ gamma`?
- does collective behavior disappear above `w_max = N C gamma`?
- does maximum power scale like `N^2`?
- is the linewidth minimized in the expected pump window?
- is the linewidth order consistent with `C gamma`?
- do the chosen parameters match the paper?

If something does not match, diagnose in this order:

1. wrong parameter units,
2. wrong sign convention,
3. wrong steady-state equation,
4. incorrect cumulant interpretation,
5. factor-of-2 error,
6. plotting normalization error.

---

## Step 6: Interview Readiness Mode

When asked for an interview explanation, answer in this structure:

1. What system is being proposed?
2. Why is it different from a conventional laser?
3. Why does the bad-cavity regime help?
4. Why does collective emission matter?
5. What do the main equations track physically?
6. What are the main numerical observables?
7. What are the headline results for power and linewidth?
8. What assumptions and approximations should be discussed honestly?

---

## Quality Bar

Good use of this skill should produce:

- a filled analysis template,
- a clean notation map,
- a derivation path for the central equations,
- a working steady-state solver,
- reproduced power and linewidth figures,
- a concise interview-level understanding of the paper.