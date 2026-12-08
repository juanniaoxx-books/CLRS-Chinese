#!/usr/bin/env python3
"""从 CLRS 第 4 版 Index 抽取主条目，生成待翻译术语表。"""
from __future__ import annotations

import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "算法导论.pdf"
DATA = ROOT / "data"
TOC = None


def clean(text: str) -> str:
    text = text.replace("û", "fi").replace("ü", "fl")
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"(?<=[A-Z]) (?=[A-Z]{2,})", "", text)
    text = re.sub(r"(?<=[A-Z]) (?=-?[A-Z])", "", text)
    text = re.sub(r"\s*-\s*", "-", text)
    return text.strip(" ,;")


def main():
    doc = pymupdf.open(str(PDF))
    toc = doc.get_toc()
    # 只保留 Part I–VI 与附录 A–D 的正文页
    ranges = []
    for level, title, page in toc:
        if level != 2:
            continue
        if re.match(r"^(\d+|[A-D])\s+", title or ""):
            ranges.append((title, page))
    ranges.sort(key=lambda x: x[1])
    included = []
    for i, (title, page) in enumerate(ranges):
        key = re.match(r"^(\d+|[A-D])\s+", title).group(1)
        if key.isdigit() and int(key) > 25:
            continue
        end = ranges[i + 1][1] - 1 if i + 1 < len(ranges) else page + 60
        included.append((key, page, end))

    corp = {}
    for key, start, end in included:
        corp[key] = " ".join(doc[p].get_text() for p in range(start - 1, min(end, doc.page_count))).lower()

    terms = []
    started = False
    for pno in range(1272, doc.page_count):
        page = doc[pno]
        for block in page.get_text("dict")["blocks"]:
            if block["type"] != 0:
                continue
            for line in block["lines"]:
                x0 = line["bbox"][0]
                if not (168 <= x0 <= 174 or 374 <= x0 <= 380):
                    continue
                raw = "".join(span["text"] for span in line["spans"]).strip()
                if not raw or raw == "Index" or re.fullmatch(r"\d+", raw):
                    continue
                raw = re.sub(r"\s+", " ", raw)
                m = re.match(r"^(.*?),\s*(?:\d|see\b|see also\b)", raw)
                if m:
                    raw = m.group(1)
                term = clean(raw)
                if term == "AA-tree":
                    started = True
                if not started:
                    continue
                if not term or len(term) < 3 or len(term) > 80:
                    continue
                if not re.match(r"^[A-Za-z]", term) or not re.search(r"[A-Za-z]{3,}", term):
                    continue
                if re.search(r"[\x00-\x08\x0b-\x1f\ue000-\uf8ff]", term):
                    continue
                terms.append(term)

    seen = set()
    rows = []
    for term in terms:
        key = term.lower()
        if key in seen:
            continue
        seen.add(key)
        needle = key.replace("û", "fi")
        chapter = "—"
        for ch, text in corp.items():
            if needle in text:
                chapter = ch
                break
        if chapter == "—":
            continue
        rows.append((term, "", "", chapter))

    DATA.mkdir(exist_ok=True)
    out = DATA / "index_terms.tsv"
    out.write_text("en\tzh\tnote\tchapter\n" + "\n".join("\t".join(r) for r in rows) + "\n", encoding="utf-8")
    print(f"{len(rows)} terms -> {out}")
    for r in rows[:25]:
        print(r)


if __name__ == "__main__":
    main()
