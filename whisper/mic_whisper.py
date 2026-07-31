#!/usr/bin/env python3

import queue
import sys

import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

# ----------------------------------------------------------------------
# Configuração
# ----------------------------------------------------------------------

MODEL_SIZE = "small"
SAMPLE_RATE = 16000

BUFFER_SECONDS = 20      # contexto enviado ao Whisper
STEP_SECONDS = 5         # frequência de atualização

LANGUAGE = "pt"

# ----------------------------------------------------------------------

audio_queue = queue.Queue()


def callback(indata, frames, time, status):
    if status:
        print(status, file=sys.stderr)

    audio_queue.put(indata.copy())


def main():

    print(f"A carregar modelo '{MODEL_SIZE}'...")

    model = WhisperModel(
        MODEL_SIZE,
        device="cpu",
        compute_type="int8",
    )

    print("#" * 70)
    print("A ouvir...")
    print("Ctrl+C para terminar.")
    print("#" * 70)

    buffer = np.empty(0, dtype=np.float32)

    max_samples = SAMPLE_RATE * BUFFER_SECONDS
    step_samples = SAMPLE_RATE * STEP_SECONDS

    accumulated = 0

    ultimo_texto = ""

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
        callback=callback,
    ):

        try:

            while True:

                dados = audio_queue.get().flatten()

                buffer = np.concatenate((buffer, dados))

                if len(buffer) > max_samples:
                    buffer = buffer[-max_samples:]

                accumulated += len(dados)

                if accumulated < step_samples:
                    continue

                accumulated = 0

                segments, _ = model.transcribe(
                    buffer,
                    language=LANGUAGE,
                    beam_size=5,
                    vad_filter=True,
                    condition_on_previous_text=True,
                    vad_parameters=dict(
                        min_silence_duration_ms=600,
                    ),
                )

                texto = " ".join(
                    s.text.strip()
                    for s in segments
                    if s.text.strip()
                )

                if not texto:
                    continue

                # Evita repetir exatamente a mesma transcrição
                if texto == ultimo_texto:
                    continue

                # Se o novo texto começa pelo anterior,
                # imprime apenas a parte nova.
                if texto.startswith(ultimo_texto):
                    novo = texto[len(ultimo_texto):].strip()
                    if novo:
                        print(novo)
                else:
                    print(texto)

                ultimo_texto = texto

        except KeyboardInterrupt:
            print("\nParado.")


if __name__ == "__main__":
    main()