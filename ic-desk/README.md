# Credit Research Desk

An AI-assisted application portfolio for private credit research. Start with the two generated borrower memos and the [analyst review queue](examples/review_queue.csv).

| FY2025 consolidated screen | Net debt / EBITDA | With 20% less EBITDA |
|---|---:|---:|
| [Tata Steel](examples/memo-1.md) | 3.20× | 4.00× |
| [JSW Steel](examples/memo-2.md) | 3.34× | 4.18× |

Debt stays fixed in the stress case. JSW uses operating EBITDA and Tata reports EBITDA. Check the definitions before comparing borrowers. The queue sorts by leverage to prioritize *review*. It does not identify companies actively seeking financing.

## Run locally

From this directory, run:

```sh
python3 desk.py
python3 -m unittest -v
```

The standard-library demo processes six manually normalized facts from two FY2025 results releases. Fixture pages are short paraphrases mapped to original PDF pages. They are not raw PDF extractions. Each run writes Markdown memos, the evidence used and a CSV queue in output/.

## Deal sourcing

[deal_sourcing.py](deal_sourcing.py) groups incoming leads by issuer ID, keeps a list of sources and classifies each financing request against an illustrative INR 25–100 crore ticket range. The built-in example contains five simulated leads across logistics, healthcare, consumer and energy.

```sh
python3 deal_sourcing.py
python3 deal_sourcing.py leads.csv > shortlist.csv
```

Input columns: `issuer_id,company,sector,purpose,ticket_crore,source`. The output includes the decision and the reason a borrower was shortlisted, flagged for review or found outside the example range.

## Optional PDF extraction

With Poppler installed and an Ollama model already running locally, pass a text PDF, issuer, period, source URL and installed model name:

```sh
python3 desk.py --pdf report.pdf --company 'Example Steel' --period FY2025 --source https://example.org/report.pdf --model YOUR_LOCAL_MODEL --out draft
```

The model proposes numbers and verbatim evidence one page at a time. Python checks the stated page, metric label, unit, amount and conflicting candidates before calculating ratios. Multi-number passages are routed for review. Scope and period still require human verification; matching a number to a sentence cannot establish either on its own. The automated tests cover the offline pathway. Extraction accuracy on unseen filings has not been measured.

## Research references

[FinQA](https://github.com/czyssrs/FinQA) informed the separation of financial evidence and arithmetic. [FinanceBench](https://github.com/patronus-ai/financebench) informed the use of evidence-grounded test cases. This implementation uses company disclosures and its own fixtures. The seven local tests do not represent benchmark scores.

The earlier [credit research notebook](../credit-research/credit_research.ipynb) contains the FY2026 cash-flow sensitivity and AWS ingestion design.
