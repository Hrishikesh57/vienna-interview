# Validation record — 5 November 2026

## Native environment

A fresh virtual environment was created without global site packages. The installed versions were CPython 3.14.8, NumPy 2.4.6, SciPy 1.16.2, Matplotlib 3.10.8 and pytest 9.0.3 on Linux x86_64. The pinned requirements include transitive Python dependencies. Use the installation and run commands in the repository README; choose a fresh output directory for each run.

63 tests passed. These include original-equation residuals, direct complex regression eigenvalues, high-pump behavior, peak-power scaling, input validation, and an independent Radau integration.

## Container environment

The companion Dockerfile was built and run with rootless Podman, using CPython 3.14.10 and the same Python dependency pins. Build and runtime both returned exit code zero. The build installed the package and executed its test suite. The runtime regenerated the complete default demo in a fresh output directory.

The local verification image identifier is `0b01ea36643b5a49f1b5008a2a7cbf300d78557c8cfdd3ed6843e08a9fd574b7`; this image has not been published to a registry. The demo's recorded observables agreed with the native example at the saved precision. The generated figures were visually inspected.

## Reproducibility limits

Native Docker Engine was unavailable, so the tested container engine was Podman with Dockerfile-compatible builds. Native Windows/macOS execution was not tested. The active GitHub Actions definition is at the repository root. The recorded native/container checks preceded the public commit; the live Actions result is recorded on GitHub.

The base image tag and native BLAS/compiler packages can change. The Python requirements are pinned, but bitwise-identical builds across platforms are not promised. The reference data are calculations of the stated model, not experimental observations. Scientific assumptions and remaining interpretation limits are described in the model report.

## GitHub Actions

On 5 November 2026, the [verification workflow](https://github.com/Hrishikesh57/superradiant-laser/actions/runs/42069038317) for code commit `af8b4179706ba047379224c08775571280648e09` passed on both Python 3.12 and Python 3.14. Each job installed the pinned environment and package, passed 63 tests, generated the full default demo, and uploaded its output artifact.
