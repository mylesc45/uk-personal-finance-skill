#!/usr/bin/env python3
"""Redact personal identifiers from bank statement exports before sharing them.

Runs entirely on your own computer. Uses only the Python standard library.
Sends nothing anywhere.

Usage:
    python3 scripts/redact.py statement.csv
    python3 scripts/redact.py statement.csv --names "Alex,Sam Smith" --out clean.csv
    python3 scripts/redact.py notes.txt

Masks:  card numbers (Luhn-checked), IBANs, sort codes, 8-digit account numbers,
        National Insurance numbers, email addresses, UK phone numbers, UK postcodes,
        and any names you list with --names.
Keeps:  dates, amounts and the rest of each description, so analysis still works.

No tool catches everything. Always look over the result before sharing it.
"""
import argparse
import csv
import io
import re
import sys
from pathlib import Path

CARD = re.compile(r"(?<![\d£.])(?:\d[ -]?){12,18}\d(?![\d.])")
IBAN = re.compile(r"\bGB\d{2}\s?[A-Z]{4}(?:\s?\d){14}\b", re.I)
SORT_CODE = re.compile(r"(?<![\d/.£-])(\d{2})-(\d{2})-(\d{2})(?![\d/.-])")
SORT_CODE_LABELLED = re.compile(r"\b(sort\s*code|s/c)\s*:?\s*\d{2}\s?[- ]?\s?\d{2}\s?[- ]?\s?\d{2}\b", re.I)
ACCOUNT = re.compile(r"(?<![\d£.,])\d{8}(?![\d.,])")
NINO = re.compile(r"\b(?!BG|GB|NK|KN|TN|NT|ZZ)[A-CEGHJ-PR-TW-Z][A-CEGHJ-NPR-TW-Z]\s?\d{2}\s?\d{2}\s?\d{2}\s?[A-D]\b", re.I)
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
PHONE = re.compile(r"(?<!\d)(?:\+44\s?\(?0?\)?|0)(?:\d[\s-]?){9,10}(?!\d)")
POSTCODE = re.compile(r"\b(?:[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2})\b")


def luhn_ok(digits: str) -> bool:
    total, alt = 0, False
    for ch in reversed(digits):
        n = int(ch)
        if alt:
            n *= 2
            if n > 9:
                n -= 9
        total += n
        alt = not alt
    return total % 10 == 0


def plausible_date(a: str, b: str) -> bool:
    return 1 <= int(a) <= 31 and 1 <= int(b) <= 12


class Redactor:
    def __init__(self, names):
        self.counts = {}
        self.name_patterns = [re.compile(r"\b" + re.escape(n.strip()) + r"\b", re.I) for n in names if n.strip()]

    def _bump(self, key, n=1):
        if n:
            self.counts[key] = self.counts.get(key, 0) + n

    def text(self, s: str, is_date_column: bool = False) -> str:
        if not s or is_date_column:
            return s

        s, n = IBAN.subn("[IBAN]", s); self._bump("IBANs", n)

        def card(m):
            digits = re.sub(r"\D", "", m.group(0))
            if 13 <= len(digits) <= 19 and luhn_ok(digits):
                self._bump("card numbers")
                return "[CARD]"
            return m.group(0)
        s = CARD.sub(card, s)

        s, n = SORT_CODE_LABELLED.subn(lambda m: m.group(1) + " [SORT CODE]", s); self._bump("sort codes", n)

        def sort(m):
            # A dd-mm-yy date can look like a sort code; leave those alone unless clearly not a date.
            if plausible_date(m.group(1), m.group(2)):
                return m.group(0)
            self._bump("sort codes")
            return "[SORT CODE]"
        s = SORT_CODE.sub(sort, s)

        s, n = NINO.subn("[NI NUMBER]", s); self._bump("National Insurance numbers", n)
        s, n = EMAIL.subn("[EMAIL]", s); self._bump("emails", n)
        s, n = PHONE.subn("[PHONE]", s); self._bump("phone numbers", n)
        s, n = ACCOUNT.subn("[ACCOUNT]", s); self._bump("account numbers", n)
        s, n = POSTCODE.subn("[POSTCODE]", s); self._bump("postcodes", n)
        for p in self.name_patterns:
            s, n = p.subn("[NAME]", s); self._bump("names", n)
        return s


def redact_csv(raw: str, r: Redactor, crlf: bool = False) -> str:
    try:
        dialect = csv.Sniffer().sniff(raw[:4096], delimiters=",;\t|")
    except csv.Error:
        dialect = csv.excel
    rows = list(csv.reader(io.StringIO(raw), dialect))
    if not rows:
        return raw
    header = rows[0]
    date_cols = {i for i, h in enumerate(header) if "date" in h.lower()}
    out = io.StringIO()
    w = csv.writer(out, dialect, lineterminator="\r\n" if crlf else "\n")
    w.writerow([r.text(h) for h in header])
    for row in rows[1:]:
        w.writerow([r.text(c, i in date_cols) for i, c in enumerate(row)])
    return out.getvalue()


def main():
    ap = argparse.ArgumentParser(description="Redact personal identifiers from statement exports (CSV or text).")
    ap.add_argument("file", help="CSV or text file to redact")
    ap.add_argument("--names", default="", help='Comma-separated names to replace, e.g. "Alex,Sam Smith"')
    ap.add_argument("--out", help="Output file (default: <file>.redacted.<ext>)")
    a = ap.parse_args()

    src = Path(a.file)
    if not src.is_file():
        sys.exit(f"Can't find {src}")
    raw = src.read_text(encoding="utf-8-sig", errors="replace")
    r = Redactor(a.names.split(","))
    crlf = b"\r\n" in src.read_bytes()[:4096]
    result = redact_csv(raw, r, crlf) if src.suffix.lower() in {".csv", ".tsv"} else "\n".join(r.text(line) for line in raw.split("\n"))

    dst = Path(a.out) if a.out else src.with_name(f"{src.stem}.redacted{src.suffix}")
    if dst.resolve() == src.resolve():
        sys.exit("Output would overwrite the original. Choose a different --out.")
    dst.write_text(result, encoding="utf-8")

    print(f"Saved: {dst}")
    if r.counts:
        print("Masked: " + ", ".join(f"{v} {k}" for k, v in r.counts.items()))
    else:
        print("Nothing found to mask.")
    print("Please look over the file before sharing it. No tool catches everything.")


if __name__ == "__main__":
    main()
