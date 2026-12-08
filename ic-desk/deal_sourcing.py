"""Explainable deal sourcing demo. Run python deal_sourcing.py [leads.csv].
CSV fields: issuer_id, company, sector, purpose, ticket_crore, source.
All sample borrowers and ticket sizes are fictional. The screen uses an
illustrative 25–100 crore range, not the mandate of a specific investment fund.
"""
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
import sys

FIELDS = "issuer_id company sector purpose ticket_crore source".split()
SAMPLE = [
    ("EX01", "Example Logistics", "Logistics", "working capital", "40", "sample A"),
    ("EX01", "Example Logistics Ltd", "Logistics", "working capital", "40", "sample B"),
    ("EX02", "Example Clinics", "Healthcare", "equipment finance", "65", "sample C"),
    ("EX03", "Example Foods", "Consumer", "working capital", "", "sample D"),
    ("EX04", "Example Solar", "Energy", "project finance", "140", "sample E"),
]

def classify(rows):
    groups = {}
    for i, row in enumerate(rows):
        identifier = row["issuer_id"].strip()
        key = ("issuer", identifier) if identifier else ("missing", i)
        groups.setdefault(key, []).append(row)
    for (kind, _), items in groups.items():
        row = items[0]
        status = "Review"
        if kind == "missing" or any(not r["source"].strip() for r in items):
            reason = "Missing issuer ID or evidence source"
        else:
            try:
                tickets = {Decimal(r["ticket_crore"].strip()) for r in items}
                if len(tickets) != 1:
                    reason = "Conflicting ticket sizes across sources"
                else:
                    ticket = tickets.pop()
                    if not ticket.is_finite() or ticket <= 0:
                        reason = "Invalid ticket size"
                    elif 25 <= ticket <= 100:
                        status, reason = "Shortlist", "Within illustrative ticket range"
                    else:
                        status, reason = "Outside range", "Outside illustrative ticket range"
            except InvalidOperation:
                reason = "Missing or invalid ticket size"
        sources = " | ".join(dict.fromkeys(i["source"] for i in items))
        yield [row["company"], row["sector"], status, reason, sources]

if __name__ == "__main__":
    rows = [dict(zip(FIELDS, values)) for values in SAMPLE]
    if len(sys.argv) > 1:
        with Path(sys.argv[1]).open(newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if not set(FIELDS).issubset(reader.fieldnames or []):
                sys.exit("Required columns: " + ", ".join(FIELDS))
            rows = list(reader)
    out = csv.writer(sys.stdout)
    out.writerow(["borrower", "sector", "status", "reason", "sources"])
    out.writerows(classify(rows))
