cd .
while pgrep -f "tts2.py tr" >/dev/null; do sleep 5; done
python3 conv/tts2.py en act2 act1 act0 les1 les0 > conv/v_en2.log 2>&1
