import numpy as np
from scipy.fft import rfft, rfftfreq

NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F',
              'F#', 'G', 'G#', 'A', 'A#', 'B']

A4_FREQ = 440.0


def detect_pitch(samples: np.ndarray, sample_rate=44100):
    """Return the dominant frequency from audio samples."""
    if len(samples) == 0:
        return 0.0

    # Apply a Hanning window to reduce spectral leakage
    windowed = samples * np.hanning(len(samples))
    fft = np.abs(rfft(windowed))
    freqs = rfftfreq(len(samples), 1 / sample_rate)

    peak_idx = np.argmax(fft)
    return freqs[peak_idx]


def freq_to_note(freq: float):
    """Return (note_name, cents_deviation) for a frequency."""
    if freq <= 0:
        return ("-", 0.0)

    # Calculate semitone difference from A4
    semitones = 12 * np.log2(freq / A4_FREQ)
    note_index = int(round(semitones)) % 12
    note_name = NOTE_NAMES[note_index]
    cents = (semitones - round(semitones)) * 100
    return (note_name, cents)
