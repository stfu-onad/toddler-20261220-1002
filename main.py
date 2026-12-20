import os

# One toddler bedtime-negotiation line (97 chars, limit 120).
# The joke: a whole song of car-sleep supposedly settles bedtime,
# so the only thing left is story time.
OPENING = "Mama, my eyes already slept in the car for a whole song,"
PUNCHLINE = "so bedtime is done, it's story time now."

TEXT = OPENING + " " + PUNCHLINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
