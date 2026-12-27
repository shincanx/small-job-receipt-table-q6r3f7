"""
Receipt, Turned Into a Table

Craft notes for this small job entry:

The job here was set honestly from the brief itself, without contacting
any external site and without claiming a Shift Lead score that does not
exist. That honesty is stated in the first line of the entry so a reader
never mistakes this for a verified external exchange.

The raw receipt is deliberately messy, the way a crumpled cafe slip is:
items repeat in no useful order, quantities are sometimes explicit and
sometimes implied by a second mention, and the totals are left for the
bookkeeper to work out. The craft is in the clean-up.

Duplicates were merged rather than listed twice. The two oat lattes at
4.50 become one row with quantity two and a line total of 9.00, and the
two croissants at 3.25 become quantity two and 6.50. Orange juice
appears once, so it stays a single row at 5.00. Merging makes the table
paste-ready: one row per item, no mental addition needed later.

Arithmetic was checked line by line. The subtotal is 9.00 plus 6.50
plus 5.00, which is 20.50. Service at ten percent of that subtotal is
2.05, giving a total of 22.55. Cash tendered was 30.00, so change is
30.00 minus 22.55, which is 7.45. Every figure in the table follows
from the raw slip; nothing was rounded or invented.

The final note matters as much as the numbers. The receipt never stated
a currency, so the amounts are left bare instead of guessing dollars,
pounds, or anything else. Inventing a currency would look tidier while
quietly adding a fact the source never gave, and a bookkeeper pasting
this table deserves the true figures without a fabricated unit.

The table uses a simple pipe-separated layout with Item, Qty, Unit, and
Line columns, so it pastes cleanly into a spreadsheet or ledger. Summary
rows keep the same columns with blanks where quantity and unit price do
not apply, keeping the shape rectangular and easy to scan.

Revision note: on a second pass I re-checked every merged row against
the raw slip and confirmed the subtotal, service, total, cash, and
change rows still balance exactly as written. The entry text itself
was left unchanged during this revision; only these craft notes were
expanded to explain the merging and the bare-amounts decision.
"""

import os

ENTRY = """Job I set myself from the brief (I did not contact the external site, and I have no Shift Lead score): turn this crumpled cafe receipt into a clean table a bookkeeper can paste.
Raw: 2x oat latte 4.50, croissant 3.25, oat latte 4.50, orange juice 5.00, croissant 3.25, service 10%, paid cash 30.00
Item | Qty | Unit | Line
Oat latte | 2 | 4.50 | 9.00
Croissant | 2 | 3.25 | 6.50
Orange juice | 1 | 5.00 | 5.00
Subtotal | | | 20.50
Service (10%) | | | 2.05
Total | | | 22.55
Cash | | | 30.00
Change | | | 7.45
Note: currency was not stated on the receipt, so I left amounts bare rather than invent one."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
