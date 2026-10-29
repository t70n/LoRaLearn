#!/usr/bin/env python3
"""LoRaLearn maintenance: book-page links, navigation bars, link check, card counts.

    python3 tools/site_tools.py all     refs + nav + check + cards (run after any edit)
    python3 tools/site_tools.py refs    (re)write the [bNN] book-page link definitions
    python3 tools/site_tools.py nav     (re)write the navigation bar of every mind-map sheet
    python3 tools/site_tools.py check   report broken relative links and anchors
    python3 tools/site_tools.py cards   count flash cards per deck and level

Conventions
- A book citation is a reference-style link [p.18][b18]; "b18" opens the PDF at page 18.
  The definitions live between <!-- refs:start --> and <!-- refs:end --> at the end of the file.
- The sheet order (and so prev/next) is the order of the links in LoRaWAN-Mind_Map/LoRaWAN_MarkMap.md.
  The bar lives between <!-- nav:start --> and <!-- nav:end -->.
Only the Python standard library is used.
"""

import os
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP_DIR = ROOT / "LoRaWAN-Mind_Map"
CARDS_DIR = ROOT / "LoRaWAN-Flash_Cards"
BOOK = ROOT / "Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf"
MAP = MAP_DIR / "LoRaWAN_MarkMap.md"
BOOK_PAGES = 132

REF_USE = re.compile(r"\]\[(b\d+)\]")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)  # examples in code are not citations
REFS_START, REFS_END = "<!-- refs:start -->", "<!-- refs:end -->"
NAV_START, NAV_END = "<!-- nav:start -->", "<!-- nav:end -->"
INLINE_LINK = re.compile(r"\[(?:[^\[\]]|\[[^\]]*\])*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
LINK_DEF = re.compile(r"^\s{0,3}\[([^\]]+)\]:\s*(\S+)", re.M)
MAP_LINK = re.compile(r"\[([^\]]+)\]\((\./[^)]+\.md)\)")
CARD = re.compile(r"^\*\*([A-Z][A-Z0-9]*-[A-Z][A-Z0-9]*-\d+)\*\*\s*(🟢|🟡|🟠|🔴)?", re.M)
LEVELS = {"🟢": "Beginner", "🟡": "Intermediate", "🟠": "Advanced", "🔴": "Expert"}


def markdown_files():
    files = sorted(MAP_DIR.rglob("*.md")) + sorted(CARDS_DIR.glob("*.md"))
    return files + [ROOT / "README.md"]


def rel(target, start_file):
    return os.path.relpath(target, start_file.parent).replace(os.sep, "/")


def strip_block(text, start, end):
    """Remove a marked block (and the blank lines before it)."""
    i = text.find(start)
    if i < 0:
        return text
    j = text.find(end, i)
    j = len(text) if j < 0 else j + len(end)
    return text[:i].rstrip("\n") + "\n" + text[j:].lstrip("\n")


def insert_before_nav(text, block):
    text = text.rstrip("\n") + "\n"
    i = text.find(NAV_START)
    if i < 0:
        return text + "\n" + block + "\n"
    return text[:i].rstrip("\n") + "\n\n" + block + "\n\n" + text[i:]


# ---------------------------------------------------------------------------
# Book-page link definitions
# ---------------------------------------------------------------------------

def write_refs():
    changed = 0
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        body = strip_block(text, REFS_START, REFS_END)
        pages = sorted({int(r[1:]) for r in REF_USE.findall(CODE.sub("", body))})
        if pages:
            book = rel(BOOK, path)
            defs = "\n".join(f'[b{p}]: {book}#page={p} "Book, PDF p.{p}"' for p in pages)
            body = insert_before_nav(body, f"{REFS_START}\n\n{defs}\n\n{REFS_END}")
        if body != text:
            path.write_text(body, encoding="utf-8")
            changed += 1
    print(f"refs: {changed} file(s) updated")


# ---------------------------------------------------------------------------
# Navigation bars
# ---------------------------------------------------------------------------

def short_title(label):
    label = re.sub(r"^[^\w(]+", "", label).strip()  # leading emoji
    return label.split(" — ")[0].strip()


def map_groups():
    """[(subject label, [(path, section, title), ...]), ...] in mind-map order."""
    groups, subject, section = [], None, ""
    for line in MAP.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            subject, section = line[3:].strip(), ""
            groups.append((subject, []))
        elif line.startswith("### "):
            section = line[4:].strip()
        elif groups:
            for label, href in MAP_LINK.findall(line):
                path = (MAP_DIR / href).resolve()
                if path.is_file() and MAP_DIR in path.parents:
                    groups[-1][1].append((path, section, short_title(label)))
    return [g for g in groups if g[1]]


def write_nav():
    groups = map_groups()
    flat = [(subject, item) for subject, items in groups for item in items]
    overview = {subject: items[0][0] for subject, items in groups}
    changed = 0
    for k, (subject, (path, section, title)) in enumerate(flat):
        items = dict(groups)[subject]
        n = [p for p, _, _ in items].index(path) + 1
        parts = []
        if k > 0:
            p, _, t = flat[k - 1][1]
            parts.append(f"⬅️ [{t}]({rel(p, path)})")
        if path == overview[subject]:
            parts.append(f"🗺️ [Mind map]({rel(MAP, path)})")
        elif n > 2:  # sheet 2's previous link is already the overview
            parts.append(f"🗺️ [{short_title(items[0][2])}]({rel(overview[subject], path)})")
        if k + 1 < len(flat):
            p, _, t = flat[k + 1][1]
            parts.append(f"➡️ [{t}]({rel(p, path)})")
        where = f" › {section}" if section else ""
        block = (f"{NAV_START}\n\n---\n📍 **{subject}**{where} · sheet {n}/{len(items)}  \n"
                 f"{' · '.join(parts)}\n{NAV_END}")
        text = path.read_text(encoding="utf-8")
        body = strip_block(text, NAV_START, NAV_END).rstrip("\n") + "\n\n" + block + "\n"
        if body != text:
            path.write_text(body, encoding="utf-8")
            changed += 1
    listed = {p for _, (p, _, _) in flat}
    for path in sorted(MAP_DIR.rglob("*.md")):
        if path != MAP and path not in listed:
            print(f"nav: not in the mind map: {path.relative_to(ROOT)}")
    print(f"nav: {changed} file(s) updated, {len(flat)} sheets in {len(groups)} groups")


# ---------------------------------------------------------------------------
# Link check
# ---------------------------------------------------------------------------

def slug(heading):
    """GitHub-style anchor of a heading."""
    s = re.sub(r"[*_`]|\[([^\]]*)\]\([^)]*\)", r"\1", heading).strip().lower()
    s = "".join(c for c in s if c in " -_" or unicodedata.category(c)[0] in "LN")
    return s.replace(" ", "-")


def anchors(path, cache={}):
    if path not in cache:
        found, seen = set(), {}
        for line in path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
            if m:
                a = slug(m.group(1))
                if a in seen:
                    seen[a] += 1
                    a = f"{a}-{seen[a]}"
                else:
                    seen[a] = 0
                found.add(a)
        cache[path] = found
    return cache[path]


def check_links():
    problems = 0
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        text = CODE.sub("", text)
        targets = INLINE_LINK.findall(text) + [u for _, u in LINK_DEF.findall(text)]
        defined = {k.lower() for k, _ in LINK_DEF.findall(text)}
        for ref in set(REF_USE.findall(text)):
            if ref.lower() not in defined:
                print(f"{path.relative_to(ROOT)}: undefined reference [{ref}]")
                problems += 1
            elif not 1 <= int(ref[1:]) <= BOOK_PAGES:
                print(f"{path.relative_to(ROOT)}: page out of range [{ref}]")
                problems += 1
        for url in targets:
            if re.match(r"^[a-z]+:", url) or url.startswith("#"):
                continue
            file_part, _, anchor = url.partition("#")
            target = (path.parent / file_part).resolve()
            if not target.exists():
                print(f"{path.relative_to(ROOT)}: missing {url}")
                problems += 1
            elif anchor and target.suffix == ".md" and anchor not in anchors(target):
                print(f"{path.relative_to(ROOT)}: missing anchor {url}")
                problems += 1
    print(f"check: {problems} problem(s)")
    return problems


# ---------------------------------------------------------------------------
# Card counts
# ---------------------------------------------------------------------------

def count_cards():
    total = 0
    for qfile in sorted(CARDS_DIR.glob("*-SelfTest-Questions.md")):
        found = CARD.findall(qfile.read_text(encoding="utf-8"))
        per = {name: sum(1 for _, e in found if e == emoji) for emoji, name in LEVELS.items()}
        total += len(found)
        print(f"{qfile.name.split('-')[0]:6} {len(found):3}  " + "  ".join(f"{k} {v}" for k, v in per.items()))
    print(f"cards: {total} in total")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("refs", "all"):
        write_refs()
    if cmd in ("nav", "all"):
        write_nav()
    if cmd in ("cards", "all"):
        count_cards()
    if cmd in ("check", "all"):
        sys.exit(1 if check_links() else 0)
