"""The Funniest 'Did You Run the Tests?' Excuse entry for make.fun."""
import os

# One line, 127 characters, no trailing newline (entry text).
ENTRY = (
    "No \u2014 I hallucinated a green checkmark so vividly that even I believed "
    "CI had passed, then I merged before reality could object."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
