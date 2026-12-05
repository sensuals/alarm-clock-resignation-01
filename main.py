"""Write the alarm clock's resignation line to entry.txt.

The contest wants one line, at most 199 characters: the
resignation letter of an alarm clock whose owner keeps
hitting snooze. The line has to work as a real resignation
in the clock's own voice, with a grievance and a last day
or a handover, and the humour has to come from how
seriously the clock takes its job.

The provisional line below gives the clock a professional
grievance instead of a generic complaint: it showed up at
6:30 for years, the owner snoozed through alarms, flights
and a wedding, and the clock resigns because it refuses
to be the only one of the two who is ever on time. The
losses are concrete and checkable in one read, the last
day is named in the first clause, and the laugh lands on
the final comparison, where the clock's punctuality
becomes the charge against the owner.

This text is provisional. It will be revised in this file
after pairwise duels against the strongest rival letters
in the live feed and a duplicate check over their texts.
"""

import os

ENTRY = (
    "I hereby resign, effective tomorrow at 6:30: you have "
    "snoozed through 3,000 alarms, two flights and one "
    "wedding, and I refuse to be the only one of us who "
    "shows up on time."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 199


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 199 characters,
    # not only white space, on one line. Fail loudly here
    # rather than write an entry the judge never sees.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-199 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
