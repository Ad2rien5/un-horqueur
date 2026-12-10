> The data below should in the end be added in the wiki

# Project structure
```
morse_detector/
│
├── main.py                 # Entry point / CLI
├── audio_loader.py         # Load and preprocess audio
├── signal_detector.py      # Detect Morse tones and pauses
├── morse_decoder.py        # Morse-to-text conversion
├── config.py               # Detection parameters
├── requirements.txt
└── README.md
```

# Dependecies
`librosa` handles audio loading and conversion to mono, including WAV, MP3, FLAC and OGG.

# File info
## config
These are starting values. They can be adjusted depending on the recording quality and Morse transmission speed.

## Signal Detector
This is the main signal-processing component.

It:

    Calculates the audio envelope.

    Detects when a Morse tone is present.

    Measures tone durations.

    Measures silence durations.

    Removes very short unwanted detections.

## Morse Decoder
This module converts detected signal durations into dots, dashes, letters and words.

## main
This is the entry point. The user can choose the desired output format.

# Possible improvement
There are a few interesting features we could add later:

    Automatic frequency detection: detect the Morse tone frequency instead of requiring a predefined one.

    Automatic speed detection: better handle transmissions at different WPM (words per minute).

    Noise reduction: improve detection when the recording contains background noise.

    Real-time detection: listen to a microphone and decode Morse live.

    Graphical interface: visualize the audio waveform and detected dots/dashes.

One important note: This is a functional starting implementation, not yet a robust Morse decoder for noisy recordings. The timing thresholds will need testing against real audio, particularly when the transmission speed varies.