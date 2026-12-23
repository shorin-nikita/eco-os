#!/usr/bin/env python3
"""Read one saved HTML document. No network, script execution or dependencies."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_head = False
        self.skip = 0
        self.fields = {"title": [], "h1": [], "ld": []}
        self.active = None
        self.meta = {}
        self.canonicals = []

    def handle_starttag(self, tag, attrs):
        a = {name: value or "" for name, value in attrs}
        if tag in ("template", "noscript"):
            self.skip += 1
        if self.skip:
            return
        if tag in ("head", "body"):
            self.in_head = tag == "head"
        if self.in_head and tag == "meta":
            key = (a.get("name") or a.get("property", "")).lower()
            self.meta.setdefault(key, []).append(a.get("content", "").strip())
        if self.in_head and tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonicals.append(a.get("href", "").strip())
        if tag == "h1" or (tag == "title" and self.in_head):
            self.active = tag
            self.fields[tag].append("")
        if tag == "script" and a.get("type", "").lower().split(";")[0].strip() == "application/ld+json":
            self.active = "ld"
            self.fields["ld"].append("")

    def handle_data(self, data):
        if self.active and not self.skip:
            self.fields[self.active][-1] += data

    def handle_endtag(self, tag):
        if tag in ("template", "noscript"):
            self.skip = max(0, self.skip - 1)
        if self.skip:
            return
        if tag == "head":
            self.in_head = False
        if tag == self.active or (tag == "script" and self.active == "ld"):
            self.active = None


def types_of(value):
    """Top-level schema types and @graph entries only. Never fetch contexts."""
    if isinstance(value, list):
        return [t for v in value for t in types_of(v)]
    if not isinstance(value, dict):
        return []
    types = value.get("@type", [])
    if isinstance(types, str):
        types = [types]
    result = [t.strip() for t in types if isinstance(t, str) and t.strip()] if isinstance(types, list) else []
    return result + types_of(value.get("@graph"))


def invalid_constant(text):
    raise ValueError(text)


def inspect(raw, expected):
    p = Page()
    p.feed(raw.decode("utf-8-sig"))
    p.close()
    fields = {k: [" ".join(s.split()) for s in p.fields[k]] for k in ("title", "h1")}
    fields["description"] = p.meta.get("description", [])
    checks = {k: len(v) == 1 and bool(v[0]) for k, v in fields.items()}
    checks["canonical"] = p.canonicals == [expected]
    rules = [v for k in ("robots", "googlebot", "yandex") for v in p.meta.get(k, [])]
    checks["no_meta_block"] = not any(re.search(r"\b(noindex|none)\b", v, re.I) for v in rules)
    types, invalid = [], []
    for i, block in enumerate(p.fields["ld"], 1):
        try:
            found = types_of(json.loads(block, parse_constant=invalid_constant))
            types.extend(found)
            if not found:
                invalid.append(i)
        except (ValueError, RecursionError):
            invalid.append(i)
    checks["typed_jsonld"] = bool(types) and not invalid
    return {
        "expected": expected, "sha256": hashlib.sha256(raw).hexdigest(),
        "checks": checks, "fields": fields, "canonical": p.canonicals,
        "robots_meta": rules, "types": types, "invalid_or_untyped_blocks": invalid,
        "og_image_declared": any(p.meta.get("og:image", [])),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("canonical", help="Expected primary HTTPS URL, without fragment")
    args = parser.parse_args()
    try:
        parts = urlsplit(args.canonical)
        if (parts.scheme != "https" or not parts.hostname or parts.username is not None
                or "#" in args.canonical or any(c.isspace() for c in args.canonical)):
            parser.error("Supply the primary HTTPS URL without credentials or fragment")
        result = inspect(args.file.read_bytes(), args.canonical)
    except (OSError, ValueError, RecursionError, AssertionError) as exc:
        parser.exit(2, f"Could not inspect input: {exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if all(result["checks"].values()) else 1


if __name__ == "__main__":
    sys.exit(main())
