
import numpy as np

from dsp.filters import apply_filter


def test_lowpass_filter():

    sampling_frequency = 1000

    time = np.arange(1000) / sampling_frequency

    signal = (
        np.sin(2 * np.pi * 10 * time)
        + np.sin(2 * np.pi * 100 * time)
    )

    filtered = apply_filter(
        signal, 1000, "lowpass", 20
    )

    # 10 Hz should remain; 100 Hz should be reduced
    assert np.std(filtered) < np.std(signal)


def test_highpass_filter():

    sampling_frequency = 1000

    time = np.arange(1000) / sampling_frequency

    signal = (
        np.sin(2 * np.pi * 10 * time)
        + np.sin(2 * np.pi * 100 * time)
    )

    filtered = apply_filter(
        signal, 1000, "highpass", 20
    )

    # The filtered signal should be different
    assert not np.allclose(filtered, signal)


def test_bandpass_filter():

    sampling_frequency = 1000

    time = np.arange(1000) / sampling_frequency

    signal = (
        np.sin(2 * np.pi * 10 * time)
        + np.sin(2 * np.pi * 100 * time)
    )

    filtered = apply_filter(
        signal, 1000, "bandpass", [8, 15]
    )

    assert np.std(filtered) < np.std(signal)


def test_output_length():

    signal = np.sin(2 * np.pi * 10 * np.arange(1000) / 1000)

    filtered = apply_filter(
        signal, 1000, "lowpass", 20
    )

    assert len(filtered) == len(signal)
