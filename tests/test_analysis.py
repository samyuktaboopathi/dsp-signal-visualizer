
import numpy as np
from dsp.analysis import compute_spectrum, find_dominant_frequency


def test_frequency_array_length():
    signal = np.sin(2 * np.pi * 10 * np.arange(1000) / 1000)

    frequencies, magnitude = compute_spectrum(signal, 1000)

    assert len(frequencies) == 501
    assert len(magnitude) == 501


def test_frequency_resolution():
    signal = np.sin(2 * np.pi * 10 * np.arange(1000) / 1000)

    frequencies, magnitude = compute_spectrum(signal, 1000)

    assert frequencies[1] - frequencies[0] == 1


def test_dominant_frequency():
    signal = np.sin(2 * np.pi * 10 * np.arange(1000) / 1000)

    frequencies, magnitude = compute_spectrum(signal, 1000)

    dominant_frequency = find_dominant_frequency(frequencies, magnitude)

    assert dominant_frequency == 10


def test_peak_magnitude():
    signal = 5 * np.sin(2 * np.pi * 10 * np.arange(1000) / 1000)

    frequencies, magnitude = compute_spectrum(signal, 1000)

    assert np.isclose(magnitude[10], 5)

