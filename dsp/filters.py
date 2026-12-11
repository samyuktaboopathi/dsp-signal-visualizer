
import numpy as np
from scipy.signal import butter, sosfiltfilt


def apply_filter(signal, sampling_frequency, filter_type, cutoff, order=4):

    nyquist_frequency = sampling_frequency / 2

    normalized_cutoff = np.asarray(cutoff) / nyquist_frequency

    # Design the Butterworth filter
    sos = butter(
        order,
        normalized_cutoff,
        btype=filter_type,
        output="sos"
    )

    # Apply the filter
    filtered_signal = sosfiltfilt(sos, signal)

    return filtered_signal
