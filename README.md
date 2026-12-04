# FocusDrift CLI

A Python command-line application for logging study and work focus sessions, tracking distraction triggers, and analyzing time-of-day focus patterns with persistent JSON storage (`sessions.json`).

## Features
- Log focus sessions with task/topic, focused minutes, start time (`HH:MM`), and main distraction tag (`None`, `Phone`, `Tired`, `Noise`, `Other`)
- Automatically classify sessions into `Morning`, `Afternoon`, `Evening`, or `Night`
- View all logged sessions with timestamps and distraction tags
- Generate focus insights including total time, average session duration, peak focus time window, and distraction breakdown
- Persist session history in `sessions.json`

## Project Structure
```text
FocusDrift/
├── main.py
├── sessions.json
└── README.md