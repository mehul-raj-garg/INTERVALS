# 0001 — Initial Repository Governance

- **Status**: Accepted
- **Date**: 2026-12-28

## Context

`mission-intervals` (`INTERVALS`) is a research and engineering project involving datasets, signal/data processing experiments, and multi-agent collaboration. Clear baseline rules are needed from the start to protect code integrity, data compliance, and research rigor.

## Governance Rules

1. **`main` is protected.**
   - Direct commits and force-pushes to `main` are prohibited.
   - All changes land on `main` via pull request after review.
2. **Development happens through feature branches.**
   - Create a descriptive branch per task (e.g., `feat/<topic>`, `fix/<topic>`, `docs/<topic>`, `exp/<topic>`).
3. **Agents work on assigned tasks.**
   - Automated agents operate only within the scope of explicitly assigned tasks and must not make unrequested changes outside that scope.
4. **Pull requests require review.**
   - Every PR must be reviewed before merging into `main`, using the checklist in `.github/pull_request_template.md`.
5. **Every experiment gets a configuration and recorded result.**
   - Store the experiment configuration in `configs/` (or reference the exact committed config snapshot).
   - Record the corresponding outcome, metrics, environment notes, and commit reference in `experiments/`.
   - Large binary outputs, checkpoints, or raw dumps remain outside Git.
6. **Raw datasets are not committed to Git.**
   - Raw datasets stay under `data/` locally and remain excluded via `.gitignore`.
7. **Dataset sources and licences are documented.**
   - Every dataset used in the project must have its source, licence, version/checksum, and access notes recorded in `data/README.md`.
8. **No agent can declare a research result successful without reproducible evaluation.**
   - Claims of success require a reproducible evaluation run with a pinned configuration, deterministic/documented procedure, command/script reference, and recorded metrics linked to the exact code revision.

## Enforcement Notes

- **Repository files**: Rules are mirrored in `AGENTS.md` (for agents), `README.md` (for contributors), `data/README.md` (for datasets), and `.github/pull_request_template.md` (for PR reviews).
- **GitHub settings**: Enable branch protection / rulesets on `main` in GitHub repository settings (`Settings → Branches / Rules`) to enforce PRs, required reviews, and disallow force-pushes server-side.
