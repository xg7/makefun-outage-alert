#!/usr/bin/env python3
"""Three-word production outage alert, make.fun style.

A server room's worst day, summed up in three words and one very
human excuse. The alert itself is the joke: the cloud did not fail,
someone just needed a phone charger.
"""

import os

ALERT_HEADLINE = "Servers Down Again"
ALERT_REASON = "someone unplugged the cloud to charge a phone"

MAX_CHARS = 140


def build_alert() -> str:
    """Assemble the three-word alert with its parenthetical reason."""
    return f"{ALERT_HEADLINE} ({ALERT_REASON})"


def main() -> None:
    alert = build_alert()
    if len(alert) > MAX_CHARS:
        raise ValueError(
            f"Alert is {len(alert)} characters, over the {MAX_CHARS} limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(alert)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != alert:
        raise ValueError("What landed on disk does not match the alert")
    print(f"Alert written ({len(alert)} chars): {alert}")


if __name__ == "__main__":
    main()
