# mission-intervals

Project scaffold for the **mission-intervals** repository (`INTERVALS`).

## Project Structure

```text
mission-intervals/
├── docs/
│   ├── research/
│   ├── literature_review/
│   ├── requirements/
│   ├── architecture/
│   └── decisions/
├── data/
│   └── README.md
├── notebooks/
│   └── dsp_exploration/
├── src/
│   └── mission_intervals/
│       ├── ingestion/
│       ├── preprocessing/
│       ├── segmentation/
│       └── representations/
├── tests/
│   ├── unit/
│   └── integration/
├── experiments/
├── scripts/
├── configs/
├── pyproject.toml
├── README.md
└── .gitignore
```

## Governance

This repository follows the initial governance rules documented in [docs/decisions/0001-initial-governance.md](docs/decisions/0001-initial-governance.md) (and mirrored for agents in [AGENTS.md](AGENTS.md)):

- `main` is protected; development happens through feature branches.
- Agents work only on assigned tasks.
- Pull requests require review (see `.github/pull_request_template.md`).
- Every experiment gets a configuration (`configs/`) and a recorded result (`experiments/`).
- Raw datasets are not committed to Git; dataset sources and licences are documented in [data/README.md](data/README.md).
- No agent can declare a research result successful without reproducible evaluation.

## Setup

Install the package in editable mode from the repository root:

```bash
pip install -e .
```
