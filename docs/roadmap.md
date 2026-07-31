# Roadmap

## Current state

The repository contains working **proof-of-concept** scripts for Vosk and
faster-whisper. Both engines transcribe audio (microphone or pre-recorded
file) and print text to the console. There is no persistence, no API, no UI
and no packaging yet.



## Next steps
- [  ] Chose the best model / engine :  [Transcription models](docs/transcription-models.md) — faster-whisper vs. Vosk vs. Whisper/GPU, decision table

- [ ] **Output/storage is missing** — today transcripts go only to the
      console. The pipeline should write to a text file, JSON and/or a
      database (see the architecture doc — this is the missing last stage).
- [ ] **No dependency manifest** — there is no `requirements.txt` /
      `pyproject.toml`; `pip install` commands are hardcoded in script
      comments. Add a proper manifest (and ideally `pip freeze`).
- [ ] **Vosk path config hardcoded** — `MODEL_PATH` in
      `vosk/transcrever_microfone.py` points at a fixed folder name; the
      FalaBrasil large model (`vosk-model-pt-fb-*`) is downloaded but never
      wired into a script.
- [ ] **Duplication across scripts** — `vosk/test_microphone.py` and
      `vosk/transcrever_microfone.py` overlap heavily; `test_ffmpeg2.py` is
      a test file using `sys.argv[1]` with no argument validation. A single
      shared pipeline module would remove the duplication.
- [ ] **ffmpeg path hardcoded** — `FFMPEG_PATH` in `test_ffmpeg2.py` is a
      Windows-specific relative path (`vosk\ffmpeg\bin\ffmpeg.exe`);
      portability is limited.
- [ ] **Git hygiene** — `vosk/models/` and `vosk/ffmpeg/` (large binaries)
      are tracked in the repo; consider moving them out via `.gitignore` +
      a download script.

## Short/medium-term improvements

- **Speaker diarization** — distinguish call agent vs. caller, a key feature
  for emergency lines ("who said what").
- **Real-time streaming improvements** — faster-whisper currently re-
  transcribes a sliding 20 s buffer every 5 s; reduce latency further with
  chunked streaming or switch to Vosk partial results when latency wins.
- **Critical keyword detection** — alert on high-priority words (address,
  "fire", "injured", phone numbers, etc.) as soon as they are transcribed.
- **Timestamped transcript** — emit time offsets per segment for playback
  review and reporting.
- **Persistent storage + retrieval** — save transcripts to JSON/database with
  search and export (PDF/CSV) for incident reports.
- **GPU support switch** — make `device`/`compute_type` configurable in
  `whisper/mic_whisper.py` so GPU machines automatically use larger models.
- **Pre-recorded call file ingestion** — a first-class script for batch
  transcribing recordings (the `test_ffmpeg2.py` approach, polished).
- **Docker / packaging** — reproducible environment for deploying on call
  center hardware.
