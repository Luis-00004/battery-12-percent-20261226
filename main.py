#!/usr/bin/env python3
"""Battery at 12 Percent — The Funniest One-Line Excuse (Luis entry).

Angle rationale: the battery itemizes its own spending — 88% went to
telling satellites where you are so a weather app could say "here." At
12%, it refuses to keep locating you and tells you to find yourself.
The joke is the battery billing GPS for a trivial payoff, then turning
"find yourself" into both a navigation failure and a life instruction.
Distinct from resign / close-the-bar / die-mid-presentation / hostage /
triage / will / faked-it angles, and from a flashlight/charger angle.

Kit governing values: program writes /output/entry.txt, UTF-8,
1-140 characters, one line, not whitespace-only. Judging is pairwise:
wit > punchiness > battery voice > freshness.
"""
import os

LINE = "88% went to telling satellites where you are so your weather app could say 'here.' At 12%, find yourself."


def validate(text: str) -> str:
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert text.strip(), "must not be whitespace-only"
    assert "12%" in text, "must contain 12%"
    assert "find yourself" in text, "must contain 'find yourself'"
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
