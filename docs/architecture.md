# Architecture

This project transcribes **call audio** with the goal of **speeding up the
process of saving the person** — it is designed for emergency/support lines
where response time is critical and fast, reliable call transcription helps
the team act faster.

---

## Flow overview

```mermaid
flowchart LR
    A[Audio capture] --> B[Pre-processing]
    B --> C[Transcription engine]
    C --> D[Output: text to console]

    A1[Microphone / line-in] --> A
    A2[Pre-recorded file] --> A
    B1[16 kHz, mono resample via ffmpeg] --> B
    C1[Vosk] --> C
    C2[faster-whisper] --> C
```

Two input modes are currently handled:

1. **Pre-recorded audio files** — decoded and resampled to 16 kHz mono with
   the bundled `ffmpeg` and transcribed offline.
2. **Real-time microphone streaming** — audio blocks are captured from the
   microphone and transcribed incrementally while the call is happening.

> **Note:** the repository does not yet implement persistent output
> (text file / JSON / database). Today everything is printed to the console —
> see [roadmap.md](roadmap.md) for the next steps.

---

## Repository layout

```
tanscript_bombeiros/
├── vosk/
│   ├── ffmpeg/                     # bundled FFmpeg binaries (Windows build)
│   │   └── bin/ffmpeg.exe
│   ├── models/                     # local Vosk models (pt-small, pt-FalaBrasil, en-small)
│   ├── test_ffmpeg2.py             # transcribe a pre-recorded file (ffmpeg + Vosk)
│   ├── test_microphone.py          # mic transcription, Vosk (official sample adapted)
│   ├── transcrever_microfone.py    # real-time mic transcription, Vosk (pt-small)
│   └── testes/                     # sample media files for tests
│       ├── musica_pt_1.mp3
│       ├── test.wav
│       ├── video_em_ingles.mp4
│       └── video_em_pt_1.mp3
└── whisper/
    └── mic_whisper.py              # real-time mic transcription, faster-whisper (pt)
```

### Module by module

| Module | Role |
| --- | --- |
| `vosk/ffmpeg/` | Bundled FFmpeg (Windows build) used only to decode/resample audio files to the format Vosk expects (16 kHz, mono, `s16le`). |
| `vosk/models/` | Local Vosk models, unzipped and referenced by path (no automatic download at runtime). |
| `vosk/test_ffmpeg2.py` | File transcription path: `ffmpeg → Vosk KaldiRecognizer`; feeds decoded audio in chunks and prints finished sentences only. |
| `vosk/test_microphone.py` | Microphone path with Vosk (official Vosk sample adapted); supports `--list-devices`, `--device`, `--filename` (dump to file). |
| `vosk/transcrever_microfone.py` | Simplified real-time mic transcription with Vosk (`sounddevice` + `KaldiRecognizer`), showing partial results. |
| `vosk/testes/` | Test media files used to validate the file-transcription pipeline. |
| `whisper/mic_whisper.py` | Real-time mic transcription with **faster-whisper**: sliding buffer (20 s) re-transcribed every 5 s, VAD filtering, deduplicates repeated text. |

---

## Where the transcription engine choice fits

The transcription engine is a **swappable module** in the middle of the
pipeline:

- `audio capture` is common to both engines (`sounddevice` for the mic,
  `ffmpeg` for files).
- **Vosk** is used in the `vosk/` scripts — lightweight, offline,
  word-by-word capable.
- **faster-whisper** is used in `whisper/mic_whisper.py` — better accuracy,
  used by default for real-time mic work.

The input to each engine is the same: 16 kHz mono PCM audio. The output is
text lines printed to the console. Because of this, switching engines only
changes the middle step — no changes are required in capture or output code.

See [transcription-models.md](transcription-models.md) for the full comparison
and when to use each engine.
