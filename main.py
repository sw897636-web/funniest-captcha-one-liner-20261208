import os

line = "Thank you for labelling another crosswalk for our self-driving cars. One more and we'll believe you're human; two more and they might even stop for you."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(line)
