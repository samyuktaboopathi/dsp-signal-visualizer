
from dsp.signal_generator import generate_sine_wave
from dsp.noise import add_gaussian_noise
from dsp.filters import apply_filter
from dsp.analysis import compute_spectrum, find_dominant_frequency

import matplotlib.pyplot as plt

# Generate clean signal
time, clean_signal = generate_sine_wave(5, 25, 1000, 1)

# Add noise
noisy_signal, noise = add_gaussian_noise(
    clean_signal,
    noise_std=0.8,
    seed=42
)

# Apply low-pass filter
filtered_signal = apply_filter(
    noisy_signal,
    sampling_frequency=1000,
    filter_type="lowpass",
    cutoff=20
)

# Calculate frequency spectrum
frequencies, clean_magnitude = compute_spectrum(clean_signal, 1000)
_, noisy_magnitude = compute_spectrum(noisy_signal, 1000)
_, filtered_magnitude = compute_spectrum(filtered_signal, 1000)

# Find dominant frequency
dominant_frequency = find_dominant_frequency(
    frequencies,
    clean_magnitude
)

print("Dominant frequency:", dominant_frequency, "Hz")

# Plot frequency spectrum
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.plot(frequencies, clean_magnitude)
plt.title("Clean Signal - Frequency Spectrum")
plt.ylabel("Magnitude")
plt.xlim(0, 100)
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(frequencies, noisy_magnitude)
plt.title("Noisy Signal - Frequency Spectrum")
plt.ylabel("Magnitude")
plt.xlim(0, 100)
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(frequencies, filtered_magnitude)
plt.title("Filtered Signal - Frequency Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.xlim(0, 100)
plt.grid(True)

plt.tight_layout()
plt.show()
