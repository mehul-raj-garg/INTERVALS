"""Verify the INTERVALS Python audio environment.

Loads an audio file (generating a short sample WAV if none is provided),
prints package versions and audio metadata, displays the waveform and
spectrogram, and saves the figure to results/env_verification.png.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
import soundfile as sf

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_AUDIO = PROJECT_ROOT / "data" / "raw" / "sample_test.wav"
OUTPUT_PLOT = PROJECT_ROOT / "results" / "env_verification.png"


def print_library_versions() -> None:
    versions = pd.DataFrame(
        [
            {"library": "numpy", "version": np.__version__},
            {"library": "pandas", "version": pd.__version__},
            {"library": "matplotlib", "version": plt.matplotlib.__version__},
            {"library": "scipy", "version": scipy.__version__},
            {"library": "librosa", "version": librosa.__version__},
            {"library": "soundfile", "version": sf.__version__},
        ]
    )
    print("Installed library versions:")
    print(versions.to_string(index=False))
    print()


def create_sample_audio(output_path: Path, sr: int = 22050) -> Path:
    """Create a 3-second test WAV playing musical intervals (A4 -> E5 -> A4+E5)."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    seg_dur = 1.0
    t = np.linspace(0, seg_dur, int(sr * seg_dur), endpoint=False)

    # Gentle fade-in/out envelope to avoid clicks between segments
    fade_len = int(0.02 * sr)
    env = np.ones_like(t)
    env[:fade_len] = np.linspace(0.0, 1.0, fade_len)
    env[-fade_len:] = np.linspace(1.0, 0.0, fade_len)

    a4 = 0.5 * np.sin(2 * np.pi * 440.0 * t) + 0.15 * np.sin(2 * np.pi * 880.0 * t)
    e5 = 0.5 * np.sin(2 * np.pi * 659.25 * t) + 0.15 * np.sin(2 * np.pi * 1318.5 * t)
    fifth = 0.5 * (a4 + e5)

    signal = np.concatenate([a4 * env, e5 * env, fifth * env]).astype(np.float32)
    sf.write(output_path, signal, sr)
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify audio environment setup.")
    parser.add_argument(
        "audio_path",
        nargs="?",
        type=Path,
        default=DEFAULT_AUDIO,
        help="Path to an audio file (defaults to generating/using data/raw/sample_test.wav).",
    )
    parser.add_argument(
        "--no-show",
        action="store_true",
        help="Save the plot without opening an interactive window.",
    )
    args = parser.parse_args()

    print_library_versions()

    audio_path: Path = args.audio_path
    if not audio_path.exists():
        if audio_path == DEFAULT_AUDIO:
            print(f"Generating sample audio file at: {audio_path}")
            create_sample_audio(audio_path)
        else:
            raise FileNotFoundError(f"Audio file not found: {audio_path}")

    info = sf.info(audio_path)
    print(f"Audio file: {audio_path}")
    print(
        f"Metadata (soundfile): sample_rate={info.samplerate} Hz, "
        f"channels={info.channels}, duration={info.duration:.2f} s, format={info.format}"
    )

    y, sr = librosa.load(audio_path, sr=None, mono=True)
    n_fft = 2048
    hop_length = 512
    stft = librosa.stft(y, n_fft=n_fft, hop_length=hop_length)
    spec_db = librosa.amplitude_to_db(np.abs(stft), ref=np.max)
    print(f"Loaded signal shape: {y.shape}, sample rate: {sr} Hz")
    print(f"Spectrogram shape: {spec_db.shape} (freq bins x time frames)")

    OUTPUT_PLOT.parent.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 1, figsize=(10, 6), constrained_layout=True)

    librosa.display.waveshow(y, sr=sr, ax=axes[0], color="#2563eb")
    axes[0].set_title(f"Waveform — {audio_path.name}")
    axes[0].set_xlabel("Time (s)")
    axes[0].set_ylabel("Amplitude")

    img = librosa.display.specshow(
        spec_db,
        sr=sr,
        hop_length=hop_length,
        x_axis="time",
        y_axis="log",
        ax=axes[1],
        cmap="magma",
    )
    axes[1].set_title("STFT Spectrogram (dB)")
    fig.colorbar(img, ax=axes[1], format="%+2.0f dB")

    fig.savefig(OUTPUT_PLOT, dpi=150)
    print(f"Saved plot to: {OUTPUT_PLOT}")

    if not args.no_show:
        plt.show()
    else:
        plt.close(fig)


if __name__ == "__main__":
    main()
