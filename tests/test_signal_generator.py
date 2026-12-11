import numpy as np

from dsp.signal_generator import generate_sine_wave


def test_number_of_samples():

    time, signal = generate_sine_wave(
        5, 10, 1000, 1
    )

    assert len(signal) == 1000


def test_signal_amplitude():

    time, signal = generate_sine_wave(
        5, 10, 1000, 1
    )

    assert np.isclose(np.max(signal), 5)
    assert np.isclose(np.min(signal), -5)


def test_time_array():

    time, signal = generate_sine_wave(
        5, 10, 1000, 1
    )

    assert time[0] == 0
    assert np.isclose(time[-1], 0.999)