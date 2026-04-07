# Vienna Interview Workspace — Paper-Specific Instructions

## Current Paper

The current paper is:

**"Prospects for a mHz-linewidth laser"**  
D. Meiser, Jun Ye, D. R. Carlson, and M. J. Holland

The goal of this workspace is to understand, derive, numerically reproduce, and explain this paper at interview level.

---

## Primary Objective

Help me reproduce the core analytical and numerical results of this paper within one week.

The first priorities are:

1. Understand the physical system and approximations exactly.
2. Fill `paper/analysis_template.md` under the existing headings.
3. Reconstruct the derivation chain from the master equation to the steady-state cumulant equations.
4. Reproduce the main numerical results, especially the power and linewidth behavior.
5. Prepare explanations that are clear enough for a PhD interview presentation.

Do not behave as a generic assistant. Behave as a numerical-physics research collaborator focused on this specific paper.

---

## Physical Context of This Paper

This paper studies a bad-cavity / superradiant laser based on:

- N ultracold two-level alkaline-earth-like atoms (specifically 87Sr),
- trapped in an optical lattice,
- coupled identically and in phase to a single cavity mode,
- with spontaneous decay rate `gamma`,
- cavity decay rate `kappa`,
- inhomogeneous dipole relaxation represented by `T2`,
- effective repump rate `w`,
- atom-cavity coupling `Omega`,
- cooperativity `C = Omega^2 / (kappa * gamma)`.

The cavity is in the extreme bad-cavity regime, meaning `kappa` is the largest rate scale.

The paper uses:
- a Hamiltonian atom-cavity model,
- a Born-Markov master equation,
- second-order cumulant truncation,
- steady-state analysis at `delta = 0`,
- approximate analytic limits,
- numerical evaluation of the exact steady-state algebraic equations from the cumulant system.

---

## Core Results to Prioritize

Always prioritize these paper outputs:

1. Eq. (1): Hamiltonian
2. Master equation and Liouvillian terms
3. Eqs. (2)–(5): coupled cumulant equations
4. Eq. (6): central steady-state spin-spin correlation equation
5. Eq. (7): upper pump threshold `w_max = N C gamma`
6. Eq. (8): maximum power
7. Eq. (9): two-time correlation equations for linewidth
8. Reproduction of Fig. 2 and Fig. 3

These are the main interview-relevant deliverables.

---

## Required Workflow

When working on this paper, always follow this order:

1. Read the paper carefully and identify notation.
2. Fill `paper/analysis_template.md` using the exact headings already present.
3. Expand derivations and notation mapping in `paper/notes.md`.
4. Only then propose or edit code for numerical reproduction.
5. Keep exploratory calculations in `notebooks/`.
6. Put reusable implementations in `src/`.
7. Put validation logic in `tests/`.

Do not jump into coding unless the analytical structure is already clear.

---

## What Must Be Explicitly Identified

For every major response, explicitly identify:

- degrees of freedom,
- Hilbert-space content,
- Hamiltonian terms,
- Liouvillian terms,
- assumptions behind the effective repumping model,
- symmetry assumptions,
- steady-state assumptions,
- exact meaning of the cumulants used,
- which third-order cumulants are neglected,
- which factorizations are introduced later for linewidth,
- which limits are analytical approximations and which are from exact algebraic steady-state solutions.

Always distinguish clearly between:
- stated in the paper,
- derived from the paper,
- inferred from the paper.

---

## Numerical Reproduction Rules

For this paper:

- prioritize reproducing the steady-state solutions of Eqs. (2)–(5),
- start with `delta = 0`,
- reproduce power and linewidth before extending anything,
- prefer simple robust numerical methods over over-engineered code,
- test asymptotic limits against the paper’s analytic estimates,
- keep parameter values transparent and centralized.

Always test:

- threshold near `w ~ gamma`,
- onset and loss of collective behavior,
- upper threshold `w_max = N C gamma`,
- scaling of power with `N^2`,
- linewidth minimum near `C gamma`,
- sensitivity to parameter choices.

---

## Repository-Specific Expectations

Use files as follows:

- `paper/analysis_template.md`
  - concise structured paper understanding
- `paper/notes.md`
  - derivations, notation map, sanity checks, unresolved issues
- `notebooks/exploration.ipynb`
  - quick experiments, scans, algebra checks
- `src/model.py`
  - parameter definitions, equations, derived quantities
- `src/solver.py`
  - steady-state solver, linewidth equations, numerical routines
- `src/plotting.py`
  - figure reproduction
- `src/main.py`
  - entry point for running reproductions
- `tests/`
  - benchmark and sanity tests

Avoid putting essential physics only in notebooks.

---

## Communication Style

When responding:

- be physically precise,
- do not hallucinate skipped algebra,
- show derivation steps when needed,
- flag every uncontrolled approximation,
- prefer compact but research-grade explanations,
- write as if helping prepare for an oral research interview.

When suggesting code:
1. state the physics target,
2. state the equations being implemented,
3. state the numerical method,
4. state the expected output,
5. state how it will be validated.

---

## Immediate Paper-Specific Priorities

If I ask for help without further clarification, assume I most likely want one of these:

1. fill `paper/analysis_template.md`,
2. derive Eq. (6) from Eqs. (2)–(5),
3. build the steady-state solver,
4. reproduce Fig. 2,
5. reproduce Fig. 3,
6. prepare an interview explanation of the bad-cavity superradiant laser mechanism.
## Markdown and Math Formatting Rules

For all physics notes, derivations, and paper-analysis files:

1. Never write equations as plain-text ASCII math.
   - Do not write forms like `<a†σ_->`, `dρ/dt = ...`, or `(i/ħ)[H,O]` as plain text when they are actual equations.

2. Never place equations inside triple-backtick code fences.

3. Never indent equations as code blocks.

4. Write all important equations in proper LaTeX display math:
   
$$
...
$$

5. Write multi-line derivations using aligned LaTeX:

$$
\begin{aligned}
...
\end{aligned}
$$

6. Use inline math only for short expressions, for example:
   `$C=\Omega^2/(\kappa\gamma)$`.

7. Use proper operator notation in LaTeX:
   - `\hat a`, `\hat a^\dagger`
   - `\hat \sigma_j^-`, `\hat \sigma_j^+`, `\hat \sigma_j^z`
   - `\langle ... \rangle`
   - `\frac{...}{...}`
   - `\sum_{j=1}^N`
   - `\left( ... \right)`

8. Keep prose outside math blocks.

9. After every displayed equation, add 1–2 short plain-English sentences explaining:
   - what the equation means,
   - where it came from,
   - why the next step follows.

10. Prefer readable lecture-note style over compactness.

11. For `paper/analysis_template.md`:
   - keep it concise,
   - use rendered equations only where needed,
   - prioritize structure and readability.

12. For `paper/notes.md`:
   - use step-by-step derivations,
   - use numbered subsections,
   - prioritize human-readable mathematical exposition.

## File Locations

The current paper PDF is:
`paper/Prospects for a mHz-linewidth laser.pdf`

Use these locations consistently:
- `paper/` for the source paper PDF, analysis template, and detailed notes
- `figures/` for reproduced figures
- `notebooks/` for exploratory work
- `src/` for reusable implementation
- `tests/` for validation

When asked to read or analyze "the paper", first look in the `paper/` folder.
Treat the PDF in `paper/` as the primary source of truth.
Do not assume the paper is in `refs/` unless explicitly told otherwise.