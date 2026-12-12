# beat-detection

> If you use this script, please open an issue and let me know how well it performed. Feedback and contributions are always welcome!

A Python utility for detecting rhythmic beats and audio onsets in audio files. It exports detected events as timestamps and professional EDL (Edit Decision List) markers for video editing workflows.

This repository includes two scripts powered by different audio detection backends:

1. **`librosa.py`** – Uses Librosa for general-purpose beat tracking and onset detection. Ideal for standard tempo-based beats and combined detection.
2. **`smart_beat_edl.py`** – Uses Essentia for advanced beat, drop, and transient detection. Includes loudness filtering, onset snapping, and intelligent marker spacing, making it particularly useful for EDM and high-impact audio.

## Overview

These tools analyze audio files to automatically detect:

- **Rhythmic beats** – Tempo-based rhythmic patterns.
- **Audio onsets** – Transient peaks, drum hits, and sudden changes in sound.
- **Drops and high-impact events** – Advanced detection using Essentia.
- **Combined events** – A combination of beat tracking and onset detection.

Detected events can be exported as plain-text timestamp files or professional EDL markers compatible with video editing software such as DaVinci Resolve, Adobe Premiere Pro, and Final Cut Pro.

## Features

- **Dual detection backends:** Choose between Librosa and Essentia.
- **Multiple detection methods:** Beat tracking, onset detection, or both.
- **Advanced filtering:** Essentia supports loudness-based filtering, minimum marker spacing, and onset-to-beat snapping.
- **Multiple output formats:** Export plain-text timestamps and EDL files.
- **Flexible time formats:** Supports seconds, human-readable timestamps, and SMPTE timecode.
- **Tempo analysis:** Reports detected BPM using Librosa.

## Installation

### Prerequisites

- Python 3.6 or higher.
- Required Python packages, depending on the detection backend.

### Librosa

Install the required dependencies:

```bash
pip install librosa numpy
```

### Essentia

Install the required dependencies:

```bash
pip install essentia numpy
```

> **Note:** Librosa and Essentia may require additional system libraries depending on your operating system. Refer to their installation guides if you encounter any issues:
>
> - [Librosa Installation Guide](https://librosa.org/doc/latest/install.html)
> - [Essentia Installation Guide](https://essentia.upf.edu/documentation/installing.html)

## Usage

### 1. Librosa Beat Detector

The Librosa-based detector supports beat tracking, onset detection, and combined detection.

**Command:**

```bash
python librosa.py <audio_file> [options]
```

**Examples:**

Detect beats using the default settings:

```bash
python librosa.py song.mp3
```

Detect only audio onsets:

```bash
python librosa.py drum_loop.wav --method onset
```

Combine beat and onset detection with a custom frame rate:

```bash
python librosa.py complex_track.wav --method both --fps 24
```

#### Arguments

| Argument | Description | Default |
|---|---|---|
| `file` | Path to the input audio file (MP3, WAV, etc.) | Required |
| `--out` | Output text file for timestamps | `beats.txt` |
| `--edl` | Output EDL file for video markers | `markers.edl` |
| `--fps` | Frames per second used for timecode generation | `30` |
| `--method` | Detection method: `beat`, `onset`, or `both` | `beat` |

### 2. Essentia Smart Beat & Drop Detector

The Essentia-based detector provides advanced audio analysis, including beat tracking, onset detection, loudness filtering, and intelligent marker spacing.

**Command:**

```bash
python smart_beat_edl.py <audio_file> [options]
```

**Examples:**

Detect beats, onsets, and drops using the default settings:

```bash
python smart_beat_edl.py song.mp3
```

Use higher sensitivity to detect subtle audio events:

```bash
python smart_beat_edl.py song.mp3 --sensitivity high
```

Filter events using the 80th loudness percentile and increase the minimum spacing between markers:

```bash
python smart_beat_edl.py edm_track.wav --loudness 80 --min-gap 1.0
```

Detect only beats, ignoring subtle onsets:

```bash
python smart_beat_edl.py song.wav --beats-only
```

#### Arguments

| Argument | Description | Default |
|---|---|---|
| `file` | Path to the input audio file | Required |
| `--out` | Output text file for timestamps | `beats.txt` |
| `--edl` | Output EDL file for video markers | `markers.edl` |
| `--fps` | Frames per second used for timecode generation | `30` |
| `--sensitivity` | Onset detection sensitivity: `very_low`, `low`, `medium`, or `high` | `low` |
| `--loudness` | Loudness percentile threshold | `70` |
| `--min-gap` | Minimum time in seconds between markers | `0.5` |
| `--beats-only` | Detect only beats, ignoring onsets | `False` |

## Output Files

Both scripts generate timestamp and EDL files.

### 1. Text Timestamp File (`beats.txt`)

Contains detected event timestamps in seconds, with one timestamp per line.

**Example:**

```text
0.000
0.500
1.000
1.500
...
```

### 2. EDL File (`markers.edl`)

Generates an Edit Decision List containing timeline markers that can be imported into compatible video editing software.

**Example:**

```text
TITLE: Timeline Markers
FCM: NON-DROP FRAME

001   001      V     C        00:00:00:00 00:00:00:00 00:00:00:00 00:00:00:00
* FROM CLIP NAME: Marker 1
|M:00:00:00:00|Beat 1

002   001      V     C        00:00:00:15 00:00:00:15 00:00:00:15 00:00:00:15
* FROM CLIP NAME: Marker 2
|M:00:00:00:15|Beat 2
...
```

## Detection Methods Explained

### Librosa

- **Beat Tracking:** Detects tempo-consistent rhythmic beats and reports the estimated BPM.
- **Onset Detection:** Identifies sudden changes in audio energy, such as drum hits and transients.
- **Combined Detection:** Merges beat and onset events for more comprehensive audio analysis.

### Essentia

- **Beat Tracking:** Uses advanced audio features to identify rhythmic patterns.
- **Onset Detection:** Identifies transients, impacts, and other significant audio events.
- **Loudness Filtering:** Filters detected events based on their relative loudness.
- **Smart Spacing:** Enforces a minimum time interval between markers to prevent overcrowding.
- **Onset Snapping:** Aligns detected onsets with nearby beats for cleaner synchronization.

## Using with Video Editors

The generated EDL files are designed for video editing workflows.

Compatible software includes:

- [DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve)
- [Adobe Premiere Pro](https://www.adobe.com/products/premiere.html)
- [Final Cut Pro](https://www.apple.com/final-cut-pro/)

Import the generated EDL file into your editing software to use detected audio events as timeline markers.

## Tips for Best Results

- Match the `--fps` value to your video project's frame rate.
- Adjust sensitivity settings depending on the genre and complexity of the audio.
- Increase the `--loudness` threshold to focus on stronger audio events.
- Increase `--min-gap` to reduce marker density.
- Use `--beats-only` when working with simple rhythmic tracks.
- Use Essentia for EDM, heavy percussion, drops, and high-impact audio.
- Use Librosa for general-purpose beat tracking and standard musical recordings.

## Version Information

| Property | Value |
|---|---|
| Version | `v0.2.0` |
| Python | `3.6+` |
| Audio Formats | MP3, WAV, FLAC, OGG |
| Detection Backends | Librosa, Essentia |

## License & Credits

This project uses the following open-source libraries:

- **[Librosa](https://librosa.org/)** – Audio and music analysis.
- **[Essentia](https://essentia.upf.edu/)** – Advanced audio analysis and music information retrieval.
- **[NumPy](https://numpy.org/)** – Numerical computing.

Created for audio analysis and audio/video synchronization workflows.

Feel free to modify, adapt, and extend the scripts to suit your workflow.

If you encounter bugs, have suggestions, or discover interesting use cases, please open an issue!
