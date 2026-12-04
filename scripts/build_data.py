#!/usr/bin/env python3
"""สร้าง site/data.json จากไฟล์ Markdown ใน docs/

วิธีใช้:  python scripts/build_data.py
- อ่านทุกไฟล์ docs/<หมวด>/<เลข>-<ชื่อ>.md
- คัดลอกรูปใน images/ ไปไว้ที่ site/images/
ไม่ต้องติดตั้งไลบรารีเพิ่ม (ใช้แค่ Python 3)
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = ROOT / "site"


def parse_value(v):
    v = v.strip()
    if not v:
        return ""
    try:
        return json.loads(v)
    except Exception:
        pass
    if v.startswith("[") and v.endswith("]"):
        return [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
    return v.strip("'\"")


def parse_front(text):
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].strip().splitlines():
                if ":" in line and not line.lstrip().startswith("#"):
                    k, v = line.split(":", 1)
                    meta[k.strip()] = parse_value(v)
            text = text[end + 4:]
    return meta, text.lstrip("\n")


IMG = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def parse_body(body, title):
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    lines = body.split("\n")
    merged = 1
    sections = []
    cur = {"heading": "", "text": [], "code": [], "imgs": []}
    para = []

    def flush_para():
        t = "\n".join(para).strip()
        if t:
            cur["text"].append(t)
        para.clear()

    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("# ") and not sections and not cur["text"] and not cur["code"]:
            i += 1
            continue
        m = re.match(r">\s*รวมจาก\s*(\d+)", ln)
        if m:
            merged = int(m.group(1))
            i += 1
            continue
        if ln.startswith("## "):
            flush_para()
            if cur["text"] or cur["code"] or cur["imgs"] or cur["heading"]:
                sections.append(cur)
            cur = {"heading": ln[3:].strip(), "text": [], "code": [], "imgs": []}
            i += 1
            continue
        if ln.startswith("```"):
            flush_para()
            lang = ln[3:].strip() or "text"
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            cur["code"].append({"lang": lang, "src": "\n".join(buf)})
            i += 1
            continue
        im = IMG.search(ln)
        if im and not ln.replace(im.group(0), "").strip():
            flush_para()
            cur["imgs"].append(Path(im.group(1)).name)
            i += 1
            continue
        if not ln.strip():
            flush_para()
        else:
            para.append(ln)
        i += 1
    flush_para()
    if cur["text"] or cur["code"] or cur["imgs"] or cur["heading"]:
        sections.append(cur)
    return sections, merged


def as_list(v):
    if isinstance(v, list):
        return [str(x) for x in v]
    if not v:
        return []
    return [x.strip() for x in str(v).split(",") if x.strip()]


def main():
    cats = json.loads((ROOT / "categories.json").read_text(encoding="utf-8"))
    syn = json.loads((ROOT / "synonyms.json").read_text(encoding="utf-8"))
    items, errors, used_ids = [], [], {}
    for f in sorted(DOCS.rglob("*.md")):
        if f.name.startswith("_"):
            continue  # ไฟล์ต้นแบบ
        rel = f.relative_to(ROOT).as_posix()
        try:
            meta, body = parse_front(f.read_text(encoding="utf-8"))
            cat = str(meta.get("category") or f.parent.name)
            m = re.match(r"(\d+)", f.stem)
            if not m:
                errors.append(f"{rel}: ชื่อไฟล์ต้องขึ้นต้นด้วยเลข เช่น 300-ชื่อเรื่อง.md")
                continue
            tid = int(m.group(1))
            if tid in used_ids:
                errors.append(f"{rel}: เลข {tid} ซ้ำกับ {used_ids[tid]}")
            used_ids[tid] = rel
            title = str(meta.get("title") or "")
            if not title:
                h = re.search(r"^# (.+)$", body, re.M)
                title = h.group(1).strip() if h else f.stem
            sections, merged = parse_body(body, title)
            langs = sorted({c["lang"] for s in sections for c in s["code"] if c["lang"] != "text"})
            items.append({
                "id": tid, "slug": f.stem, "title": title,
                "category": cat, "category_name": cats.get(cat, cat),
                "tags": as_list(meta.get("tags")), "aliases": as_list(meta.get("aliases")),
                "langs": langs, "merged": merged, "sections": sections, "md": rel,
            })
            for name in (im for s in sections for im in s["imgs"]):
                if not (ROOT / "images" / name).exists():
                    errors.append(f"{rel}: ไม่พบรูป images/{name}")
        except Exception as e:  # ไฟล์เดียวพังไม่ทำให้ทั้งเว็บพัง
            errors.append(f"{rel}: อ่านไม่ได้ ({e})")
    items.sort(key=lambda r: r["id"])
    for r in items:
        if r["category"] not in cats:
            cats[r["category"]] = r["category"]
    SITE.mkdir(exist_ok=True)
    (SITE / "data.json").write_text(
        json.dumps({"cats": cats, "syn": syn, "items": items}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    img_out = SITE / "images"
    if img_out.exists():
        shutil.rmtree(img_out)
    shutil.copytree(ROOT / "images", img_out)
    print(f"สร้าง site/data.json แล้ว: {len(items)} เรื่อง")
    for e in errors:
        print("คำเตือน:", e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
