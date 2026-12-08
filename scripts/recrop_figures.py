#!/usr/bin/env python3
"""按图号重新裁切插图（用于被裁掉边缘文字的多栏图）。"""
from __future__ import annotations
import argparse, re
from pathlib import Path
import pymupdf

ROOT=Path(__file__).resolve().parent.parent
PDF=ROOT/"算法导论.pdf"

def chapter_range(doc,key):
    toc=doc.get_toc(); start=None
    for level,title,page in toc:
        if level==2 and re.match(r"^%s\s+"%re.escape(str(key)),title or ""):
            start=page; break
    end=None
    for level,title,page in toc:
        if level in (1,2) and page>start:
            end=page-1; break
    return start-1,(end or doc.page_count)-1

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--chapter",required=True)
    ap.add_argument("--labels",required=True,help="逗号分隔，如 8.2,8.3")
    args=ap.parse_args()
    labels=set(x.strip() for x in args.labels.split(","))
    doc=pymupdf.open(str(PDF)); start,end=chapter_range(doc,args.chapter)
    imgdir=ROOT/"images"/("app%s"%args.chapter if str(args.chapter).isalpha() else "ch%02d"%int(args.chapter))
    n=0
    for pno in range(start,end+1):
        page=doc[pno]
        for b in page.get_text("dict")["blocks"]:
            if b["type"]!=0 or not b.get("lines"): continue
            first=b["lines"][0]["spans"][0]
            if "Bold" not in first["font"] or first["size"]>11: continue
            text=" ".join(s["text"] for l in b["lines"] for s in l["spans"]).strip()
            m=re.match(r"^Figure\s+([0-9A-Z]+\.[0-9]+)\b",text)
            if not m or m.group(1) not in labels: continue
            cap_top=b["bbox"][1]; rects=[]
            for d in page.get_drawings():
                r=d["rect"]
                if r.y1<=cap_top+2 and r.y0>=45 and r.width>2 and r.height>2 and not (r.width>page.rect.width*0.95 and r.height>page.rect.height*0.9):
                    rects.append(r)
            if rects:
                box=rects[0]
                for r in rects[1:]:
                    box|=r
                box=pymupdf.Rect(box.x0-70,max(70,box.y0-45),box.x1+130,cap_top-4)
            else:
                box=pymupdf.Rect(page.rect.x0+40,page.rect.y0+55,page.rect.x1-40,cap_top-4)
            box=box & page.rect
            pix=page.get_pixmap(dpi=200,clip=box)
            path=imgdir/("fig-%s.jpg"%m.group(1).replace(".","-"))
            pix.save(str(path),jpg_quality=88)
            print("recropped",path.name,box); n+=1
    print("done",n)

if __name__=="__main__": main()
