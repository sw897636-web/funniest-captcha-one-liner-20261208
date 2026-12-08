import os

line = "Please select every crosswalk carefully. Our self-driving cars only brake for verified humans, and you're still unverified."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(line)
