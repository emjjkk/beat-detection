'''
    librosa.py

    This script implements the core functionality of beat detection using the library essentia 
    for testing and demonstration purposes

    Dependencies:
        - librosa: Audio and music analysis library (install via: pip install librosa)
        - numpy: Numerical computing library

    Usage
        - python librosa.py <audio_file> [--out <text_file>] [--edl <edl_file>] [--fps <fps_value>] [--method <detection_method>]

    Arguments:
        file : Path to input audio file (supports MP3, WAV, and other formats)
        --out : Output text file for beat timestamps (default: beats.txt)
        --edl : Output EDL file for video editing markers (default: markers.edl)
        --fps : Timeline frames per second for EDL timecode (default: 30)
        --method : Detection method: "beat" (rhythmic), "onset" (transients), or "both" (default: beat)

'''

import argparse
import librosa
import numpy as np

def format_timestamp(seconds):
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    milliseconds = int((seconds - int(seconds)) * 1000)
    return f"{minutes:02d}:{secs:02d}:{milliseconds:03d}"

def seconds_to_timecode(seconds, fps=24):
    """Convert seconds to SMPTE timecode format (HH:MM:SS:FF)"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    frames = int((seconds % 1) * fps)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}:{frames:02d}"

def main():
    parser = argparse.ArgumentParser(
        description="Detect beat timestamps from audio and create EDL markers"
    )
    parser.add_argument("file", help="Path to audio file (mp3/wav)")
    parser.add_argument("--out", help="Output text file", default="output/beats.txt")
    parser.add_argument("--edl", help="Output EDL file", default="output/markers.edl")
    parser.add_argument("--fps", type=int, default=30, help="Timeline FPS")
    parser.add_argument("--method", default="beat", choices=["beat", "onset", "both"],
                       help="Detection method: beat (rhythmic), onset (transients), or both")
    args = parser.parse_args()

    print("Loading audio...")
    y, sr = librosa.load(args.file)

    beats = []
    
    if args.method in ["beat", "both"]:
        print("Detecting beats using beat tracker...")
        # Get tempo and beat frames
        tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr, units='time')
        # Handle tempo as array or scalar
        tempo_value = tempo[0] if hasattr(tempo, '__len__') else tempo
        print(f"Detected tempo: {tempo_value:.1f} BPM")
        beats.extend(beat_frames)
    
    if args.method in ["onset", "both"]:
        print("Detecting onsets...")
        onsets = librosa.onset.onset_detect(
            y=y,
            sr=sr,
            units="time",
            backtrack=True
        )
        beats.extend(onsets)
    
    # Sort and remove duplicates (keep unique beats within 0.05s tolerance)
    beats = sorted(set([round(float(t), 3) for t in beats]))
    
    # Optional: Remove beats that are too close together
    filtered_beats = []
    last_beat = -1
    min_gap = 0.1  # minimum 0.1 seconds between beats
    for beat in beats:
        if beat - last_beat >= min_gap:
            filtered_beats.append(beat)
            last_beat = beat
    
    beats = filtered_beats

    # Save to text file
    with open(args.out, "w") as f:
        for t in beats:
            f.write(f"{t}\n")
    print(f"Saved {len(beats)} beats to {args.out}")

    # Create EDL file
    create_edl_markers(beats, args.edl, args.fps)
    
    print(f"\nTotal beats detected: {len(beats)}")
    print(f"\nFirst 10 beats:")
    for i, t in enumerate(beats[:10], 1):
        print(f"{i}. {format_timestamp(t)} ({t:.3f}s)")

def create_edl_markers(times, output_file, fps=30):
    """Create an EDL file with markers from a list of seconds"""
    
    # Create EDL content
    edl_lines = ["TITLE: Timeline Markers", "FCM: NON-DROP FRAME", ""]
    
    for i, time in enumerate(times, 1):
        tc = seconds_to_timecode(time, fps)
        edl_lines.append(f"{i:03d}  001      V     C        {tc} {tc} {tc} {tc}")
        edl_lines.append(f"* FROM CLIP NAME: Marker {i}")
        edl_lines.append(f"|M:{tc}|Beat {i}")
        edl_lines.append("")
    
    # Write EDL file
    with open(output_file, 'w') as f:
        f.write('\n'.join(edl_lines))
    
    print(f"EDL file created: {output_file}")

if __name__ == "__main__":
    main()