#!/bin/bash
# Araçları kurar. Yalnız test: bash conv/kur.sh   Seslendirme de: bash conv/kur.sh ses
set -e
pip install --break-system-packages playwright numpy opencv-python-headless pillow soundfile scipy
python3 -m playwright install --with-deps chromium
if [ "$1" = ses ]; then
  pip install --break-system-packages sherpa-onnx; mkdir -p voices/wb
  B=https://github.com/k2-fsa/sherpa-onnx/releases/download
  curl -fL $B/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj -C voices
  curl -fL $B/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C voices
  curl -fL $B/asr-models/sherpa-onnx-whisper-base.tar.bz2 | tar xj -C voices/wb
fi
