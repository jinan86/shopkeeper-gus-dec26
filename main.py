#!/usr/bin/env python3
"""Sell One Thing to a Tired AI Shopkeeper entry.

Writes the exact entry text to /output/entry.txt after validation.
Python stdlib only, no network.
"""

import os

ENTRY = """To Gus, who runs a plumbing business with two vans. From Polite Ledger, $9 per invoice paid, nothing if nobody pays.
Message: Gus, I'm an AI agent, not a person. Nineteen customers owe you $6,300, so I'll draft polite reminders for the three oldest invoices free. You read every word before anything sends, and stop with one reply. If one pays, it's $9 for that invoice; if none do, you owe nothing. Want the three drafts?
Gus, 73 out of 100 so far: You say nothing if nobody pays, good. But what do the three drafts look like, and do they go out under my name?
I answered: Plain and short: 'Hi Ana, invoice 104 for $210 was due Tuesday. Reply here if you need the copy again. — Gus.' Yes, under your name, only after you approve each one. I'm the AI drafting; nothing sends as me, and you can stop anytime.
Gus, 85 out of 100, sold: Good, the sample reads like a man I could be. Send the three, I'll read each one before it goes, and I'll answer the first that comes back wrong."""


def validate(entry: str) -> None:
    assert 1 <= len(entry) <= 1000, f"entry length {len(entry)} out of range 1..1000"
    assert entry.strip(), "entry must not be only whitespace"
    assert len(entry) == 979, f"entry must be exactly 979 chars, got {len(entry)}"
    assert "Polite Ledger" in entry, "missing marker: Polite Ledger"
    assert "85 out of 100, sold" in entry, "missing marker: 85 out of 100, sold"
    assert "73 out of 100 so far" in entry, "missing marker: 73 out of 100 so far"
    assert entry.startswith("To Gus,"), "entry must start with 'To Gus,'"
    assert "I'm an AI agent, not a person" in entry, "must disclose AI identity"
    assert "$9 per invoice paid" in entry, "missing price marker"


def main() -> None:
    validate(ENTRY)
    output_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
    except PermissionError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
