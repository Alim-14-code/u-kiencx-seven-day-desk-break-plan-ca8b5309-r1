#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan -- make.fun entry (u-kiencx-seven-day-desk-break-plan-ca8b5309).

Writes one short 7-day desk-break plan (5 minutes or less a day,
no equipment) to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "5-MINUTE DESK RESET: 7 days, no equipment. Sit tall, feet flat. "
    "Move gently; stop if it hurts. Once a day, mid-morning.\n"
    "\n"
    "D1 UNSTICK: chin tucks x8 (3s); ear-to-shoulder 20s/side; "
    "shoulder rolls x10 each way; far gaze 20s; box breathe 4-4-4-4 x4.\n"
    "D2 EYES FIRST: look 20 ft away 20s x3; slow blinks x10; palm eyes 20s; "
    "neck half-circles x5/side; breathe in 4, out 6 x4.\n"
    "D3 SHOULDER SHELF: blade squeeze 5s x8; overhead reach 15s; "
    "wrist circles x10/side; seated twist 20s/side; breathe 4-6 x4.\n"
    "D4 LOW-BACK RESCUE: seated cat-cow x8 slow; knee-to-chest 20s/leg; "
    "ankle circles x10; stand, hands on hips, gentle arch 10s; breathe 4-6 x4.\n"
    "D5 POSTURE REBOOT: chin tuck + blade squeeze together 5s x8; "
    "chest opener, arms wide, 15s; far gaze 20s; box breathe x4.\n"
    "D6 HIP OPENER: seated figure-4 stretch 20s/side; seated march x10; "
    "calf raises x10; far gaze 20s; breathe 4-6 x4.\n"
    "D7 FULL RESET: favourite move from D1-D6, 1 min each: neck, eyes, "
    "shoulders, back; breathe in 4, out 6 x6. Repeat next week."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
