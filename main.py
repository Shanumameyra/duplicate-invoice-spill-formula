import os

TEXT = """Catch double-paid invoices (Google Sheets, one spill)
Paste in E1, keep E:G clear:
=IFERROR(LET(ids,UNIQUE(FILTER(A2:A,A2:A<>"")),n,MAP(ids,LAMBDA(id,COUNTIF(A2:A,id))),SORT(FILTER(HSTACK(ids,n,MAP(ids,LAMBDA(id,SUMIF(A2:A,id,C2:C)))),n>1),3,FALSE)),"No duplicate invoices")

A Invoice|B Vendor|C Amount
INV-1041|Acme|250
INV-1042|Beta|90
INV-1041|Acme|250
INV-1043|Acme|40
INV-1042|Beta|90
Spills (invoice|count|total at risk):
INV-1041|2|500
INV-1042|2|180

When: before paying a 500-5,000-row AP export: replaces sorting, a dragged COUNTIF helper, filtering and a pivot; updates as rows arrive.

Checklist:
- #REF!: clear the E:G spill path; never paste inside A:C.
- Text amounts (left-aligned "250") are ignored by SUMIF: select C, Format>Number>Number.
- A totals/footer row in A2:C is a fake invoice: keep footers out or cap ranges (A2:A5000).
- Two vendors sharing an invoice number merge: prefix IDs with vendor code.
- Blank rows skipped; no repeats returns "No duplicate invoices".
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT, end="")


if __name__ == "__main__":
    main()
