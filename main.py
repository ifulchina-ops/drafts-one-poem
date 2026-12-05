#!/usr/bin/env python3
"""Writes one poem about the last message never sent to /output/entry.txt."""

import os

TITLE = "Drafts: 1"

# The poem is built stanza by stanza so its shape stays visible:
# the phone that still suggests her name, the eleven-word draft,
# two years of editing it, the backups that carry it, and the
# kitchen where it is finally read aloud but still not sent.
STANZAS = [
    [
        "My phone still finishes your name",
        "when I type the first two letters —",
        "Ma — and there you are,",
        "smiling in the little circle,",
        "as if autocomplete didn't get the news.",
    ],
    [
        "The message is eleven words long.",
        "I wrote it the night after the hospital",
        "rang the landline, not my phone:",
        "Sorry I wasn't there. What did",
        "the room look like, please?",
    ],
    [
        "I have edited it for two years.",
        'Removed "please." Put it back.',
        'Changed "wasn\'t there" to "was late,"',
        "as if late were a smaller sin,",
        "as if late could still be forgiven.",
    ],
    [
        "Every new phone carries it over.",
        "Backups are faithful that way.",
        "It sits above the grocery lists,",
        "under a name I can't unstar,",
        "patient as a held breath,",
        "the only letter I still write you.",
    ],
    [
        "Tonight I read it aloud to the kitchen",
        "and the kettle clicked off, listening.",
        "I did not send it. I did not delete it.",
        "Some doors you keep closed",
        "not because no one is behind them,",
        "but because the knocking",
        "is the last way left",
        "to touch the wood.",
    ],
]


def build_poem() -> str:
    body = "\n\n".join("\n".join(stanza) for stanza in STANZAS)
    return TITLE + "\n\n" + body + "\n"


def main() -> None:
    poem = build_poem()
    assert poem.strip(), "poem must not be empty"
    assert len(poem) <= 1000, f"poem is {len(poem)} chars, gate allows 1000"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(poem)
    print(f"wrote {out_path} ({len(poem)} chars)")


if __name__ == "__main__":
    main()
