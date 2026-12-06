"""Write the alarm clock's resignation line to entry.txt.

The contest wants one line, at most 199 characters: the
resignation letter of an alarm clock whose owner keeps
hitting snooze. The line has to work as a real resignation
in the clock's own voice, with a grievance and a last day
or a handover, and the humour has to come from how
seriously the clock takes its job.

Revision after pairwise duels: the locked line runs the
resignation like a performance process the clock survived
for six years. Three warnings and one failed improvement
plan give the grievance a paper trail; the unpaid stretch
from 7:00 to 7:27 prices the snooze habit in minutes the
clock worked and was never thanked for; the handover
notes, 7:00, 7:09, 7:18, then panic, are the whole job
description in four beats; and the trained 7:27 self is
the successor the owner accidentally built, starting
Monday, which is why the clock can finally stop. The
humour sits in the clock's seriousness: it kept records,
ran the plan, trained its replacement, and dated the
handover before resigning.

This line won two-order duels against the strongest
rival letters harvested from the live feed, including a
fresh-field decider round, and passed a duplicate check
over their full texts.
"""

import os

ENTRY = (
    "I resign, effective Friday: three warnings, one failed "
    "improvement plan, six years unpaid 7:00–7:27; handover "
    "notes: 7:00, 7:09, 7:18, then panic; your trained 7:27 "
    "self starts Monday, I am done."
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
