# INTERVALS — Cross-Agent Handoff

**Last updated:** 2027-01-02 13:22 UTC / 18:52 IST  
**Project status:** Research validation completed through Stage 2 (provisional); audio environment merged and pushed to GitHub on branch `feat/audio-env-setup` (pending PR review into `main`); Stage 3A dataset/encoder work not yet started.

## 1. Goal & Scope

### Current objective

Investigate and experimentally validate whether listeners have transferable preferences for specific musical passages, and whether those preferences provide useful information beyond whole-track preferences.

Longer-term direction: a personalized music discovery system that recommends complete songs, retrieves cross-song passages matching passage-level interests, and combines both signals.

### Immediate objective — Stage 3A (Retrieval Feasibility)

1. Obtain ~50–100 appropriately licensed tracks.
2. Extract three 15-second passages per track.
3. Generate whole-track and passage-level embeddings with a pretrained audio encoder.
4. Implement cosine-similarity retrieval.
5. Compare random, genre-matched, whole-track, and passage-level retrieval.
6. Inspect whether passage retrieval produces meaningful results.

### Non-goals for now

- Training a large audio model from scratch.
- Building a Transformer recommender, production frontend, or user-profile learning.
- Implementing Demucs stem-weighted retrieval.
- Claiming research novelty before completing further validation.

**Definition of done:** A working, reproducible experiment that extracts audio representations, retrieves candidate passages, compares baselines, and documents limitations and results.

## 2. Current State

### Research progress

- **Stage 1 — Matrix verification:** Completed provisionally. Distinguishes whole-track/sequential recommendation, non-personalized passage retrieval, personalized video segment modelling, and the proposed intersection (personalized cross-item music passage retrieval + whole-song preference).
- **Stage 2 — Adjacent-field search:** Frozen provisionally. Key references: PISA, Negative-Feedback CL, FactUBR (internal temporal unit `[unverified]` — paywalled), SegRec, PR-Net, HiPHer, CBGER, ASID, AudioDB, and MSSD (aggregate skip/seek, no exact within-track timestamps or user-level supervision). Novelty remains a hypothesis, not a proven claim.
- **Stage 3 — Pilot design:** Three hypotheses defined:
  - H1: Within-song passage preferences can diverge from whole-track preferences.
  - H2: Passage preferences transfer across songs.
  - H3: Passage-informed retrieval improves prediction of listener appeal over whole-track-only retrieval.

### Development & repo state

- **Project root:** `C:\Users\Mehul Raj Garg\INTERVALS`
- **GitHub remote:** `https://github.com/mehul-raj-garg/INTERVALS` (public; `main` last pushed `2026-12-28T07:00:06Z`).
- **Branch:** `feat/audio-env-setup` (branched from `main` at `e8c70da`; `main` untouched; committed and pushed to `origin` pending PR review).
- **Virtual environment:** `C:\Users\Mehul Raj Garg\INTERVALS\.venv` using `Python 3.13.7` (`C:\Python313\python.exe`), `pip 25.2`.
- **VS Code:** CLI present at `C:\Users\Mehul Raj Garg\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd` (version `[unverified]`). `.vscode/settings.json` sets `python.defaultInterpreterPath` to `${workspaceFolder}\.venv\Scripts\python.exe` and enables terminal auto-activation (gitignored).
- **Installed packages in `.venv`:** `numpy==2.5.5`, `pandas==3.1.2`, `matplotlib==3.11.2`, `scipy==1.18.1`, `librosa==1.1.0`, `soundfile==0.14.0`, and `mission-intervals==0.1.0` (editable install).
- **Verified working:**
  - `mission_intervals` and submodules (`ingestion`, `preprocessing`, `segmentation`, `representations`) import from `src/mission_intervals/__init__.py`.
  - `src/audio/verify_env.py --no-show` exited `0`: generated/loaded `data/raw/sample_test.wav` (3.00 s synthetic A4 → E5 → A4+E5 WAV, `22050 Hz`, mono, shape `(66150,)`), computed STFT spectrogram `(1025, 130)`, and saved `results/env_verification.png`.
- **Changes on `feat/audio-env-setup` (no deletions from GitHub repo):**
  - Modified: `README.md` (appended local audio setup/verification docs), `pyproject.toml` (added 6 core deps and `include = ["mission_intervals*"]`), `.gitignore` (added `results/` so binary plots stay out of Git).
  - Added: `requirements.txt` (pinned core 6 libs), `src/audio/verify_env.py`, `HANDOFF.md`.
  - Preserved untouched from GitHub: `AGENTS.md`, `.github/pull_request_template.md`, `configs/`, `data/README.md`, `docs/`, `experiments/.gitkeep`, `notebooks/dsp_exploration/.gitkeep`, `scripts/.gitkeep`, `src/mission_intervals/`, `tests/`.
  - Local gitignored items: `.venv/`, `.vscode/`, `data/raw/sample_test.wav` (`data/*` ignored except `data/README.md`), `results/env_verification.png`. Empty dirs `data/processed/`, `src/embeddings/`, `src/retrieval/` exist locally.
- **Not started:** Dataset acquisition/licensing, pretrained encoder selection/inference, embedding extraction, retrieval implementation, unit/integration tests.

## 3. Decisions & Constraints

### Repository governance (`AGENTS.md`, `docs/decisions/0001-initial-governance.md`)

1. Never commit or push directly to `main`; use feature branches (`feat/...`, `fix/...`, `docs/...`, `exp/...`).
2. Work only on assigned tasks; do not delete or refactor unrelated files.
3. PRs require review using `.github/pull_request_template.md`.
4. Every experiment needs a config in `configs/` and recorded results in `experiments/`; keep heavy binaries out of Git.
5. Never commit raw datasets (`data/*` gitignored except `data/README.md`). Log external dataset sources, licences, versions/checksums, and notes in `data/README.md`.
6. Never declare a research result successful without reproducible evaluation.

### Research & technical decisions

- Pretrained audio encoders first; cosine similarity baseline; full-mix audio (defer Demucs/stems).
- Separate musical similarity from personal appeal, within-song from whole-song preference, and representation failure from hypothesis failure.
- Exclude same-artist and same-album matches where appropriate; do not infer preference solely from skips, replays, or completion.
- SongFormer may be evaluated later as an optional segmentation aid (check boundaries manually).
- Primary dev environment: Windows laptop, CPU-first; Kaggle for GPU-assisted runs when needed.
- **Hardware** `[unverified]`: Lenovo 83J2, AMD Ryzen 7 7735HS, 16 GB RAM, Radeon 680M, Windows 11.
- **Learning constraint:** Explain ML concepts and implementation decisions clearly rather than giving unexplained code; the user has not trained a large model before.

## 4. Open Issues & Blockers

1. **PR not yet opened/merged:** `feat/audio-env-setup` needs a reviewed PR into `main` (per `AGENTS.md`, no direct pushes to `main`).
2. **Duplicate `src/` layout:** Repo uses `src/mission_intervals/{ingestion,preprocessing,segmentation,representations}` while local setup added `src/{audio,embeddings,retrieval}`. Keep both for now (no deletions requested), and agree on where new modules should live.
3. **Audio corpus & licensing:** 50–100-track dataset not yet chosen or logged in `data/README.md`.
4. **Pretrained encoder:** Not yet selected (needs to be practical for CPU-first Windows or Kaggle GPU).
5. **Research unknowns:** FactUBR full architecture/temporal supervision remains `[unverified]` (paywalled); human evaluation protocol needs candidate matching, sampling, and power analysis; public user-linked within-track timestamped feedback data remains limited.
6. **Minor unchecked items:** VS Code version (`code --version`) and laptop hardware specs above are `[unverified]`.

## 5. Next Actions

1. Open and review a PR from `feat/audio-env-setup` into `main` (`https://github.com/mehul-raj-garg/INTERVALS/pull/new/feat/audio-env-setup`).
2. Decide module placement convention between `src/mission_intervals/` and `src/{audio,embeddings,retrieval}/` before writing pipeline code.
3. Select a 50–100-track licensed audio corpus, document its source/licence/version in `data/README.md`, and store raw files under `data/raw/`.
4. Select a pretrained audio encoder and test inference on a few 15-second passages (CPU first; Kaggle GPU if needed), explaining each concept clearly.
5. Build the reproducible Stage 3A experiment (`configs/` + `experiments/` + cosine-similarity retrieval comparing random, genre-matched, whole-track, and passage-level baselines).

**Working principle:** Validate cheaply, document everything, and let experimental evidence determine whether the project deserves further investment.
