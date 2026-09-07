# -*- coding: utf-8 -*-
import sys
import wave
import numpy as np

def analyze_audio(wav_path):
    with wave.open(wav_path, 'rb') as wf:
        n_channels = wf.getnchannels()
        sampwidth = wf.getsampwidth()
        framerate = wf.getframerate()
        n_frames = wf.getnframes()
        data = wf.readframes(n_frames)

    duration = n_frames / framerate
    audio = np.frombuffer(data, dtype=np.int16).astype(np.float32)
    if n_channels == 2:
        audio = audio.reshape(-1, 2).mean(axis=1)

    print("--- Audio Profile ---")
    print(f"Duration: {duration:.2f}s | Sample Rate: {framerate}Hz | Channels: {n_channels}")

    total_secs = int(np.ceil(duration))
    print("\n--- Energy Curve (RMS per second) ---")
    rms_values = []
    for i in range(total_secs):
        start = int(i * framerate)
        end = min(int((i + 1) * framerate), len(audio))
        chunk = audio[start:end]
        rms = np.sqrt(np.mean(chunk**2)) if len(chunk) > 0 else 0
        rms_values.append(rms)
        bar = "#" * int(rms / max(max(rms_values), 1) * 30)
        print(f"{i:02d}s - {i+1:02d}s: {rms:8.1f} | {bar}")

    peak_idx = int(np.argmax(rms_values))
    print(f"\nRecommended Audio Drop / Climax Timestamp: ~{peak_idx}.0s - {peak_idx + 1}.0s (RMS: {rms_values[peak_idx]:.1f})")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python audio_beat_analyzer.py <audio.wav>")
        sys.exit(1)
    analyze_audio(sys.argv[1])
