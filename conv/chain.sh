while pgrep -f "tts2.py ru lut" >/dev/null; do sleep 5; done
export VO=conv/v3 ST=10; python3 conv/tts2.py en quiz words st_t
ST=12 python3 conv/tts2.py tr adem idris nuh hud salih ibrahim act1 act0 act2 les1 les0
