#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue (u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea).

One three-step rescue, 280 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    '1. Do not stir: spoon the clean top layer straight into a bowl, leaving the scorched base untouched. 2. Lay one slice of bread on the burnt floor, lid on, pot off the heat 10 min so it drinks the char smell. 3. Serve the bowl rice as it is - fluffy, no water added.'
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
