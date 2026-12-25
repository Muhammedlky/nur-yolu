while pgrep -f "tts2.py en lut" >/dev/null; do sleep 5; done
VO=conv/v3 ST=12 python3 conv/tts2.py tr les0 les1 act2 act0 act1 ibrahim salih
