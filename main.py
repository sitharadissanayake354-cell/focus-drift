import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).parent / "sessions.json"
DISTRACTIONS = {"None", "Phone", "Tired", "Noise", "Other"}


def load_sessions():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_sessions(sessions):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(sessions, f, indent=2, ensure_ascii=False)


def get_time_period(hour):
    if 5 <= hour < 12:
        return "Morning"
    if 12 <= hour < 17:
        return "Afternoon"
    if 17 <= hour < 22:
        return "Evening"
    return "Night"


def log_session(sessions):
    print("\n--- Log Focus Session ---")
    task = input("Task / Study topic: ").strip()
    minutes_raw = input("Focused minutes (e.g. 45): ").strip()
    start_time = input("Start time HH:MM [current time]: ").strip()
    distraction = input("Main distraction (None / Phone / Tired / Noise / Other) [None]: ").strip().capitalize()

    if not task:
        print("Task / Study topic cannot be empty.")
        return

    if not minutes_raw.isdigit() or int(minutes_raw) <= 0:
        print("Please enter a valid positive number for minutes.")
        return
    minutes = int(minutes_raw)

    if start_time:
        try:
            parsed_time = datetime.strptime(start_time, "%H:%M")
            formatted_time = parsed_time.strftime("%H:%M")
            period = get_time_period(parsed_time.hour)
        except ValueError:
            print("Invalid time format. Using current time.")
            now = datetime.now()
            formatted_time = now.strftime("%H:%M")
            period = get_time_period(now.hour)
    else:
        now = datetime.now()
        formatted_time = now.strftime("%H:%M")
        period = get_time_period(now.hour)

    if not distraction:
        distraction = "None"
    elif distraction not in DISTRACTIONS:
        print("Unknown distraction tag. Using 'Other'.")
        distraction = "Other"

    session = {
        "id": len(sessions) + 1,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "start_time": formatted_time,
        "period": period,
        "task": task,
        "minutes": minutes,
        "distraction": distraction,
    }
    sessions.append(session)
    save_sessions(sessions)
    print(f"Session #{session['id']} logged ({minutes} mins | {period} | Distraction: {distraction}).")


def view_sessions(sessions):
    if not sessions:
        print("\nNo focus sessions logged yet.")
        return

    print(f"\n--- Logged Focus Sessions ({len(sessions)}) ---")
    for s in sessions:
        print(
            f"#{s['id']} [{s['date']} {s['start_time']} - {s['period']}] "
            f"{s['task']} -> {s['minutes']} mins | Distraction: {s['distraction']}"
        )


def view_insights(sessions):
    if not sessions:
        print("\nLog at least one session to see insights.")
        return

    total_mins = sum(s.get("minutes", 0) for s in sessions)
    avg_mins = total_mins / len(sessions)

    period_totals = {}
    distraction_counts = {}

    for s in sessions:
        p = s.get("period", "Other")
        d = s.get("distraction", "None")
        m = s.get("minutes", 0)
        period_totals[p] = period_totals.get(p, 0) + m
        distraction_counts[d] = distraction_counts.get(d, 0) + 1

    best_period = max(period_totals, key=period_totals.get)
    top_distraction = max(distraction_counts, key=distraction_counts.get)

    print("\n--- Focus & Drift Insights ---")
    print(f"Total Sessions      : {len(sessions)}")
    print(f"Total Focus Time    : {total_mins} mins ({total_mins / 60:.1f} hrs)")
    print(f"Average Session     : {avg_mins:.1f} mins")
    print(f"Peak Focus Period   : {best_period} ({period_totals[best_period]} mins)")
    print(f"Top Distraction Tag : {top_distraction} ({distraction_counts[top_distraction]} times)")

    print("\nMinutes by Time of Day:")
    for p, mins in sorted(period_totals.items(), key=lambda x: x[1], reverse=True):
        print(f"  - {p}: {mins} mins")

    print("\nDistraction Breakdown:")
    for d, count in sorted(distraction_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  - {d}: {count}")


def main():
    sessions = load_sessions()
    while True:
        print("\n=== FocusDrift CLI ===")
        print("1. Log Focus Session")
        print("2. View All Sessions")
        print("3. View Focus & Distraction Insights")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            log_session(sessions)
        elif choice == "2":
            view_sessions(sessions)
        elif choice == "3":
            view_insights(sessions)
        elif choice == "4":
            print("Stay focused and keep building!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()