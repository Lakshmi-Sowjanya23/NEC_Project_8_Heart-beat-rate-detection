import numpy as np

signal_buffer = []

BUFFER_SIZE = 300

def extract_green_signal(roi):

    if roi.size == 0:
        return None

    green_channel = roi[:, :, 1]

    mean_green = np.mean(green_channel)

    return mean_green


def update_signal_buffer(value):

    global signal_buffer

    signal_buffer.append(value)

    if len(signal_buffer) > BUFFER_SIZE:
        signal_buffer.pop(0)

    return signal_buffer