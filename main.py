#!/usr/bin/env python3
"""The Houseplant's Long Memory — one line, the note a neglected
houseplant leaves for the person who forgot to water it."""

import os

LINE = (
    "Please, don't hurry on my account — my leaves have only been "
    "drooping for a week, and I do love watching you water "
    "everything but me."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
