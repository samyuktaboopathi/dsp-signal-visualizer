
import numpy as np

from dsp.noise import add_gaussian_noise


def test_output_length():

    signal = np.array([1, 2, 3, 4, 5])

    noisy_signal, noise = add_gaussian_noise(
        signal, noise_std=0.5, seed=42
    )

    assert len(noisy_signal) == len(signal)
    assert len(noise) == len(signal)


def test_noise_is_added():

    signal = np.array([1, 2, 3, 4, 5])

    noisy_signal, noise = add_gaussian_noise(
        signal, noise_std=0.5, seed=42
    )

    assert np.allclose(noisy_signal, signal + noise)
    assert not np.array_equal(noisy_signal, signal)


def test_same_seed_produces_same_noise():

    signal = np.array([1, 2, 3, 4, 5])

    noisy1, noise1 = add_gaussian_noise(
        signal, noise_std=0.5, seed=42
    )

    noisy2, noise2 = add_gaussian_noise(
        signal, noise_std=0.5, seed=42
    )

    assert np.array_equal(noise1, noise2)
    assert np.array_equal(noisy1, noisy2)


def test_zero_noise():

    signal = np.array([1, 2, 3, 4, 5])

    noisy_signal, noise = add_gaussian_noise(
        signal, noise_std=0, seed=42
    )

    assert np.array_equal(noisy_signal, signal)
    assert np.all(noise == 0)
