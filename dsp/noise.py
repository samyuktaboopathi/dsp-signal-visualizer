
import numpy as np

def add_gaussian_noise(signal, noise_std, seed=None):

    # Step 1: Create a random number generator
    rng = np.random.default_rng(seed)

    # Step 2: Generate random noise
    noise = rng.normal(
        loc=0,
        scale=noise_std,
        size=signal.shape
    )

    # Step 3: Add noise to the original signal
    noisy_signal = signal + noise

    # Step 4: Return noisy signal and noise
    return noisy_signal, noise
