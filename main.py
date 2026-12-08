import os

line = "Thank you for labelling another crosswalk for our self-driving cars. One more and we'll believe you're human; two more and they might even stop for you."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(line)

# Also write the same single line to entry.txt beside this script, so the
# repository itself carries the entry text (not only /output/entry.txt).
# Located via the script's own directory, not the current working directory.
script_dir = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(script_dir, "entry.txt"), "w", encoding="utf-8").write(line)
