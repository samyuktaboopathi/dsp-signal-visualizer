import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

from dsp.signal_generator import generate_sine_wave
from dsp.noise import add_gaussian_noise
from dsp.filters import apply_filter
from dsp.analysis import compute_spectrum, find_dominant_frequency
st.set_page_config(
    page_title="DSP Signal Visualizer",
    page_icon="📊",
    layout="wide"
)

st.title("Digital Signal Processing Visualizer")

st.write(
    "Generate signals, add Gaussian noise, "
    "apply digital filters and analyse frequency components."
)
st.sidebar.header("Signal Settings")

amplitude = st.sidebar.slider(
    "Amplitude",
    min_value=1.0,
    max_value=10.0,
    value=5.0
)

frequency = st.sidebar.slider(
    "Signal Frequency (Hz)",
    min_value=1,
    max_value=100,
    value=10
)

noise_std = st.sidebar.slider(
    "Noise Intensity",
    min_value=0.0,
    max_value=2.0,
    value=0.8,
    step=0.1
)

st.sidebar.header("Filter Settings")

filter_type = st.sidebar.selectbox(
    "Select Filter",
    ["lowpass", "highpass", "bandpass"]
)

cutoff = st.sidebar.slider(
    "Cutoff Frequency (Hz)",
    min_value=2,
    max_value=200,
    value=20
)

lower_cutoff = st.sidebar.slider(
    "Band-pass Lower Cutoff (Hz)",
    min_value=1,
    max_value=100,
    value=8
)

upper_cutoff = st.sidebar.slider(
    "Band-pass Upper Cutoff (Hz)",
    min_value=2,
    max_value=200,
    value=15
)
sampling_frequency = 1000
duration = 1

time, clean_signal = generate_sine_wave(
    amplitude,
    frequency,
    sampling_frequency,
    duration
)

noisy_signal, noise = add_gaussian_noise(
    clean_signal,
    noise_std=noise_std,
    seed=42
)

if filter_type == "bandpass":

    if upper_cutoff <= lower_cutoff:
        st.error("Upper cutoff must be greater than lower cutoff.")
        st.stop()

    selected_cutoff = [lower_cutoff, upper_cutoff]

else:
    selected_cutoff = cutoff

filtered_signal = apply_filter(
    noisy_signal,
    sampling_frequency=sampling_frequency,
    filter_type=filter_type,
    cutoff=selected_cutoff
)
st.header("Time-Domain Analysis")

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(time, clean_signal, label="Clean Signal")
ax.plot(time, noisy_signal, label="Noisy Signal", alpha=0.6)
ax.plot(time, filtered_signal, label="Filtered Signal")

ax.set_xlabel("Time (seconds)")
ax.set_ylabel("Amplitude")
ax.set_title("Signal Comparison")
ax.legend()
ax.grid(True)

st.pyplot(fig)
plt.close(fig)
st.header("Frequency-Domain Analysis")

frequencies, clean_magnitude = compute_spectrum(
    clean_signal, sampling_frequency
)

_, noisy_magnitude = compute_spectrum(
    noisy_signal, sampling_frequency
)

_, filtered_magnitude = compute_spectrum(
    filtered_signal, sampling_frequency
)

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(frequencies, clean_magnitude, label="Clean Signal")
ax.plot(frequencies, noisy_magnitude, label="Noisy Signal", alpha=0.6)
ax.plot(frequencies, filtered_magnitude, label="Filtered Signal")

ax.set_xlim(0, 100)
ax.set_xlabel("Frequency (Hz)")
ax.set_ylabel("Magnitude")
ax.set_title("Frequency Spectrum Comparison")
ax.legend()
ax.grid(True)

st.pyplot(fig)
plt.close(fig)
dominant_frequency = find_dominant_frequency(
    frequencies,
    filtered_magnitude
)

st.header("Signal Statistics")

col1, col2, col3 = st.columns(3)

col1.metric("Original Frequency", f"{frequency} Hz")

col2.metric(
    "Dominant Filtered Frequency",
    f"{dominant_frequency:.2f} Hz"
)

col3.metric(
    "Number of Samples",
    len(clean_signal)
)