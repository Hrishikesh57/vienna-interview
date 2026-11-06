# Superradiant Laser Modelling

[![Verification](https://github.com/Hrishikesh57/superradiant-laser/actions/workflows/verify.yml/badge.svg)](https://github.com/Hrishikesh57/superradiant-laser/actions/workflows/verify.yml)

A computational quantum-optics project by **Hrishikesh Sriman-Narayan**, reproducing the resonant bad-cavity laser model of [Meiser et al., *Physical Review Letters* 102, 163601 (2009)](https://arxiv.org/abs/0901.3105).

The code solves the closed second-order cumulant equations for equally coupled two-level atoms and one cavity mode. It calculates steady-state output power and correlations, compares the collective approximation, and evaluates slow coherence decay using the regression matrix.

![Calculated power landscape](reproducible/results/reference/power.png)

## Run the current version

The [reproducible package](reproducible/README.md) is the maintained entry point. It includes a headless command-line runner, pinned dependencies, tests, derivations and reference data. No GPU is needed.

```bash
git clone https://github.com/Hrishikesh57/superradiant-laser.git
cd superradiant-laser/reproducible
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip install --no-deps --no-build-isolation .
python -m pytest -q
python -m superradiant_laser.main --output results/demo
```

The command generates power/decay landscapes, a 500-point pump scan, a one-dimensional decay cut, and JSON containing inputs, versions and source hashes. Use `--quick` for smaller landscapes. Each run requires a fresh output directory.

From the repository root, the container route is:

```bash
docker build -t superradiant-laser ./reproducible
mkdir -p results
docker run --rm --user "$(id -u):$(id -g)" \
  -v "$PWD/results:/output" superradiant-laser --output /output/demo
```

The volume syntax is for Linux/macOS shells; add `:Z` to the mount on SELinux systems if needed. The Dockerfile was built and run with rootless Podman; native Docker Engine was unavailable during verification.

## Source paper

D. Meiser, J. Ye, D. R. Carlson and M. J. Holland, **“Prospects for a mHz-linewidth laser,”** *Physical Review Letters* **102**, 163601 (2009). [Published paper](https://doi.org/10.1103/PhysRevLett.102.163601) · [Open preprint, revised version](https://arxiv.org/abs/0901.3105v2).

The maintained calculation follows the paper’s resonant second-order moment equations, Eqs. (2)–(5), and compares the collective approximation in Eq. (6). The [model report](reproducible/docs/model.md) records the equations, assumptions and rate conventions. The package, numerical checks and generated scans are the software work presented here; the physical model comes from the cited paper.

## Calculation and verification

[The model report](reproducible/docs/model.md) defines the assumptions, variables and units and derives the stationary reduction. [The numerical tests](reproducible/tests/test_numerics.py) check the four original moment equations, direct complex regression eigenvalues, an independent time-dependent integration, and limiting/scaling behavior. **63 tests pass** in a fresh native virtual environment and in the container. The [validation record](reproducible/docs/validation.md) describes the environments and remaining checks.

The polynomial root and slow regression eigenvalue use cancellation-resistant evaluation. Invalid inputs and growing regression modes fail explicitly. The inherited “exact” option means exact algebraic solution of the closed moment equations; it is not a full many-body master-equation simulation.

The reported inverse-second decay rate is the angular-frequency HWHM for an isolated real pole. Ordinary-frequency widths in Hz require an explicit $2\pi$ conversion. [Reference JSON](reproducible/results/reference/reference.json) keeps decay rate, HWHM and FWHM in Hz separate. No digitized agreement with the source paper's figures or new laser proposal is claimed.

## Repository record

The maintained package is [`reproducible/src/superradiant_laser/`](reproducible/src/superradiant_laser/); [provenance](reproducible/docs/provenance.md) describes its relation to the earlier implementation. The root `paper/`, `presentation/`, `notebooks/`, `src/` and `tests/` preserve earlier study notes and scripts, including historical interpretations superseded by the current model report. The [original README](docs/history/README-2026-04.md) is retained. The maintained calculation runs from its documented equations and parameters; it does not require the archived presentation artifacts or source-paper figures.
