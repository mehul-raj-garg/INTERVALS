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

### Local Audio Environment (Windows PowerShell)

Create and activate the virtual environment, then install the pinned audio dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```

### Additional Local Directories

Kept locally alongside the repository scaffold above:

- `data/raw/` and `data/processed/` — local audio data (gitignored via `data/*`)
- `src/audio/`, `src/embeddings/`, `src/retrieval/` — audio processing, embeddings, and retrieval workspace folders
- `results/` — locally generated plots and outputs (e.g., `env_verification.png`)
- `requirements.txt` — exact pinned versions of the initial audio stack

### Verify Environment

Run the verification script from the project root:

```powershell
python src/audio/verify_env.py
```

By default, this generates a short synthetic sample WAV at `data/raw/sample_test.wav` (if not present), loads it with `soundfile` and `librosa`, extracts an STFT spectrogram, saves the plot to `results/env_verification.png`, and opens the plot window. Pass your own audio file path to test it, or `--no-show` to save the plot without opening a window.
