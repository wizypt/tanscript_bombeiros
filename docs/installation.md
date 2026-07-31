# Installation

> These commands are taken directly from the repository's own scripts and
> comments. The project has **no `requirements.txt`/`pyproject.toml`** yet —
> dependencies are installed ad-hoc via `pip`.

---

## 1. Clone the repository

```bash
git clone git@github.com:wizypt/tanscript_bombeiros.git
cd tanscript_bombeiros
```

(If you are working on this machine, the folder already exists.)

## 2. Set up a Python environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

## 3. Install dependencies
folow the orginal updated instructions 

vosky: https://github.com/alphacep/vosk-api/

faster-whisper: https://github.com/SYSTRAN/faster-whisper


The repository uses **Python 3** with these packages:

```bash
pip install vosk sounddevice --break-system-packages
```

- `vosk` — offline speech recognition engine
- `sounddevice` — microphone/audio capture

For the **faster-whisper** path (`whisper/mic_whisper.py`):

```bash
pip install faster-whisper sounddevice numpy --break-system-packages
```

> The `--break-system-packages` flag comes from the comments inside
> `vosk/transcrever_microfone.py`. If you use a virtual environment you can
> drop it.

## 4. Download the models

### Vosk (stored locally in `vosk/models/`)

| Model | Zip size | Extracted size | URL |
| --- | --- | --- | --- |
| `vosk-model-small-pt-0.3` (PT, fast) | ~31 MB | ~51 MB | https://alphacephei.com/vosk/models/vosk-model-small-pt-0.3.zip |
| `vosk-model-pt-fb-v0.1.1` (PT FalaBrasil, accurate) | ~1.6 GB | ~2.6 GB | https://alphacephei.com/vosk/models/vosk-model-pt-fb-v0.1.1-20220516_2113.zip |
| `vosk-model-small-en-us-0.15` (EN, fast) | ~39 MB | ~68 MB | https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip |

Download and unzip into `vosk/models/`, keeping the extracted folder name.
The scripts reference paths like:

```
vosk\models\vosk-model-small-pt-0.3\vosk-model-small-pt-0.3
```

### faster-whisper (auto-downloaded on first run)

`faster-whisper` downloads the model (default `small`) automatically on the
first execution. Models are cached under the Hugging Face cache directory:

```
~/.cache/huggingface/  (Linux/macOS)
C:\Users\<user>\.cache\huggingface\  (Windows)
```

Model sizes for reference:

| Model | Approx. size |
| --- | --- |
| `tiny` | ~75 MB |
| `base` | ~145 MB |
| `small` | ~480 MB |
| `medium` | ~1.5 GB |
| `large-v3` | ~3 GB |

You can change `MODEL_SIZE` at the top of `whisper/mic_whisper.py`
(currently `"small"`).

## 5. Run the scripts

### Vosk — real-time microphone (Portuguese)

```bash
cd vosk
python transcrever_microfone.py
```

Or the fuller sample (`-l` lists devices, `-f` saves audio):

```bash
cd vosk
python test_microphone.py -l
python test_microphone.py -f capture.raw
```

### Vosk — pre-recorded file

```bash
cd <repo root>
python vosk/test_ffmpeg2.py "path\to\audio.mp3"
```

(The bundled `vosk\ffmpeg\bin\ffmpeg.exe` decodes the file to 16 kHz mono.)

### faster-whisper — real-time microphone (Portuguese)

```bash
cd whisper
python mic_whisper.py
```

---

## Hardware requirements

| Scenario | Minimum (CPU only) | Recommended (GPU) |
| --- | --- | --- |
| Vosk `small` (PT) | Any modern CPU; ~500 MB RAM | Not needed |
| Vosk `pt-fb` (large) | CPU works but slow; several GB RAM | — |
| faster-whisper `small` (`int8`) | Any modern CPU; a few GB RAM; slow-ish real-time | GPU with ≥ 4 GB VRAM |
| faster-whisper `medium`/`large` | Not practical on CPU | GPU with ≥ 8 GB VRAM |

The current `whisper/mic_whisper.py` uses `device="cpu"` and
`compute_type="int8"` — it runs without a GPU but with a latency trade-off.
