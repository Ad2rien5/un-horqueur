import numpy as np
from scipy.signal import butter, sosfilt


def bandpass_filter(audio, sample_rate, frequency):
    """
    Keep frequencies around the expected Morse tone.
    """

    low = max(50, frequency - 200)
    high = min(sample_rate / 2 - 100, frequency + 200)

    if low >= high:
        return audio

    sos = butter(
        4,
        [low, high],
        btype="bandpass",
        fs=sample_rate,
        output="sos"
    )

    return sosfilt(sos, audio)


def calculate_envelope(audio, sample_rate, frame_duration):
    """
    Calculate RMS energy for successive audio frames.
    """

    frame_size = max(
        1,
        int(sample_rate * frame_duration)
    )

    frame_count = len(audio) // frame_size

    if frame_count == 0:
        raise ValueError("Audio is too short.")

    trimmed = audio[:frame_count * frame_size]

    frames = trimmed.reshape(frame_count, frame_size)

    envelope = np.sqrt(
        np.mean(frames ** 2, axis=1)
    )

    return envelope


def detect_segments(envelope, frame_duration, threshold_ratio=0.18):
    """
    Convert the envelope into alternating tone/silence segments.

    Returns:
        [(is_tone, duration), ...]
    """

    peak = np.max(envelope)

    if peak <= 1e-8:
        raise ValueError("No detectable audio signal.")

    noise_floor = np.percentile(envelope, 20)

    threshold = max(
        peak * threshold_ratio,
        noise_floor * 2.5
    )

    active = envelope > threshold

    # Fill isolated inactive frames inside tones
    for i in range(1, len(active) - 1):
        if active[i - 1] and active[i + 1]:
            active[i] = True

    segments = []

    current_state = active[0]
    count = 1

    for state in active[1:]:

        if state == current_state:
            count += 1

        else:
            segments.append((
                bool(current_state),
                count * frame_duration
            ))

            current_state = state
            count = 1

    segments.append((
        bool(current_state),
        count * frame_duration
    ))

    return segments


def detect_morse_signal(audio, sample_rate, config):
    """
    Complete signal detection pipeline.
    """

    filtered = bandpass_filter(
        audio,
        sample_rate,
        config.tone_frequency
    )

    envelope = calculate_envelope(
        filtered,
        sample_rate,
        config.frame_duration
    )

    segments = detect_segments(
        envelope,
        config.frame_duration,
        config.threshold_ratio
    )

    # Remove very short tone detections
    cleaned = []

    for is_tone, duration in segments:

        if (
            is_tone
            and duration < config.min_tone_duration
        ):
            continue

        cleaned.append((is_tone, duration))

    return cleaned