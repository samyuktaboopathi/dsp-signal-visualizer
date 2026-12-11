import numpy as np
from scipy.signal import square, sawtooth

def generate_sine_wave(amplitude, frequency, sampling_frequency, duration):

    # Step 1: Calculate total number of samples
    num_samples = int(sampling_frequency * duration)

    # Step 2: Generate time array
    time = np.arange(num_samples) / sampling_frequency

    # Step 3: Generate sine wave
    signal = amplitude * np.sin(2 * np.pi * frequency * time)

    # Step 4: Return time and signal
    return time, signal
def generate_square_wave(amplitude, frequency, sampling_frequency, duration):

    num_samples = int(sampling_frequency * duration)

    time = np.arange(num_samples) / sampling_frequency

    signal = amplitude * square(2 * np.pi * frequency * time)

    return time, signal
def generate_triangle_wave(amplitude, frequency, sampling_frequency, duration):

    num_samples = int(sampling_frequency * duration)

    time = np.arange(num_samples) / sampling_frequency

    signal = amplitude * sawtooth(
        2 * np.pi * frequency * time,
        width=0.5
    )

    return time, signal