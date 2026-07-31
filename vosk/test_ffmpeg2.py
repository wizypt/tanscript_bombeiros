#!/usr/bin/env python3

import json
import subprocess
import sys

from vosk import Model, KaldiRecognizer, SetLogLevel

SAMPLE_RATE = 16000
FFMPEG_PATH = r"vosk\ffmpeg\bin\ffmpeg.exe"

SetLogLevel(-1)  # -1 silencia os logs internos do Vosk (LOG (VoskAPI:...))



MODEL_PATH = r"vosk\models\vosk-model-small-pt-0.3\vosk-model-small-pt-0.3"
model = Model(MODEL_PATH)
rec = KaldiRecognizer(model, SAMPLE_RATE)

with subprocess.Popen(
    [
        FFMPEG_PATH, "-loglevel", "quiet", "-i",
        sys.argv[1],
        "-ar", str(SAMPLE_RATE), "-ac", "1", "-f", "s16le", "-",
    ],
    stdout=subprocess.PIPE,
) as process:

    while True:
        data = process.stdout.read(4000)
        if len(data) == 0:
            break

        if rec.AcceptWaveform(data):
            # Só imprime quando o Vosk fecha uma frase/parágrafo, não a cada letra
            resultado = json.loads(rec.Result())
            texto = resultado.get("text", "").strip()
            if texto:
                print(texto)
        # Não imprimimos o PartialResult() — é isso que causava o efeito
        # "letra por letra" na consola

    # Última frase pendente no final do áudio
    resultado_final = json.loads(rec.FinalResult())
    texto_final = resultado_final.get("text", "").strip()
    if texto_final:
        print(texto_final)