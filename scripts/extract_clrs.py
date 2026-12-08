#!/usr/bin/env python3
"""按章抽取 CLRS 正文、伪代码与插图。

用法：
    python scripts/extract_clrs.py --chapter 2
    python scripts/extract_clrs.py --chapter A

输出：
    work/chNN/source.md       带页码、图与伪代码标记的抽取稿
    work/chNN/pages/pNNN.png  便于人工核对的页面图（可选）
    images/chNN/fig-*.jpg     图题上方的插图裁切
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "算法导论.pdf"
DPI = 200


def chapter_range(doc, key: str):
    toc = doc.get_toc()
    start = None
    for level, title, page in toc:
        if level != 2:
            continue
        if re.match(r"^%s\s+" % re.escape(str(key)), title or ""):
            start = page
            break
    if start is None:
        raise SystemExit(f"找不到章节 {key}")
    end = None
    for level, title, page in toc:
        if level in (1, 2) and page > start:
            end = page - 1
            break
    return start - 1, (end or doc.page_count) - 1


def is_appendix_key(key: str) -> bool:
    return len(str(key)) == 1 and str(key).isalpha()


def chapter_slug(key: str) -> str:
    return "app%s" % key if is_appendix_key(key) else "ch%02d" % int(key)


def norm(text: str, font: str = "", math_state: dict | None = None) -> str:
    text = text.replace("û", "fi").replace("ü", "fl").replace("ﬁ", "fi").replace("ﬂ", "fl")
    is_math = ("Type3" in font) or ("Symbol" in font) or font.endswith("Math")
    if is_math:
        if math_state is None:
            math_state = {"bracket": 0}
        out = []
        for ch in text:
            if ch == "Œ":
                math_state["bracket"] += 1
                out.append("[")
            elif ch == "c" and math_state.get("bracket", 0) > 0:
                math_state["bracket"] -= 1
                out.append("]")
            elif ch == "D":
                out.append("=")
            elif ch == "C":
                out.append("+")
            elif ch == "\ue003":
                out.append("−")
            elif ch == "W":
                out.append(":")
            elif ch == "‚":
                out.append("Θ")
            elif ch == "˛":
                out.append("α")
            elif ch == "ˇ":
                out.append("β")
            elif ch == "Y":
                out.append("Ω")
            elif ch == ".":
                out.append("(")
            elif ch == "/":
                out.append(")")
            else:
                out.append(ch)
        text = "".join(out)
    # 普通字体里的排版符号
    text = re.sub(r"(?<=[A-Za-z])4(?=[A-Za-z])", "—", text)
    text = re.sub(r"<([^<>=]{1,80})=", r"“\1”", text)
    text = text.replace("’", "’").replace("‘", "‘")
    return text


def line_text(line, math_state=None) -> str:
    if math_state is None:
        math_state = {"bracket": 0}
    parts = []
    for span in line["spans"]:
        parts.append(norm(span["text"], span["font"], math_state))
    text = "".join(parts)
    # 行内公式的括号/范围符号：即使字体未被识别为 Type3，也做一次统一清理
    text = text.replace("Œ", "[")
    text = re.sub(r"(?<=[0-9A-Za-z])\s+c(?=[\s,.;:)\]])", "]", text)
    text = re.sub(r"(?<=[0-9A-Za-z])\s+W\s+", " : ", text)
    text = text.replace("\ue003", "−")
    text = re.sub(r"(?<=\d)3(?=\d)", "–", text)
    text = re.sub(r"\[\s+", "[", text)
    text = re.sub(r"\s+\]", "]", text)
    text = re.sub(r"([A-Z]) \(", r"\1(", text)
    return text


def pseudocode_rects(page):
    rects = []
    for drawing in page.get_drawings():
        fill = drawing.get("fill")
        r = drawing["rect"]
        if not fill or r.width < 180 or r.height < 35:
            continue
        if fill[0] > 0.95 and fill[1] > 0.9 and fill[2] < 0.92 and fill[0] >= fill[2]:
            rects.append(r)
    return rects


def code_block(page, rect) -> str:
    numbers = []
    bodies = []
    for block in page.get_text("dict")["blocks"]:
        if block["type"] != 0:
            continue
        for line in block["lines"]:
            x0, y0, x1, y1 = line["bbox"]
            if not (rect.y0 - 2 <= y0 <= rect.y1 + 90):
                continue
            if x0 < rect.x0 + 2 or x1 > rect.x1 + 8:
                continue
            text = line_text(line, {"bracket": 0}).strip()
            if not text:
                continue
            if re.fullmatch(r"\d{1,3}", text) and x0 < rect.x0 + 35:
                numbers.append((y0, int(text)))
                continue
            inline = re.match(r"^(\d{1,3})\s+(.*)$", text)
            if inline and x0 < rect.x0 + 35:
                bodies.append((line, int(inline.group(1)), inline.group(2), 0))
            else:
                bodies.append((line, None, text, None))
    if not bodies:
        return ""
    body_x = min(
        (line["bbox"][0] for line, _, _, indent in bodies
         if indent is None and line["bbox"][0] > rect.x0 + 35),
        default=rect.x0 + 42,
    )
    out = []
    for line, inline_num, text, forced_indent in sorted(
        bodies, key=lambda item: (round(item[0]["bbox"][1], 1), item[0]["bbox"][0])
    ):
        y = line["bbox"][1]
        x = line["bbox"][0]
        num = inline_num
        if num is None:
            near = [n for ny, n in numbers if abs(ny - y) <= 7]
            num = near[0] if near else None
        if forced_indent is not None:
            indent = forced_indent
        else:
            indent = max(0, min(8, round((x - body_x) / 21.4)))
        text = re.sub(r"\b([A-Z]) ([A-Z]{3,})", r"\1\2", text)
        text = re.sub(r"\s*\.(?=[A-Za-z])", "(", text)
        text = text.replace(";", ",")
        if text.endswith("/"):
            text = text[:-1] + ")"
        if num is not None:
            out.append("%2d  %s%s" % (num, "    " * indent, text))
        else:
            out.append("    %s%s" % ("    " * indent, text))
    return "\n".join(out)

def figure_caption(block) -> re.Match | None:
    first = block["lines"][0]["spans"][0] if block.get("lines") and block["lines"][0].get("spans") else None
    if not first or "Bold" not in first["font"] or first["size"] > 11:
        return None
    text = " ".join(span["text"] for line in block["lines"] for span in line["spans"]).strip()
    return re.match(r"^Figure\s+(\d+\.\d+|[A-D]\.\d+)\b", text)


def figure_region(page, caption, code_rects):
    cap_top = caption["bbox"][1]
    rects = []
    for drawing in page.get_drawings():
        r = drawing["rect"]
        if r.y1 > cap_top + 2 or r.y0 < 45 or r.width < 2 or r.height < 2:
            continue
        if r.width > page.rect.width * 0.95 and r.height > page.rect.height * 0.9:
            continue
        if any(abs(r.y0 - c.y0) < 2 and abs(r.x0 - c.x0) < 2 for c in code_rects):
            continue
        rects.append(r)
    if not rects:
        return pymupdf.Rect(page.rect.x0 + 40, page.rect.y0 + 55, page.rect.x1 - 40, cap_top - 6)
    box = pymupdf.Rect(rects[0])
    for r in rects[1:]:
        box |= r
    box = pymupdf.Rect(box.x0 - 6, box.y0 - 6, box.x1 + 6, cap_top - 4)
    if box.height < 30:
        box = pymupdf.Rect(page.rect.x0 + 40, max(page.rect.y0 + 55, cap_top - 220), page.rect.x1 - 40, cap_top - 4)
    return box & page.rect


def extract(key: str, pages: bool = False):
    doc = pymupdf.open(str(PDF))
    start, end = chapter_range(doc, str(key))
    slug = chapter_slug(str(key))
    outdir = ROOT / "work" / slug
    imgdir = ROOT / "images" / slug
    outdir.mkdir(parents=True, exist_ok=True)
    imgdir.mkdir(parents=True, exist_ok=True)
    (outdir / "pages").mkdir(exist_ok=True)

    parts = []
    for pno in range(start, end + 1):
        page = doc[pno]
        if pages:
            pix = page.get_pixmap(dpi=110)
            pix.save(str(outdir / "pages" / f"p{pno + 1:04d}.png"))
        code_rects = pseudocode_rects(page)
        code_texts = [code_block(page, r) for r in code_rects]

        blocks = [b for b in page.get_text("dict")["blocks"] if b["type"] == 0]
        captions = []
        for b in blocks:
            m = figure_caption(b)
            if m:
                captions.append((b, m))

        figure_boxes = []
        figure_md = {}
        for b, m in captions:
            label = m.group(1)
            box = figure_region(page, b, code_rects)
            figure_boxes.append(box)
            filename = "fig-%s.jpg" % label.replace(".", "-")
            pix = page.get_pixmap(dpi=DPI, clip=box)
            pix.save(str(imgdir / filename), jpg_quality=88)
            cap_text = " ".join(line_text(line) for line in b["lines"]).strip()
            cap_text = re.sub(r"^Figure\s+", "图 ", cap_text)
            cap_text = re.sub(r"\s+", " ", cap_text)
            figure_md[id(b)] = (
                "![图 %s](images/%s/%s)\n\n*%s*\n" % (label, slug, filename, cap_text)
            )

        items = []
        for b in blocks:
            bbox = pymupdf.Rect(b["bbox"])
            if bbox.y0 < 55 or bbox.y1 > page.rect.height - 35:
                continue
            if any(bbox.intersects(r) for r in code_rects):
                continue
            if any(bbox.intersects(box) for box in figure_boxes):
                continue
            if id(b) in figure_md:
                items.append((bbox.y0, bbox.x0, "figure", figure_md[id(b)]))
                continue
            text = "\n".join(line_text(line) for line in b["lines"]).strip()
            text = re.sub(r"[ \t]+\n", "\n", text)
            text = re.sub(r"\n{3,}", "\n\n", text)
            if not text or re.fullmatch(r"\d+", text):
                continue
            first = b["lines"][0]["spans"][0] if b["lines"] and b["lines"][0].get("spans") else None
            is_heading = bool(first and "Bold" in first["font"] and first["size"] >= 10.5)
            if text.strip() in ("Exercises", "Problems"):
                items.append((bbox.y0, bbox.x0, "heading",
                              ("### " if text.strip() == "Exercises" else "## ") + text.strip()))
            elif is_heading and re.match(r"^\d+(\.\d+)?\s", text) and len(text) < 90:
                items.append((bbox.y0, bbox.x0, "heading", "## " + text))
            else:
                items.append((bbox.y0, bbox.x0, "text", text))

        for rect, code in zip(code_rects, code_texts):
            if code:
                items.append((rect.y0, rect.x0, "code", "```pseudocode\n%s\n```\n" % code))

        items.sort(key=lambda x: (round(x[0], 0), x[1]))
        parts.append("<!-- page %d -->\n" % (pno + 1))
        for _, _, kind, text in items:
            parts.append(text + "\n")
        parts.append("")

    (outdir / "source.md").write_text("\n".join(parts), encoding="utf-8")
    print(f"{slug}: PDF {start + 1}-{end + 1}，{len(parts) // 2} 页，输出 {outdir / 'source.md'}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", required=True)
    ap.add_argument("--pages", action="store_true")
    args = ap.parse_args()
    extract(args.chapter, args.pages)
