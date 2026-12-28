"""Audit evaluator disagreements. Usage: python3 votes.py DIRECTORY"""
from __future__ import annotations

import json
import sys
from pathlib import Path


def iter_reports(root: Path):
    for p in sorted(root.rglob("verifier-report.json")):
        yield p, "report"
    for p in sorted(root.rglob("*.json")):
        if p.name == "verifier-report.json":
            continue
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        if isinstance(d, dict) and "rows" in d and "splits" in d:
            yield p, "summary"


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    found = 0
    splits = 0
    for arg in sys.argv[1:]:
        for p, kind in iter_reports(Path(arg)):
            found += 1
            d = json.loads(p.read_text(encoding="utf-8"))
            if kind == "report":
                items = []
                for a in d.get("assertion_results", []):
                    ev = (a.get("result") or {}).get("evaluation") or {}
                    items.append((a.get("name"), ev.get("true_count"), ev.get("false_count"),
                                  [(x.get("verdict"), x.get("justification")) for x in ev.get("attempts", [])]))
            else:
                items = [(r["name"], r["true"], r["false"], [(None, j) for j in r["justifications"]])
                         for r in d["rows"]]
            for name, tc, fc, att in items:
                if tc and fc:
                    splits += 1
                    print(f"SPLIT {p.parent.parent.name if kind == 'report' else p.name} :: {name} votes {tc}/{fc}")
                    for v, j in att:
                        print("    " + (f"[{v}] " if v is not None else "") + (j or "")[:400])
    if not found:
        print("no verifier-report.json or summary report found")
        return 2
    print(f"read {found} report(s); {splits} split verdict(s)")
    return 1 if splits else 0


if __name__ == "__main__":
    sys.exit(main())
