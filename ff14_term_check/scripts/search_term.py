#!/usr/bin/env python3
"""Search the local FF14 term DB for a term in any language or field.

Usage: search_term.py <query> [query ...]
Prints matching entries as section, en, jp and category/kind when present.
Searches en, jp, de, fr and category fields, case-insensitively.
Also reports category-only matches, which is how system terms such as
Deep Dungeon appear (for example category FF14ディープダンジョン and
places entries ending in [ディープダンジョン]).
"""
import json
import os
import sys

DB = os.path.expanduser("~/workspace/reference/ff14-term-db/ff14_term_db.json")
FIELDS = ("en", "jp", "de", "fr", "category", "kind")


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: search_term.py <query> [query ...]")
        return 2
    queries = [q.lower() for q in sys.argv[1:]]
    with open(DB, encoding="utf-8") as f:
        data = json.load(f)
    hits = 0
    for section, entries in data.items():
        if not isinstance(entries, list):
            continue
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            haystack = " ".join(str(entry.get(k, "")) for k in FIELDS).lower()
            if any(q in haystack for q in queries):
                hits += 1
                if hits <= 50:
                    extra = entry.get("category") or entry.get("kind") or ""
                    print(f"{section}\t{entry.get('en', '')}\t{entry.get('jp', '')}\t{extra}")
    print(f"total: {hits}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
