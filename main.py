import os

line = "Please click 'I'm not a robot' again, but slower. You did it in 0.4 seconds, and only a robot is ever that sure."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(line)
