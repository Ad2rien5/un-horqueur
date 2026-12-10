import numpy as np


MORSE_CODE = {
    ".-": "A",
    "-...": "B",
    "-.-.": "C",
    "-..": "D",
    ".": "E",
    "..-.": "F",
    "--.": "G",
    "....": "H",
    "..": "I",
    ".---": "J",
    "-.-": "K",
    ".-..": "L",
    "--": "M",
    "-.": "N",
    "---": "O",
    ".--.": "P",
    "--.-": "Q",
    ".-.": "R",
    "...": "S",
    "-": "T",
    "..-": "U",
    "...-": "V",
    ".--": "W",
    "-..-": "X",
    "-.--": "Y",
    "--..": "Z",

    "-----": "0",
    ".----": "1",
    "..---": "2",
    "...--": "3",
    "....-": "4",
    ".....": "5",
    "-....": "6",
    "--...": "7",
    "---..": "8",
    "----.": "9",

    ".-.-.-": ".",
    "--..--": ",",
    "..--..": "?",
    "-.-.--": "!",
    "-..-.": "/",
}


def estimate_dot_duration(tone_durations):
    """
    Estimate the basic Morse unit using two-cluster
    duration separation.
    """

    durations = np.array(tone_durations, dtype=float)

    if len(durations) == 0:
        raise ValueError("No Morse tones detected.")

    low = np.min(durations)
    high = np.max(durations)

    if high / max(low, 1e-6) < 1.5:
        return float(np.median(durations))

    # Simple 1D two-cluster separation
    centers = np.array([low, high])

    for _ in range(20):

        distances = np.abs(
            durations[:, None] - centers[None, :]
        )

        labels = np.argmin(distances, axis=1)

        new_centers = centers.copy()

        for i in range(2):
            cluster = durations[labels == i]

            if len(cluster):
                new_centers[i] = np.mean(cluster)

        if np.allclose(centers, new_centers):
            break

        centers = new_centers

    return float(np.min(centers))


def merge_segments(segments):
    """
    Merge consecutive segments having the same state.
    """

    merged = []

    for is_tone, duration in segments:

        if merged and merged[-1][0] == is_tone:
            previous_state, previous_duration = merged[-1]

            merged[-1] = (
                previous_state,
                previous_duration + duration
            )

        else:
            merged.append((is_tone, duration))

    return merged


def decode_segments(segments, config):
    """
    Convert signal segments into Morse notation.

    Output example:
        .... . .-.. .-.. --- / .-- --- .-. .-.. -..
    """

    segments = merge_segments(segments)

    tone_durations = [
        duration
        for is_tone, duration in segments
        if is_tone
    ]

    dot_duration = estimate_dot_duration(tone_durations)

    result = []
    current_letter = ""

    for is_tone, duration in segments:

        if is_tone:

            if duration > dot_duration * config.dash_ratio:
                current_letter += "-"
            else:
                current_letter += "."

        else:

            if duration > dot_duration * config.word_gap_ratio:

                if current_letter:
                    result.append(current_letter)
                    current_letter = ""

                if result and result[-1] != "/":
                    result.append("/")

            elif duration > dot_duration * config.letter_gap_ratio:

                if current_letter:
                    result.append(current_letter)
                    current_letter = ""

    if current_letter:
        result.append(current_letter)

    return " ".join(result)


def morse_to_text(morse):
    """
    Convert Morse notation into readable text.
    """

    words = morse.split(" / ")

    decoded_words = []

    for word in words:

        letters = word.split()

        decoded = "".join(
            MORSE_CODE.get(letter, "?")
            for letter in letters
        )

        decoded_words.append(decoded)

    return " ".join(decoded_words)