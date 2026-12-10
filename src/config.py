from dataclasses import dataclass


@dataclass
class MorseConfig:
    sample_rate: int = 22050

    # Expected Morse transmission frequency
    tone_frequency: int = 700

    # Signal detection
    frame_duration: float = 0.01
    threshold_ratio: float = 0.18

    # Timing tolerance
    min_tone_duration: float = 0.025

    # Morse timing ratios
    dash_ratio: float = 2.0
    letter_gap_ratio: float = 2.0
    word_gap_ratio: float = 5.0