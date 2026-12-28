# Architecture: `conda-handbook` (Heritage Reference)

`conda-handbook` is a compact, offline command reference and cheat sheet for managing **Conda**, **Miniconda**, **Anaconda**, **Mamba**, and **conda-forge** environments, channels, packages, and builds. It includes a visual cheat sheet (`conda_world_cheatsheet.png`), a runnable quickstart (`examples/quickstart.py`), and modern 2026 migration pointers toward **Pixi** and **uv**.

## Reference Structure (ASCII Layout)

```text
+-----------------------------------------------------------------------+
|  Primary Reference: `README.md` (Conda / Miniconda / Anaconda guide)  |
|  - Installation (Linux silent mode, Google Colab notebook setup)      |
|  - Managing Conda, environments, channels, packages & exports         |
|  - Visual cheat sheet: `conda_world_cheatsheet.png`                   |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Verification & Quickstart: `examples/quickstart.py`                  |
|  - Indexes documented `conda` commands offline with zero network I/O  |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Modern 2026 Migration Context: `docs/COMPETITIVE_RESEARCH.md`        |
|  - Pure Python stacks   -> `uv` (`uv.lock`, PEP 621/723)              |
|  - Mixed C/CUDA/R stack -> `pixi` (`pixi.lock`, conda-forge + PyPI)   |
|  - Legacy Conda CI      -> `micromamba` (`libmamba` static binary)    |
+-----------------------------------------------------------------------+
```

## Repository Contents & Artifacts

| Path | Responsibility | Notes |
| :--- | :--- | :--- |
| `README.md` | Core Conda command reference | Covers installs, env management, updates, and exports |
| `conda_world_cheatsheet.png` | Visual quick-reference poster | Embedded at top of `README.md` |
| `examples/quickstart.py` | Offline command indexer | Runnable locally without Conda installed |
| `docs/ARCHITECTURE.md` | Structural & migration guide | Documents scope, invariants, and FMEA |
| `docs/COMPETITIVE_RESEARCH.md` | 2024–2026 packaging landscape | Compares Conda, Mamba, Micromamba, Pixi, and `uv` |

## Core Reference Invariants

1. **Offline Readability:** Every command snippet is readable and indexable without installing Anaconda or Miniconda.
2. **History-Clean Exports:** Promotes `conda env export --from-history > environment.yml` for cross-platform reproducibility.
3. **Clear 2026 Positioning:** Distinguishes when to stay on `conda`/`micromamba` (C/CUDA/Fortran stacks) vs. migrate to `pixi` or `uv`.
4. **Zero Runtime Dependencies:** Pure Markdown documentation with a lightweight stdlib quickstart.
5. **Heritage Preservation:** Keeps original Miniconda/Colab and everyday CLI snippets intact.

## Modern Packaging Workflow Mapping

| Legacy Conda Command | Micromamba Equivalent | Pixi Equivalent | `uv` Equivalent (Pure Python) |
| :--- | :--- | :--- | :--- |
| `conda create -n env python=3.12` | `micromamba create -n env python=3.12` | `pixi init` + `pixi add python=3.12` | `uv init` + `uv python pin 3.12` |
| `conda install numpy` | `micromamba install numpy` | `pixi add numpy` | `uv add numpy` |
| `conda env export --from-history` | `micromamba env export` | Automatic `pixi.lock` | Automatic `uv.lock` |
| `conda activate env` | `micromamba activate env` | `pixi shell` / `pixi run` | `uv run` |

## Standards & Binary ABI Reference

- **PEP 621:** Project metadata in `pyproject.toml` (`[project]`).
- **PEP 660:** Standard editable wheel installs (`pip install -e .`).
- **PEP 723:** Inline script metadata for single-file runnable Python scripts.
- **`manylinux` (PEP 513/600) & `musllinux` (PEP 656):** Baseline glibc/musl binary wheel portability tags.
- **`conda-build`:** Builds language-agnostic `.conda` packages bundling non-Python binaries (CUDA, LLVM, MKL, GDAL).

## Performance & Resource Profile

| Task | Tool | Relative Speed | Lockfile Model |
| :--- | :--- | :--- | :--- |
| Solve legacy env | `conda` (`libmamba`) | Fast | Optional (`conda-lock`) |
| Minimal CI container | `micromamba` | Very fast (static C++) | Optional (`conda-lock`) |
| Project-local conda-forge | `pixi` (`rattler`/Rust) | Blazing fast | Built-in (`pixi.lock`) |
| Project-local PyPI | `uv` (Rust) | Extremely fast | Built-in (`uv.lock`) |

## AIAG-VDA FMEA (Failure Modes & Effects Analysis)

| # | Failure Mode | Effect | S | O | D | RPN | Mitigation |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | Mixing `defaults` and `conda-forge` channels | Solver conflicts / ABI mismatch | 7 | 4 | 3 | 84 | Prefer explicit `-c conda-forge` |
| 2 | Full `conda env export` without `--from-history` | OS-locked unportable YAML | 6 | 4 | 2 | 48 | Quickstart uses `--from-history` |
| 3 | Deprecated `repo.continuum.io` URL in Colab snippet | Download failure | 5 | 3 | 2 | 30 | Documented heritage snippet; prefer `repo.anaconda.com` or `micromamba` |
| 4 | Old Python pin (`python=3.9`) in example | EOL runtime warning | 5 | 3 | 2 | 30 | Quickstart highlights `python=3.12` |
| 5 | Using Conda for pure-Python greenfield apps | Slower CI & heavy base image | 4 | 4 | 2 | 32 | Recommend `uv` for pure-Python stacks |
| 6 | Installing via `pip` into global `base` env | Broken Conda solver state | 7 | 3 | 3 | 63 | Always isolate in named/project envs |

## Security & Operational Boundaries

- **Documentation Only:** Contains no credentials, tokens, or network daemons.
- **Zero Egress:** Indexing and reading `README.md` via `examples/quickstart.py` requires no network access.
- **Non-Goals:** `conda-handbook` is not a package manager executable, not a replacement for official `conda`/`conda-forge` docs, and not a CI action.

## Quick Verification Commands
```bash
python examples/quickstart.py
```

## Migration Highlights (2024–2026)
- `pixi init --import environment.yml` converts legacy Conda YAMLs directly into `pixi.toml` + `pixi.lock`.
- `mamba-org/setup-micromamba`, `prefix-dev/setup-pixi`, and `astral-sh/setup-uv` are the standard GitHub Actions setup steps.
- See `docs/COMPETITIVE_RESEARCH.md` for full primary citations.

## Summary of Design Goals
- Compact, searchable everyday Conda CLI reference.
- Clean visual cheat sheet (`conda_world_cheatsheet.png`).
- Honest 2026 framing guiding new projects to `pixi` or `uv`.
- Zero runtime dependencies.
