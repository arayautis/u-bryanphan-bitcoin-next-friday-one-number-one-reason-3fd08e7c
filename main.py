"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt: a single exact Bitcoin USD price
for Friday Dec 18, 2026, with the one reason behind it.

The call, made Tue Dec 15 with BTC near $45,300 after Monday's long
flush: spot ETFs flipped back to outflows after one green week and the
Coinbase premium stayed negative, so the US spot bid that would catch
the flush is absent and rallies get sold. That points a little lower
into Friday rather than a V-shaped bounce.
"""

import os

ENTRY = (
    "BTC $44,735 Friday Dec 18: spot ETFs flipped back to outflows with "
    "a negative Coinbase premium, so no US bid is catching Monday's long flush."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, one line, not only space.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
