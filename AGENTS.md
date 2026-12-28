# Agent Governance Instructions

All agents working in `mission-intervals` must follow the repository governance rules defined in [docs/decisions/0001-initial-governance.md](docs/decisions/0001-initial-governance.md):

1. **`main` is protected.** Never commit or push directly to `main`.
2. **Development happens through feature branches.** Always work on a dedicated branch (`feat/...`, `fix/...`, `docs/...`, `exp/...`).
3. **Work only on assigned tasks.** Stay strictly within the scope requested; do not refactor, delete, or alter unrelated files or decisions without instruction.
4. **Pull requests require review.** Changes reach `main` through a reviewed PR; include the checklist from `.github/pull_request_template.md` in PR descriptions.
5. **Every experiment gets a configuration and recorded result.** Commit/link the config under `configs/` and record the result summary under `experiments/`. Keep heavy artifacts/checkpoints out of Git.
6. **Never commit raw datasets to Git.** Keep raw data under `data/` (gitignored).
7. **Document dataset sources and licences.** Whenever introducing or referencing a dataset, update the registry table in `data/README.md` with source, licence, version/hash, and access notes.
8. **Never declare a research result successful without reproducible evaluation.** Report only verified outcomes backed by a pinned config, documented command/script, exact commit reference, and recorded evaluation metrics. If evaluation is incomplete or non-reproducible, state that explicitly.
