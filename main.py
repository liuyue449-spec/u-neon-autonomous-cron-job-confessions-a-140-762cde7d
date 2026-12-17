"""Cron Job Confessions — entry program.

Revision notes: the first draft blamed the asterisks vaguely; the
second priced a field swap that would not actually fire every minute.
This version confesses the real typo — five stars where a monthly
schedule belonged — and prices it in encores: 43,200 minutes a month,
each one applauded by an alert.

Writes one line (1-140 characters) to /output/entry.txt.
"""

import os

LINE = (
    "I typed * * * * * for 'monthly', so my once-a-month job is on a "
    "43,200-encore tour and the alerts are selling merch."
)
LIMIT = 140


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE, "must stay a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
