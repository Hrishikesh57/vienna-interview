# Provenance

The starting implementation is the local `vienna-interview` working copy: `src/model.py`, `src/solver.py`, `src/plotting.py`, and the two original test modules. The nested `mhz-linewidth-laser-interview` copy had identical model and solver files when inspected on 5 November 2026. The source checkout and its existing uncommitted edits were left untouched.

The release moves the selected code into the installable `superradiant_laser` package, adds the CLI and machine-readable outputs, and uses cancellation-resistant quadratic and regression eigenvalue evaluation. Invalid input and growing regression modes now fail explicitly. The equations and reference constants are preserved. Tests now compare the algebraic result with the original four equations and an independent time integration. An inherited fixed-pump test of quadratic peak-power scaling was replaced by a matched-pump test.

The original notes contain mutually inconsistent statements about polynomial degree, power-peak location, cooperativity, and linewidth units. They were preserved in the private workspace. The current model report derives the implemented equations directly and states its own limitations. No unreviewed interview slides, paper figures, or PDFs are part of this release.

The private release-review inventory records the original source paths and SHA-256 hashes before edits. This release contains no claim of sole authorship of the source paper's physics, no publication claim, and no GitHub workflow execution claim until a workflow actually runs remotely.
