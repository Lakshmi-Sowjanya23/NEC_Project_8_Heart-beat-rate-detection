import numpy as np
from scipy.signal import detrend
from scipy.fft import fft

# For smoothing BPM
bpm_history = []


def estimate_bpm(signal, fps=30):

    # Need enough samples first
    if len(signal) < 60:
        return 0, 0

    signal = detrend(np.array(signal))

    fft_values = np.abs(fft(signal))

    frequencies = np.fft.fftfreq(
        len(signal),
        d=1 / fps
    )

    # Human heart rate range:
    # 0.8 Hz = 48 BPM
    # 3.0 Hz = 180 BPM
    valid = (
        (frequencies > 0.8) &
        (frequencies < 3.0)
    )

    frequencies = frequencies[valid]
    fft_values = fft_values[valid]

    if len(fft_values) == 0:
        return 0, 0

    peak_frequency = frequencies[
        np.argmax(fft_values)
    ]

    bpm = int(peak_frequency * 60)

    return bpm, round(peak_frequency, 2)


def smooth_bpm(current_bpm):

    global bpm_history

    if current_bpm > 0:
        bpm_history.append(current_bpm)

    if len(bpm_history) > 10:
        bpm_history.pop(0)

    if len(bpm_history) == 0:
        return 0

    return int(sum(bpm_history) / len(bpm_history))