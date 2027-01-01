import argparse

from src.config import MorseConfig
from src.audio_loader import load_audio
from src.signal_detector import detect_morse_signal
from src.morse_decoder import decode_segments, morse_to_text
from src.ai_checker import analyze_morse, AICheckError


def main():

    parser = argparse.ArgumentParser(
        description="Morse code audio detector"
    )

    parser.add_argument(
        "audio",
        help="Path to the audio file"
    )

    parser.add_argument(
        "--format",
        choices=["morse", "text", "both"],
        default="both",
        help="Output format"
    )

    parser.add_argument(
        "--frequency",
        type=int,
        default=700,
        help="Expected Morse tone frequency in Hz"
    )

    parser.add_argument(
        "--check",
        action="store_true",
        help="Ask Claude to check the decoded text (needs ANTHROPIC_API_KEY)"
    )

    args = parser.parse_args()

    config = MorseConfig(
        tone_frequency=args.frequency
    )

    try:

        print("[INFO] Loading audio...")

        audio, sample_rate = load_audio(
            args.audio,
            config.sample_rate
        )

        print("[INFO] Detecting Morse signal...")

        segments = detect_morse_signal(
            audio,
            sample_rate,
            config
        )

        print("[INFO] Decoding...")

        morse = decode_segments(
            segments,
            config
        )

        text = morse_to_text(morse)

        print("\n========== RESULT ==========\n")

        if args.format in ("morse", "both"):
            print("Morse code:")
            print(morse)

        if args.format in ("text", "both"):
            print("\nDecoded text:")
            print(text)

        print("\n============================")

        if args.check:
            print("\n[INFO] Asking Claude to check the result...\n")
            try:
                print(analyze_morse(morse, text))
            except AICheckError as error:
                print(f"[WARNING] AI check skipped: {error}")

    except Exception as error:

        print(f"[ERROR] {error}")


if __name__ == "__main__":
    main()