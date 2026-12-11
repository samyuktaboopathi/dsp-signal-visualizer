# DSP Signal Visualizer

An interactive Digital Signal Processing (DSP) application built using Python and Streamlit. It allows users to generate sine waves, introduce Gaussian noise, apply digital filters, and analyse signals in both the time and frequency domains.

## Features

- **Signal Generation:** Generate sine waves with adjustable amplitude and frequency.
- **Gaussian Noise Addition:** Add reproducible Gaussian noise with adjustable intensity.
- **Digital Filtering:** Apply Butterworth low-pass, high-pass, and band-pass filters.
- **Time-Domain Analysis:** Compare clean, noisy, and filtered signals.
- **Frequency-Domain Analysis:** Visualise and compare FFT magnitude spectra.
- **Dominant Frequency Detection:** Identify the dominant frequency of the filtered signal.
- **Signal Statistics:** Display original frequency, dominant filtered frequency, and number of samples.
- **Interactive Dashboard:** Adjust signal and filter parameters through Streamlit controls.

## Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib
- Streamlit
- Pytest

## Project Structure

```text
dsp-signal-visualizer/
├── app.py
├── dsp/
│   ├── __init__.py
│   ├── signal_generator.py
│   ├── noise.py
│   ├── filters.py
│   └── analysis.py
├── tests/
│   ├── test_signal_generator.py
│   ├── test_noise.py
│   ├── test_filters.py
│   └── test_analysis.py
├── screenshots/
└── README.md
```

## Testing

Automated unit tests are implemented using Pytest.

**Current test results: 15 tests passed.**
## Application Screenshot

![DSP Signal Visualizer](screenshots/dsp-dashboard.png)
### Filter Analysis

![DSP Filter Analysis](screenshots/dsp-filter-analysis.png)