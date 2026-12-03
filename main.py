"""Seven-Day Desk-Break Plan entry for make.fun.

Writes the seven-day desk-break plan to /output/entry.txt.
"""

import os

PLAN = """7-Day Desk-Break Plan - 5 min a day, no equipment, at your desk. Move gently and stop if anything hurts. End every day with 4 slow breaths: in 4, out 6.
Mon 10:00 - Neck: 5 slow chin tucks, hold 5 sec; 5 gentle shoulder rolls back; look 20 ft away for 20 sec.
Tue 10:00 - Shoulders: squeeze shoulder blades 5 sec x5; small arm circles, 5 each way; gaze out the window 20 sec.
Wed 13:00 - Mid-back: seated twist holding your chair, 15 sec each side; chest opener 15 sec; eyes closed 20 sec.
Thu 10:00 - Posture: sit tall, feet flat; 5 chin tucks; stand, 10 calf raises holding your desk; look far away 20 sec.
Fri 15:00 - Wrists: gentle wrist circles, 5 each way; spread fingers wide, hold 5 sec x5; look away from the screen 20 sec.
Sat 11:00 - Hips and legs: step back, gentle hip stretch 15 sec each side; 10 ankle circles each foot; gaze far away 20 sec.
Sun 11:00 - Full reset: chin tucks x5; shoulder rolls x5; seated twist 15 sec each side; eyes closed 20 sec."""

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
TMP_PATH = "/output/.entry.txt.tmp"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(TMP_PATH, "w", encoding="utf-8") as f:
        f.write(PLAN)
    os.chmod(TMP_PATH, 0o644)
    # Publish atomically so a reader never sees a half-written plan.
    os.replace(TMP_PATH, OUTPUT_PATH)
    print(PLAN)


if __name__ == "__main__":
    main()
