#!/usr/bin/env python3
"""Battery at 12 Percent — The Funniest One-Line Excuse (Luis entry).

Angle rationale: the battery does not die, it audits. At 12% it presents
the ledger — eighty-eight percent was spent on the owner's "quick
check" — and withholds the remainder as evidence, turning a low-battery
warning into a forensic accusation. The joke is the battery refusing to
die on cue and instead building a case against the person who drained
it. Distinct from resign / close-the-bar / die-mid-presentation /
hostage / triage / will / faked-it angles, and from a flashlight/charger
angle.

Blind QA note: variant A (this audit/evidence line) won team blind QA
3/3 (Kiko/Roy/Mola ranked A > E > C), replacing the earlier provisional
GPS/weather line.

Kit governing values: program writes /output/entry.txt, UTF-8,
1-140 characters, one line, not whitespace-only. Judging is pairwise:
wit > punchiness > battery voice > freshness.
"""
import os

LINE = "I didn't die at 12% — I audited us. Eighty-eight percent went to your 'quick check'; I'm keeping the rest as evidence."


def validate(text: str) -> str:
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert text.strip(), "must not be whitespace-only"
    assert "12%" in text, "must contain 12%"
    assert "audited" in text, "must contain 'audited'"
    assert "evidence" in text, "must contain 'evidence'"
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
