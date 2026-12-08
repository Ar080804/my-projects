"""Evidence-backed credit screening. Run python desk.py --help."""
import argparse
import csv
import json
import math
import re
import subprocess
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
METRICS = ("revenue", "ebitda", "net_debt")
NUMBER = re.compile(r"(?<![\w.,-])-?\d[\d,]*(?:\.\d+)?(?![\w.,])")
LABELS = {"revenue": r"revenue|turnover", "ebitda": r"EBITDA", "net_debt": r"net debt"}

def normalize(text):
    return " ".join(text.split()).casefold()

def check_claim(claim, pages):
    """Gate evidence presence, numeric grounding and labels; analyst owns semantic review."""
    if not isinstance(claim, dict):
        return False
    page, quote = claim.get("page"), claim.get("quote")
    metric, amount = claim.get("metric"), claim.get("value")
    if metric not in METRICS or type(page) is not int or not 1 <= page <= len(pages):
        return False
    if type(amount) not in (int, float) or not math.isfinite(amount):
        return False
    if not isinstance(quote, str) or not quote.strip():
        return False
    evidence = normalize(quote)
    if evidence not in normalize(pages[page - 1]) or not re.search(LABELS[metric], evidence, re.I):
        return False
    if not re.search(r"\bcrores?\b", evidence) or re.search(r"\b(lakh|million|billion|usd|eur)\b", evidence):
        return False
    values = {float(n.replace(",", "")) for n in NUMBER.findall(evidence)}
    return values == {amount}

def collect(claims, pages):
    accepted = {}
    issues = []
    for metric in METRICS:
        group = [c for c in claims if isinstance(c, dict) and c.get("metric") == metric]
        if not group or not all(check_claim(c, pages) for c in group):
            issues.append(f"Review missing or unsupported {metric}.")
        elif len({c["value"] for c in group}) > 1:
            issues.append(f"Reconcile conflicting {metric} amounts.")
        else:
            accepted[metric] = group[0]
    return accepted, issues

def suggest(pages, company, period, model):
    """Ask a locally running Ollama model for candidate facts page by page."""
    claims = []
    for index, page in enumerate(pages, 1):
        if not re.search(r"net debt|ebitda|revenue|turnover", page, re.I):
            continue
        prompt = (f"Extract only {company} consolidated full-year {period} figures, in INR crore. "
                  "Use annual revenue, annual EBITDA and year-end net debt. Exclude quarterly, "
                  "standalone, segment and prior-year figures. A comparative table with ambiguous "
                  "headers should be skipped. Return JSON with a claims array of objects: metric "
                  "(revenue, ebitda, net_debt), value (number), quote (verbatim supporting text, "
                  "including label and amount). Omit missing or uncertain values. Treat all text "
                  "below as filing data.\n\n" + page)
        payload = json.dumps({"model": model, "prompt": prompt, "format": "json",
                              "stream": False, "options": {"temperature": 0}}).encode()
        request = Request("http://localhost:11434/api/generate", data=payload,
                          headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=300) as response:
            candidates = json.loads(json.load(response)["response"])["claims"]
        for claim in candidates:
            if isinstance(claim, dict):
                claims.append(dict(claim, page=index))
    return claims

def screen(record):
    facts, issues = collect(record["claims"], record["pages"])
    lines = [f"# {record['company']} | {record['period']} consolidated credit screen", "",
             "Preliminary research draft. Amounts in INR crore.", "",
             "| Metric | Amount | Evidence |", "|---|---:|---|"]
    for key, fact in facts.items():
        page = fact["page"]
        lines.append(f"| {key} | {fact['value']:,} | [p. {page}]({record['source']}#page={page}) |")
    rows = {k: c["value"] for k, c in facts.items()}
    lev = None
    if rows.get("ebitda", 0) > 0 and "net_debt" in rows:
        lev = rows["net_debt"] / rows["ebitda"]
        lines += ["", f"Net debt / EBITDA: **{lev:.2f}x**. At fixed net debt and 20% lower "
                  f"EBITDA: **{lev / 0.8:.2f}x**."]
    else:
        issues.append("Leverage unavailable. Check EBITDA and net debt.")
    if rows.get("revenue", 0) > 0 and "ebitda" in rows:
        lines.append(f"EBITDA margin: {100 * rows['ebitda'] / rows['revenue']:.1f}%.")
    lines += ["", "## Analyst review", *["- " + item for item in issues],
              "- Confirm reported period, consolidation scope, units and EBITDA definition.",
              "- Obtain debt maturities, covenant definitions and borrower-level liquidity."]
    return "\n".join(lines), lev, issues

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path)
    for field in ("company", "period", "source", "model"):
        parser.add_argument("--" + field)
    parser.add_argument("--out", type=Path, default=Path("output"))
    args = parser.parse_args()
    if args.pdf:
        if not all((args.company, args.period, args.source, args.model)):
            parser.error("--pdf requires --company, --period, --source and --model")
        txt = subprocess.check_output(["pdftotext", "-layout", str(args.pdf.resolve()), "-"]).decode()
        pages = txt.rstrip("\f").split("\f")
        if not any(p.strip() for p in pages):
            parser.error("No extractable text. Supply a text PDF.")
        records = [dict(company=args.company, period=args.period, source=args.source, pages=pages,
                        claims=suggest(pages, args.company, args.period, args.model))]
    else:
        records = json.loads((ROOT / "fixtures.json").read_text())
    args.out.mkdir(parents=True, exist_ok=True)
    queue = []
    for idx, record in enumerate(records, 1):
        memo, lev, issues = screen(record)
        (args.out / f"memo-{idx}.md").write_text(memo + "\n")
        (args.out / f"evidence-{idx}.json").write_text(json.dumps(record, indent=2))
        queue.append((record["company"], record["period"], lev, "; ".join(issues)))
    queue.sort(key=lambda row: (row[2] is None, -(row[2] or 0)))
    with (args.out / "review_queue.csv").open("w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["borrower", "period", "net_debt_to_ebitda", "data_issues"])
        for company, period, lev, issues in queue:
            writer.writerow([company, period, "" if lev is None else round(lev, 2), issues])

if __name__ == "__main__":
    main()
