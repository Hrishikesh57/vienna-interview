# Superradiant laser: steady states and coherence decay

A numerical study of the resonant bad-cavity laser model of [Meiser et al., PRL 102, 163601 (2009)](https://arxiv.org/abs/0901.3105), developed from a Vienna interview preparation project. Python solves the closed second-order cumulant equations, compares their collective approximation, and computes the slow regression decay mode. The repository includes the model derivation, numerical tests, example data, and commands to regenerate the figures.

![Computed output power](results/reference/power.png)

## Run locally

Download the repository ZIP from GitHub's **Code → Download ZIP**, extract it, and open a terminal in the extracted directory. A normal checkout works as well. Use Python 3.14 for the validated environment; there is no GPU requirement.

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip install --no-deps --no-build-isolation .
python -m pytest -q
python -m superradiant_laser.main --output results/demo
```

On Windows, create the environment with `py -3.14 -m venv .venv` and activate it with `.venv\Scripts\Activate.ps1`. The remaining Python commands are the same. Native Windows execution has not been tested.

The output contains two 180 × 180 parameter landscapes, a 500-point pump scan, a linewidth cut, and `reference.json` with the parameters, source hashes, and dependency versions. Use `--quick` for 40 × 40 landscapes. Existing output directories are rejected to preserve previous runs. Choose another name for a new run.

## Run with Docker

```bash
docker build -t superradiant-laser .
mkdir -p results
docker run --rm --user "$(id -u):$(id -g)" \
  -v "$PWD/results:/output" superradiant-laser --output /output/docker-demo
```

These volume commands use a Linux/macOS shell. Docker Desktop users on Windows can supply an absolute host path instead. The image runs its tests during the build and uses an unprivileged user by default. On Linux with SELinux, add `:Z` to the bind-mount specification if needed. The Dockerfile was also exercised with Podman's Dockerfile-compatible builder; see [validation](docs/validation.md) for the actual environment.

## What to inspect

- [Model and numerical derivation](docs/model.md): assumptions, variable definitions, reduction to a quadratic, collective approximation, and linewidth conventions.
- [`model.py`](src/superradiant_laser/model.py): reference rates and the parameter object.
- [`solver.py`](src/superradiant_laser/solver.py): stationary moments, stable roots, regression eigenvalues, and scans.
- [`test_numerics.py`](tests/test_numerics.py): original-equation residuals, independent time integration, direct matrix eigenvalues, and limiting cases.
- [Recorded reference values](results/reference/reference.json) and [raw pump scan](results/reference/pump_scan.csv).

At $N=10^6$ and pump $w=728.191489\,\mathrm{s}^{-1}$, the recorded calculation gives:

| Quantity | Value |
|---|---:|
| Output power | $5.1631350\times10^{-11}\,\mathrm{W}$ |
| Inversion per atom | $0.50137762$ |
| Pair coherence | $0.12464982$ |
| Slow coherence decay rate | $1.8308207\times10^{-3}\,\mathrm{s}^{-1}$ |
| Single-pole ordinary-frequency FWHM | $0.58276833\,\mathrm{mHz}$ |

The computed decay rate is an angular-frequency HWHM for a single real pole. The Hz conversion divides that HWHM by $2\pi$; a full width has an additional factor of two. The JSON keeps these quantities separate. The plotted `linewidth` API value retains the inherited inverse-second decay convention.

## Scope and attribution

This is a reproduction and implementation study, not a new laser proposal. “Exact” in the inherited solver option means exact algebraic solution within the second-order closure. Detuning, unequal coupling, atomic motion, a full quantum density matrix, and pole-residue reconstruction of the complete spectrum are not implemented. The plots are recalculated from the equations; they are not digitized agreement tests against published figures. The source paper's plots and PDF are not bundled.

The cleanup preserves the model and parameters while improving root evaluation, input validation, packaging, automated checks, and data provenance. [Validation](docs/validation.md) records the tested commands. [Provenance](docs/provenance.md) distinguishes the earlier interview code from the November 2026 changes.
