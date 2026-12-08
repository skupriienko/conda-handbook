# Specification: `conda-handbook`

## Purpose
Provide a concise, task-oriented Conda, Miniconda, and Mamba command reference (`README.md`) covering installation, environment lifecycle, channel management, and recipe builds.

## Artifacts
- `README.md`: Categorized Conda CLI cheatsheet.
- `conda_world_cheatsheet.png`: Visual quick-reference banner.

## Invariants
1. All CLI snippets use valid `conda` / `mamba` syntax.
2. Offline tests and examples parse and validate command coverage without invoking `conda` network operations.
