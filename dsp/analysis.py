
import numpy as np


def compute_spectrum(signal, sampling_frequency):

    # Step 1: Find the number of samples
    num_samples = len(signal)

    # Step 2: Calculate FFT
    fft_values = np.fft.rfft(signal)

    # Step 3: Calculate magnitude
    magnitude = np.abs(fft_values) / num_samples

    # Step 4: Correct the one-sided amplitude
    if num_samples % 2 == 0:
        magnitude[1:-1] = magnitude[1:-1] * 2
    else:
        magnitude[1:] = magnitude[1:] * 2

    # Step 5: Generate frequency values
    frequencies = np.fft.rfftfreq(
        num_samples,
        d=1 / sampling_frequency
    )

    return frequencies, magnitude


def find_dominant_frequency(frequencies, magnitude):

    # Ignore the zero-frequency component
    dominant_index = np.argmax(magnitude[1:]) + 1

    return frequencies[dominant_index]
