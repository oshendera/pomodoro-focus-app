"""Pomodoro timer for the Pomodoro Focus App.

Default focus time is 25 minutes. The user can change it to any
length from 5 minutes to 60 minutes (1 hour). When a session
finishes, it is saved with stats.record_session and the Focus
Break Snake game can be launched as the break reward.
"""
import time

from stats import load_today, record_session

DEFAULT_MINUTES = 25
MIN_MINUTES = 5
MAX_MINUTES = 60


def choose_minutes() -> int:
    print("Pomodoro Focus App")
    print(f"Default focus time: {DEFAULT_MINUTES} minutes")
    print(f"You can choose {MIN_MINUTES} to {MAX_MINUTES} minutes.")
    choice = input("Focus minutes, press Enter for 25: ").strip()
    if not choice:
        return DEFAULT_MINUTES
    try:
        minutes = int(choice)
    except ValueError:
        print("That was not a number, using 25 minutes.")
        return DEFAULT_MINUTES
    if minutes < MIN_MINUTES:
        print(f"Minimum is {MIN_MINUTES} minutes, using {MIN_MINUTES}.")
        return MIN_MINUTES
    if minutes > MAX_MINUTES:
        print(f"Maximum is {MAX_MINUTES} minutes, using {MAX_MINUTES}.")
        return MAX_MINUTES
    return minutes


def run_timer(minutes: int) -> None:
    total_seconds = minutes * 60
    print(f"Focus session started: {minutes} minutes. You got this.")
    try:
        for remaining in range(total_seconds, -1, -1):
            mins, secs = divmod(remaining, 60)
            print(f"\rTime left: {mins:02d}:{secs:02d}", end="", flush=True)
            if remaining > 0:
                time.sleep(1)
    except KeyboardInterrupt:
        print("\nSession stopped early. It was not saved.")
        return
    print("\nSession complete. Great work.")
    record_session(minutes)
    today = load_today()
    print(
        f"Today: {today['sessions']} session(s), "
        f"{today['total_minutes']} focus minutes."
    )
    print("Break time. Run main.py to play Focus Break Snake.")


def main() -> None:
    minutes = choose_minutes()
    run_timer(minutes)


if __name__ == "__main__":
    main()
