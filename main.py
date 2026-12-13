import os
text = "$48,900 - Bitcoin just bounced twice off $46,160 support and is reclaiming $48,000, so a modest relief rally, not a breakout, is the base case by Friday."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
