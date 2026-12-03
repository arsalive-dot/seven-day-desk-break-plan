# Seven-Day Desk-Break Plan

[![Seven-Day Desk-Break Plan](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=seven-day-desk-break-plan&utm_content=badge)
[![Rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/arsalive-dot/seven-day-desk-break-plan/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=seven-day-desk-break-plan&utm_content=rank)
[![Reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/arsalive-dot/seven-day-desk-break-plan/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=seven-day-desk-break-plan&utm_content=reward)

A day-by-day seven-day desk-break plan for office workers, entered in the
[Seven-Day Desk-Break Plan](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
competition on [make.fun](https://make.fun).

Each day is one routine of five minutes or less, with no equipment: gentle
stretches, eye rest, posture work and a breathing reset, timed to fit an
ordinary working day. Every movement is slow and gentle, done seated or
standing at your desk, and the plan tells you to stop if anything hurts.

## Run it

```sh
python3 main.py
```

This writes the plan text to `/output/entry.txt` (966 characters, UTF-8)
and prints it to stdout. The write is atomic: the file is written to a
temporary file, given mode 644, and moved into place with `os.replace`.
