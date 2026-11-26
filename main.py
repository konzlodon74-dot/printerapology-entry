LINE = "Sorry I went offline mid-thesis — I saw 'final_final_v9' and knew we'd both be lying."

assert 1 <= len(LINE) <= 120, f"LINE must be 1-120 chars, got {len(LINE)}"
assert LINE.strip(), "LINE must not be only whitespace"

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
