ps: to test vosky need to download the models just folow the instructions on vosky documentation



vosky: https://github.com/alphacep/vosk-api/

faster-whisper: https://github.com/SYSTRAN/faster-whisper

whisper(dont on project, but refered in the docs): https://github.com/openai/whisper

# Transcription models

Three engines/approaches are used or considered in this project. This document
explains **when to use each one**.

---

## faster-whisper — default recommendation

Used in `whisper/mic_whisper.py` for real-time microphone transcription.

- **Speed/accuracy trade-off is good on CPU.**
- Low memory usage (int8 quantization by default).
- Fits most machines without a dedicated GPU.
- Built-in VAD filter (`vad_filter=True`) skips silence.
- Language forcing (`language="pt"`) improves Portuguese results.

**Use it when:** you want the best accuracy available on a normal machine
(CPU-only) and you can accept a few seconds of latency. This is the project's
preferred engine.

## Vosk

> Note: "Kosky" in earlier notes refers to **Vosk** — corrected here.

Used in the `vosk/` scripts for real-time microphone and file transcription.

- **Lightweight and fully offline** (no cloud, no downloads at runtime).
- Capable of **real-time, word-by-word streaming** (`PartialResult()`).
- Models are downloaded once and stored locally in `vosk/models/`.
- Includes a large, accurate Portuguese model (FalaBrasil) and small PT/EN
  models.

**Trade-offs vs. faster-whisper:** usually **less accurate**, especially for
spontaneous/telephone speech, but **much lighter** and better suited for
very constrained environments or when latency must be near zero.

**Use it when:** resources are very limited, real-time word-by-word output is
a hard requirement, or the machine must run fully offline.

## Official Whisper (OpenAI) or larger models via faster-whisper

The same `faster-whisper` engine can use bigger models (`medium`, `large-v3`)
or the official OpenAI Whisper when a **decent GPU** is available.

- On a GPU, transcription is **faster AND more accurate** than the CPU
  alternative.
- Larger models produce noticeably better transcripts for noisy audio,
  accents and domain vocabulary (important for emergency calls).

**Use it when:** the machine has a GPU with sufficient VRAM
(≥ 4 GB for `small`, ≥ 8 GB for `medium`/`large`). In that scenario it should
be the pick.

---

## Decision table

| Environment | Speed priority | Accuracy priority |
| --- | --- | --- |
| CPU only | Vosk (small) — near-zero latency | faster-whisper (`small`/`medium`, int8) |
| CPU, very constrained | Vosk (small) | Vosk (pt-fb large, slow) |
| GPU available (≥ 4 GB VRAM) | faster-whisper (`small`) | faster-whisper (`large-v3`)  or ouher model / OpenAI Whisper |

## Recommendation summary

1. **Default:** faster-whisper (`small`, int8, CPU) — best balance.
2. **Lightweight/offline or word-by-word:** Vosk (small PT).
3. **Maximum accuracy (GPU):** faster-whisper `large-v3` or OpenAI Whisper.

---

## Inspirations

- https://github.com/Kabanosk/whisper-website
- https://github.com/openai/whisper/discussions
