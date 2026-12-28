# Competitive Research: `conda-handbook`

## Executive Summary

Python scientific and systems packaging has evolved rapidly from monolithic **Anaconda / Miniconda** installations toward faster, project-local, lockfile-first ecosystems: **Mamba / Micromamba** (static C++ `libmamba` solver), **Pixi** (Rust-based `rattler` engine unifying `conda-forge` + PyPI with automatic `pixi.lock`), and **Astral `uv`** (Rust PyPI-native manager with `uv.lock`). `conda-handbook` remains valuable as a **compact offline command reference** for teams maintaining legacy Conda workflows while pointing greenfield projects toward `pixi` and `uv`.

## Key Research Findings (Cited)

1. **Pixi (`prefix-dev/pixi`) modernizes `conda-forge` with project-local `.pixi/` envs and `pixi.lock`.** Built in Rust on `rattler`, Pixi unifies `conda-forge` binary packages (CUDA, GDAL, R, HDF5) with PyPI dependencies and supports direct `pixi init --import environment.yml` migration ([prefix.dev](https://prefix.dev/), [prefix-dev/pixi](https://github.com/prefix-dev/pixi)).
2. **Micromamba (`mamba-org/mamba`) removes the need for a bloated base Anaconda install.** As a tiny statically linked C++ executable using `libmamba`, it is widely adopted in CI via `mamba-org/setup-micromamba` ([mamba-org/mamba](https://github.com/mamba-org/mamba), [conda-forge](https://conda-forge.org/)).
3. **`uv` (`astral-sh/uv`) dominates pure-Python packaging speed.** Replacing `pip`, `pip-tools`, `pipx`, `poetry`, and `virtualenv` with `uv.lock`, it is the fastest path when precompiled wheels exist and system C/CUDA libs are unnecessary ([astral-sh/uv](https://github.com/astral-sh/uv)).
4. **Modern PEPs unify metadata, editable installs, and single-file scripts.** **PEP 621** standardizes `[project]` metadata in `pyproject.toml`, **PEP 660** standardizes editable wheel installs, and **PEP 723** defines inline script metadata consumed by `uv` ([PEP 723](https://peps.python.org/pep-0723/)).
5. **`manylinux` (PEP 513/600) and `musllinux` (PEP 656) govern binary wheel portability.** For non-Python C/C++/CUDA/Fortran stacks, `conda-build` remains uniquely strong by packaging entire native toolchains independently of host `glibc`/`musl` ([PEP 600](https://peps.python.org/pep-0600/), [PEP 656](https://peps.python.org/pep-0656/)).
6. **Practical comparison guides help teams pick between `conda`, `micromamba`, `pixi`, and `uv`.** Industry comparisons emphasize project-local lockfiles over global named environments ([pydevtools.com](https://pydevtools.com/)).

## Competitor Profiles

### 1. Official `conda` & `conda-forge` Docs
- **Scope:** Authoritative documentation for Conda commands, solver configuration, and `conda-build` recipes.
- **Strengths:** Complete, always current, backed by Anaconda and the `conda-forge` community.
- **Limitations:** Verbose for quick offline lookup of everyday environment export/update commands.

### 2. `prefix-dev/pixi`
- **Scope:** Rust-based project manager backed by `conda-forge` + PyPI.
- **Strengths:** Automatic `pixi.lock`, project-local `.pixi/`, no base environment pollution, `pixi init --import environment.yml`.
- **Limitations:** Different CLI paradigm from legacy `conda activate` scripts.

### 3. `mamba-org/mamba` (`micromamba`)
- **Scope:** Fast C++ drop-in alternative to Conda using `libmamba`.
- **Strengths:** Dramatic speedup over legacy Python solver, tiny static binary ideal for Docker/CI.
- **Limitations:** Still centered on global/named environments rather than automatic lockfile-first project workflows unless paired with `conda-lock`.

### 4. `astral-sh/uv`
- **Scope:** Rust-based PyPI-native package, Python version, and project manager.
- **Strengths:** Ultra-fast resolution, `uv.lock`, PEP 723 inline script runner (`uv run`).
- **Limitations:** Does not manage non-Python system packages (CUDA toolkits, Fortran, GDAL) from `conda-forge`.

## Competitive Comparison Matrix

| Dimension | `conda-handbook` | Official `conda` Docs | `pixi` | `micromamba` | `uv` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Compact Offline Cheat Sheet** | **Yes** | No (large site) | Docs site | Docs site | Docs site |
| **Covers Legacy `conda` Flags** | **Yes** | **Complete** | Different CLI | Compatible | Different CLI |
| **Mixed C / CUDA / R / Fortran** | Documents it | **Yes** | **Yes (`conda-forge`)** | **Yes** | Wheels only |
| **Automatic Lockfile** | Notes `--from-history` | Optional (`conda-lock`) | **Built-in (`pixi.lock`)** | Optional | **Built-in (`uv.lock`)** |
| **Project-Local Env Default** | No | No (global prefixes) | **Yes (`.pixi/`)** | No | **Yes (`.venv/`)** |
| **Rust-Speed Solver** | No (reference) | `libmamba` | **Yes (`rattler`)** | C++ (`libmamba`) | **Yes (Rust)** |
| **PEP 723 Inline Scripts** | Notes it | No | Partial | No | **Native** |
| **Zero-Egress Reference** | **Yes** | Online | Local CLI | Local CLI | Local CLI |

## When Competitors Are Strictly Superior

- **Choose `pixi`** for greenfield data-science/scientific projects needing `conda-forge` binaries (CUDA, GDAL, R) plus automatic cross-platform `pixi.lock` files.
- **Choose `uv`** for pure-Python applications, libraries, CLIs, and PEP 723 scripts where precompiled PyPI wheels cover all dependencies.
- **Choose `micromamba`** inside existing Conda-based Dockerfiles and CI pipelines to cut solve time and image size without changing `environment.yml`.
- **Choose official `conda` / `conda-forge` docs** for exhaustive flags, plugin APIs, and `conda-build` recipe specifications.

## Verified Primary Sources

1. `prefix-dev/pixi` — https://github.com/prefix-dev/pixi
2. Pixi documentation — https://prefix.dev/
3. `mamba-org/mamba` (`micromamba`) — https://github.com/mamba-org/mamba
4. `conda-forge` community — https://conda-forge.org/
5. `astral-sh/uv` — https://github.com/astral-sh/uv
6. PEP 723 — Inline script metadata: https://peps.python.org/pep-0723/
7. PEP 600 — Future `manylinux` Platform Tags: https://peps.python.org/pep-0600/
8. PEP 656 — `musllinux` Platform Tags: https://peps.python.org/pep-0656/
9. Conda / Pixi / `uv` migration overview (`pydevtools.com`): https://pydevtools.com/

## Evaluation & Adoption Rubric

| Criterion | Question to Ask | Recommended Tool |
| :--- | :--- | :--- |
| **Pure-Python greenfield app** | Do you only need PyPI wheels? | **`uv`** |
| **CUDA / GDAL / Fortran / R stack** | Do you need non-Python binary packages? | **`pixi`** |
| **Legacy `environment.yml` in CI** | Do you want a fast drop-in Conda binary? | **`micromamba`** |
| **Quick offline Conda syntax** | Need everyday `conda` commands fast? | **`conda-handbook`** |

## Recommended Migration Path
1. **Legacy Conda -> Micromamba:** Replace `conda` in CI with `mamba-org/setup-micromamba` for instant solver speedups.
2. **Legacy Conda -> Pixi:** Run `pixi init --import environment.yml` to adopt `pixi.toml` and `pixi.lock`.
3. **Pure-Python -> `uv`:** Run `uv init` and `uv add` to eliminate Conda base-environment overhead altogether.

## Summary of Differentiators
1. **Offline single-page reference:** Quick lookup of everyday Conda/Miniconda/Anaconda commands.
2. **Visual cheat sheet:** Includes `conda_world_cheatsheet.png`.
3. **Honest 2026 guidance:** Points new projects straight to `pixi` and `uv`.
4. **Zero dependencies:** Pure Markdown + stdlib quickstart.

## Quick Selection Guide
- **Quick offline Conda command lookup** -> `conda-handbook`
- **Modern `conda-forge` + PyPI lockfile manager** -> `pixi`
- **Drop-in fast C++ Conda CLI for CI** -> `micromamba`
- **Fastest pure-Python manager** -> `uv`

## Open Questions for Ongoing Evaluation
1. Highlighting modern `repo.anaconda.com` vs. legacy `repo.continuum.io` URLs in archived Colab snippets.
2. Adding side-by-side `pixi` and `uv` cheat-sheet snippets alongside heritage Conda commands.
3. Tracking Python 3.13/3.14 free-threaded wheel availability across `conda-forge` vs. PyPI.
4. Keeping `examples/quickstart.py` runnable without requiring Conda installed.
5. Preserving original cheat-sheet content intact as a historical reference.

## Adoption Checklist
- [ ] Run `python examples/quickstart.py` to browse indexed Conda commands offline.
- [ ] Always export portable environments with `conda env export --from-history`.
- [ ] Prefer `-c conda-forge` over mixing `defaults` and `conda-forge`.
- [ ] Evaluate `pixi` or `uv` for any new greenfield repository.
- [ ] Never `pip install` packages into the global `base` environment.

## Key Operational Takeaways
- Conda remains essential for mixed C/CUDA/Fortran scientific environments, even as `uv` and `pixi` modernize day-to-day workflows.
- Automatic lockfiles (`pixi.lock`, `uv.lock`) eliminate the reproducibility gaps of unpinned `environment.yml` exports.
- Compact offline cheat sheets remain practical for teams maintaining legacy Conda pipelines.
