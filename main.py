import os

# Entry for "Funniest Error Message for Real Life Wins" (max 180 chars, 25 words).
LINE = "ERROR 0x4C4F5645: partner's 'I'm fine' returned an empty response; retrying with snacks and silence."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
