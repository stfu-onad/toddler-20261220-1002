import os

TEXT = "Mama, my eyes already slept in the car for a whole song, so bedtime is done, it's story time now."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
