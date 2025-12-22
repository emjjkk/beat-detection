# Beat Detection

A Python utility for detecting rhythmic beats and audio onsets in audio files, exporting them as timestamps and professional EDL (Edit Decision List) markers for video editing workflows.

## Overview

This tool analyzes audio files to automatically detect:
- **Rhythmic beats** (tempo-based patterns)
- **Audio onsets** (transient peaks, drum hits, sharp sound changes)
- **Both beat types combined**

The detected beats can be exported as simple timestamp files or as professional EDL markers compatible with video editing software like DaVinci Resolve, Premiere Pro, and Final Cut Pro.

## Features

- **Dual detection methods**: Choose between beat tracking, onset detection, or both
- **Multiple output formats**: Plain text timestamps and industry-standard EDL files
- **Flexible timing formats**: Seconds, human-readable timestamps, and SMPTE timecode
- **Smart filtering**: Automatically removes duplicate/overlapping beats
- **Tempo analysis**: Reports detected BPM (beats per minute)

## Installation

### Prerequisites
- Python 3.6 or higher
- Required Python packages:

### Install Dependencies
```bash
pip install librosa numpy
```

> **Note**: Librosa requires `numpy` and may need additional system libraries on some platforms. If you encounter installation issues, consult the [librosa installation guide](https://librosa.org/doc/latest/install.html).

## Usage

### Basic Command
```bash
python beat_detector.py <audio_file> [options]
```

### Examples

**1. Detect beats with default settings:**
```bash
python beat_detector.py song.mp3
```
Outputs: `beats.txt` and `markers.edl` in the current directory.

**2. Specify custom output files:**
```bash
python beat_detector.py audio.wav --out my_beats.txt --edl my_markers.edl
```

**3. Use onset detection instead of beat tracking:**
```bash
python beat_detector.py drum_loop.wav --method onset
```

**4. Combine both detection methods:**
```bash
python beat_detector.py complex_track.wav --method both --fps 24
```

**5. Set custom FPS for video editing:**
```bash
python beat_detector.py video_audio.mp3 --fps 25 --edl timeline_markers.edl
```

### Command Line Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `file` | Path to audio file (MP3, WAV, etc.) | *Required* |
| `--out` | Output text file for beat timestamps | `beats.txt` |
| `--edl` | Output EDL file for video markers | `markers.edl` |
| `--fps` | Frames per second for timecode generation | `30` |
| `--method` | Detection method: `beat`, `onset`, or `both` | `beat` |

## Output Files

### 1. Text Timestamp File (e.g., `beats.txt`)
Contains beat timestamps in seconds, one per line:
```
0.000
0.500
1.000
1.500
...
```

### 2. EDL File (e.g., `markers.edl`)
An Edit Decision List file compatible with professional video editors:
```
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

### Beat Tracking (`--method beat`)
- **Best for**: Music with clear tempo and rhythm
- **How it works**: Analyzes periodic patterns to detect the underlying beat
- **Output**: Tempo-consistent beats, reports detected BPM
- **Use case**: Music videos, dance routines, rhythmic editing

### Onset Detection (`--method onset`)
- **Best for**: Percussive sounds, drum hits, sound effects
- **How it works**: Detects sharp increases in energy (transients)
- **Output**: Individual sound events, not necessarily tempo-consistent
- **Use case**: Sound effect synchronization, drum editing, impact points

### Combined Detection (`--method both`)
- **Best for**: Complex audio with both rhythmic and percussive elements
- **How it works**: Runs both algorithms and merges results
- **Output**: Comprehensive detection of all notable audio events
- **Use case**: Full audio analysis, maximum marker coverage

## Using with Video Editors

### DaVinci Resolve
1. Go to File → Timeline → Import → EDL
2. Select your generated `.edl` file
3. Markers will appear on your timeline

### Adobe Premiere Pro
1. Use File → Import
2. Select the EDL file
3. Markers will be placed on the timeline

### Final Cut Pro
1. Use File → Import → XML
2. Note: Some EDL features may require conversion or plugins

## Tips for Best Results

1. **Audio Quality**: Clear, well-recorded audio gives the best detection
2. **Tempo Consistency**: Beat tracking works best with consistent tempo
3. **Minimum Gap**: The script automatically filters beats closer than 0.1 seconds
4. **FPS Setting**: Match your video project's frame rate for accurate timecode
5. **File Formats**: MP3 and WAV work best; other formats may need conversion

## Troubleshooting

### Common Issues

**"No beats detected"**
- Try using `--method onset` or `--method both`
- Check if audio has clear rhythmic content
- Ensure audio file is not corrupted

**"EDL markers don't align with audio"**
- Verify FPS matches your video project settings
- Check if audio starts at timecode 00:00:00:00 in your editor

**"Too many/too few beats detected"**
- Experiment with different `--method` options
- Consider manually editing the output text file
- The minimum 0.1-second gap prevents overcrowding

### Performance Notes
- Processing time depends on audio file length
- Large files (>10 minutes) may take longer to analyze
- Memory usage scales with audio file size

## Version Information

**Version**: v0.1.0 (Initial Release)

**Compatibility**:
- Tested with Python 3.8+
- Requires librosa 0.9.0+
- Audio formats: MP3, WAV, FLAC, OGG (via librosa)

## License & Credits

This tool uses:
- **librosa**: Audio analysis library
- **numpy**: Numerical computing

Created as a utility for audio/video synchronization workflows. Feel free to modify and adapt for your needs.
