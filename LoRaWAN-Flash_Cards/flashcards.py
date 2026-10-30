#!/usr/bin/env python3
"""LoRaLearn Flashcards: a small flash-card app for the LoRaWAN self-test question sets.

The app reads every <DECK>-SelfTest-Questions.md file next to this script
(one deck per subject, IOT ... DEV) plus the matching <DECK>-SelfTest-Answers.md file. It shows
one random question at a time; you reveal the answer with a button. Links in an
answer open the mind-map sheet, another answer, or the book PDF at the cited
page.

    python3 flashcards.py            start the app
    python3 flashcards.py --check    only parse the files and print a summary

Write your own answer in the box first (exam practice; it is never saved), then:
Keys:  Ctrl+Enter = show answer · K = I knew it · M = I missed it (once the
       answer is shown) · Ctrl+S = skip for now · Ctrl + / Ctrl - = text size ·
       Ctrl Q = quit

Progress (the cards you have answered, ✓ / ✗) is saved in
flashcards_progress.json next to the question files. A card you have answered is
not asked again until you reset it, so every card in a selection comes up once.

Only the Python standard library is used (tkinter). Anaconda's Tk cannot draw
Greek letters and arrows (it has no Xft font support), so when started with
Anaconda's python3 the app restarts itself with the system /usr/bin/python3.
That Python needs tkinter installed:  sudo apt install python3-tk
"""

import argparse
import json
import os
import random
import re
import shutil
import subprocess
import sys
import textwrap
import webbrowser
from dataclasses import dataclass
from datetime import datetime

# ---------------------------------------------------------------------------
# Question bank
# ---------------------------------------------------------------------------

# level -> (name, what it tests, badge colour, badge text colour)
LEVELS = {
    1: ("Beginner", "core ideas", "#2e7d32", "white"),
    2: ("Intermediate", "reasoning", "#f9a825", "black"),
    3: ("Advanced", "calculations, scenarios", "#ef6c00", "white"),
    4: ("Expert", "design, synthesis", "#c62828", "white"),
}
LEVEL_EMOJI = {"🟢": 1, "🟡": 2, "🟠": 3, "🔴": 4}
WRITE_BG, ANSWER_BG, MINE_BG = "#ffffff", "#fbfbf8", "#eef3fb"  # answer box: writing / model answer / your text
CARD_ID = r"[A-Z][A-Z0-9]*-[A-Z][A-Z0-9]*-\d+"  # RADIO-ST-07
DECK_FILE = re.compile(r"([A-Z][A-Z0-9]*)-SelfTest-Questions\.md")
LINK_DEF = re.compile(r"^\s{0,3}\[([^\]]+)\]:\s*(\S+)")  # [n3-2]: path.pdf#page=2 "title"
REF_LINK = re.compile(r"\[([^\]]+)\]\[([^\]]*)\]")  # [N3 §3.1 p.2][n3-2]
OPT_MARK = re.compile("⚠\ufe0f?\\s*opt\\b\\s*")


@dataclass
class Card:
    id: str
    lecture: str  # deck = file prefix: "IOT" ... "DEV"
    section: str  # concept section, e.g. "Link Budget and Range"
    level: int  # 1..4, see LEVELS
    optional: bool  # marked ⚠️opt (not exam-relevant)
    question: str  # Markdown
    answer: str  # Markdown
    review: str  # Markdown line with links to the mind-map sheets


DECK_ORDER = ["IOT", "RADIO", "LORA", "WAN", "SEC", "FRAME", "LNS", "APP", "DEV"]  # the book's order


def lecture_key(name):
    """Deck order: the subjects in the book's order, then any other deck alphabetically."""
    if name in DECK_ORDER:
        return (0, DECK_ORDER.index(name), name)
    return (1, 0, name)


def clean_title(title):
    """'Subject 2 — Self-Test Questions: Radio Fundamentals' -> 'Radio Fundamentals'."""
    if ": " in title:
        return title.split(": ", 1)[1].strip()
    return title.split(" — ")[0].strip()


def parse_answers(path, warnings):
    """Return {card id: (answer markdown, review line)} for one *-SelfTest-Answers.md file."""
    if not os.path.exists(path):
        warnings.append(f"missing answers file: {os.path.basename(path)}")
        return {}
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    answers, review, current, buf = {}, "", None, []
    refs = {m.group(1).lower(): m.group(2) for m in map(LINK_DEF.match, lines) if m}

    def resolve(markdown):
        """Turn reference-style links [text][ref] into inline links [text](url)."""
        def inline(m):
            url = refs.get((m.group(2) or m.group(1)).lower())
            return f"[{m.group(1)}]({url})" if url else m.group(0)
        return REF_LINK.sub(inline, markdown) if refs else markdown

    def flush():
        if current:
            body = "\n".join(buf).strip("\n")
            body = re.sub(r"^⚠\ufe0f?\s*opt\s*\n", "", body)  # the badge shows it
            answers[current] = (resolve(body), resolve(review))

    for line in lines:
        m = re.match(rf"^###\s+({CARD_ID})\s*$", line)
        if m:
            flush()
            current, buf = m.group(1), []
        elif line.startswith("#") or line.strip() == "---":
            flush()
            current, buf = None, []
            if line.startswith("## "):
                review = ""
        elif LINK_DEF.match(line) or line.lstrip().startswith("<!--"):
            continue
        elif current is None:
            if line.startswith("📖"):
                review = line
        else:
            buf.append(line)
    flush()
    return answers


def parse_bank(folder):
    """Read every <lecture>-SelfTest-Questions.md in folder. Returns (cards, titles, warnings)."""
    cards, titles, warnings = [], {}, []
    decks = {DECK_FILE.fullmatch(f).group(1): f for f in os.listdir(folder) if DECK_FILE.fullmatch(f)}
    for lecture in sorted(decks, key=lecture_key):
        qfile = decks[lecture]
        answers = parse_answers(os.path.join(folder, f"{lecture}-SelfTest-Answers.md"), warnings)
        with open(os.path.join(folder, qfile), encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        section, seen = "", set()
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith("# ") and lecture not in titles:
                titles[lecture] = clean_title(line[2:])
            elif line.startswith("## "):
                section = re.sub(r"^\d+\.\s*", "", line[3:]).strip()
            m = re.match(rf"^\*\*({CARD_ID})\*\*\s*(.*)$", line)
            if m:
                para = [m.group(2)]
                while i + 1 < len(lines) and lines[i + 1].strip():
                    i += 1
                    para.append(lines[i])
                card = make_card(m.group(1), lecture, section, "\n".join(para), answers, warnings)
                if card.id in seen:
                    warnings.append(f"{card.id}: duplicate question id")
                seen.add(card.id)
                cards.append(card)
            i += 1
        for cid in sorted(set(answers) - seen):
            warnings.append(f"{cid}: answer without a question")
    return cards, titles, warnings


def make_card(cid, lecture, section, text, answers, warnings):
    level = 2
    m = re.match(r"\s*(🟢|🟡|🟠|🔴)\s*", text)
    if m:
        level = LEVEL_EMOJI[m.group(1)]
        text = text[m.end():]
    else:
        warnings.append(f"{cid}: no difficulty marker, using Medium")
    m = OPT_MARK.match(text)
    optional = bool(m)
    if m:
        text = text[m.end():]
    text = re.sub(r"\s*\[→ A\]\([^)]*\)\s*$", "", text.strip())
    if cid in answers:
        answer, review = answers[cid]
    else:
        warnings.append(f"{cid}: no answer found")
        answer, review = "*(No answer found in the answers file.)*", ""
    return Card(cid, lecture, section, level, optional, text, answer, review)


# ---------------------------------------------------------------------------
# Progress file
# ---------------------------------------------------------------------------


PROGRESS_VERSION = 1


class Progress:
    """Remembers which cards were answered (and how) plus the app settings."""

    def __init__(self, path):
        self.path = path
        self.data = {"version": PROGRESS_VERSION, "cards": {}, "settings": {}}
        try:
            with open(path, encoding="utf-8") as fh:
                loaded = json.load(fh)
            if isinstance(loaded, dict):
                self.data.update(loaded)
        except FileNotFoundError:
            pass
        except (OSError, ValueError) as exc:
            backup = path + ".corrupt"
            print(f"warning: could not read {path} ({exc}); moved it to {backup}", file=sys.stderr)
            try:
                os.replace(path, backup)
            except OSError:
                pass

    @property
    def cards(self):
        return self.data.setdefault("cards", {})

    @property
    def settings(self):
        return self.data.setdefault("settings", {})

    def entry(self, cid):
        return self.cards.get(cid, {})

    def record(self, cid, result):
        entry = self.cards.setdefault(cid, {})
        entry["seen"] = True
        entry["result"] = result
        entry["count"] = entry.get("count", 0) + 1
        entry["last"] = datetime.now().isoformat(timespec="seconds")
        self.save()

    def forget(self, ids):
        for cid in ids:
            self.cards.pop(cid, None)
        self.save()

    def save(self):
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(self.data, fh, indent=1, ensure_ascii=False)
        os.replace(tmp, self.path)


# ---------------------------------------------------------------------------
# Markdown subset -> text runs
# ---------------------------------------------------------------------------

# Colour emoji can crash Tk on Linux (X error "BadLength"), so they never reach a widget.
EMOJI_TEXT = {"🟢": "(beginner)", "🟡": "(intermediate)", "🟠": "(advanced)", "🔴": "(expert)", "📖": "",
              "⭐": "(beyond the book)", "✅": "(ok)"}


def sanitize(text):
    text = OPT_MARK.sub("[optional] ", text)
    for emoji, words in EMOJI_TEXT.items():
        text = text.replace(emoji, words)
    text = text.replace("⚠", "(!)").replace("\ufe0f", "")
    return "".join(ch for ch in text if ord(ch) <= 0xFFFF)


INLINE_RE = re.compile(
    r"""
      (?P<esc>\\[\\`*_{}\[\]()\#+\-.!|$>~])
    | (?P<code>`+)(?P<ctext>.+?)(?P=code)
    | (?P<math>\$(?P<mtext>[^$\n]+?)\$)
    | (?P<link>\[(?P<ltext>(?:[^\[\]\\]|\\.|\[[^\]]*\])*)\]\((?P<lurl>[^)\s]+)\))
    | (?P<bi>\*\*\*(?P<bitext>(?:[^*\\]|\\.)+?)\*\*\*)
    | (?P<bold>\*\*(?P<btext>(?:[^*\\]|\\.|\*(?!\*))+?)\*\*)
    | (?P<ital>(?<![\w*\\])\*(?P<itext>[^*\s](?:(?:[^*\\]|\\.|\*\*(?:[^*\\]|\\.)+?\*\*)*?[^*\s\\])?)\*(?![\w*]))
    """,
    re.X | re.S,
)


def parse_inline(text, style=frozenset()):
    """Split inline Markdown into (text, style) runs.

    A style is a frozenset of flags: bold, italic, code, sub, sup, and ("link", url).
    """
    runs, pos = [], 0
    for m in INLINE_RE.finditer(text):
        if m.start() > pos:
            runs.append((text[pos:m.start()], style))
        if m.group("esc"):
            runs.append((m.group("esc")[1], style))
        elif m.group("code"):
            runs.append((m.group("ctext"), style | {"code"}))
        elif m.group("math"):
            for piece, script in latex_runs(m.group("mtext")):
                runs.append((piece, style | {script} if script else style))
        elif m.group("link"):
            runs += parse_inline(m.group("ltext"), style | {("link", m.group("lurl"))})
        elif m.group("bi"):
            runs += parse_inline(m.group("bitext"), style | {"bold", "italic"})
        elif m.group("bold"):
            runs += parse_inline(m.group("btext"), style | {"bold"})
        else:
            runs += parse_inline(m.group("itext"), style | {"italic"})
        pos = m.end()
    if pos < len(text):
        runs.append((text[pos:], style))
    return runs


# --- the little LaTeX used in L1/L3 ($b_t = f(b_{t-1}, o_t)$ ...) -> Unicode + sub/superscripts

GREEK = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "Delta": "Δ", "epsilon": "ε",
    "theta": "θ", "lambda": "λ", "mu": "μ", "pi": "π", "rho": "ρ", "sigma": "σ",
    "Sigma": "Σ", "tau": "τ", "phi": "φ", "omega": "ω", "Omega": "Ω",
}
SYMBOLS = {
    "to": " → ", "rightarrow": " → ", "leftarrow": " ← ", "Rightarrow": " ⇒ ",
    "implies": " ⇒ ", "iff": " ⇔ ", "mapsto": " ↦ ", "wedge": " ∧ ", "land": " ∧ ",
    "vee": " ∨ ", "lor": " ∨ ", "neg": "¬", "in": " ∈ ", "notin": " ∉ ", "sim": " ∼ ",
    "mid": " | ", "times": " × ", "cdot": "·", "leq": " ≤ ", "le": " ≤ ", "geq": " ≥ ",
    "ge": " ≥ ", "neq": " ≠ ", "approx": " ≈ ", "subseteq": " ⊆ ", "cup": " ∪ ",
    "cap": " ∩ ", "emptyset": "∅", "forall": "∀", "exists": "∃", "infty": "∞",
    "dots": "…", "ldots": "…", "cdots": "⋯", "star": "*", "ast": "*", "prime": "′",
    "partial": "∂", "sum": "Σ", "prod": "Π", "pm": "±", "circ": "∘", "arg": "arg ",
    "max": "max", "min": "min", "log": "log", "exp": "exp", "quad": "  ", "qquad": "    ",
}
INVISIBLE = {"big", "Big", "bigg", "Bigg", "bigl", "bigr", "Bigl", "Bigr", "left", "right", "displaystyle"}
ACCENTS = {"hat": "\u0302", "bar": "\u0304", "tilde": "\u0303", "vec": "\u20d7", "dot": "\u0307"}


def latex_runs(src):
    """Convert a small LaTeX formula into [(text, None|'sub'|'sup')] runs."""
    out = []

    def emit(piece, script):
        if not piece:
            return
        if out and out[-1][1] == script:
            out[-1] = (out[-1][0] + piece, script)
        else:
            out.append((piece, script))

    def read_arg(s, i):
        while i < len(s) and s[i] == " ":
            i += 1
        if i >= len(s):
            return "", i
        if s[i] == "{":
            depth, j = 0, i
            while j < len(s):
                if s[j] == "\\":
                    j += 2
                    continue
                if s[j] == "{":
                    depth += 1
                elif s[j] == "}":
                    depth -= 1
                    if depth == 0:
                        return s[i + 1:j], j + 1
                j += 1
            return s[i + 1:], len(s)
        if s[i] == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", s[i:])
            return m.group(0), i + len(m.group(0))
        return s[i], i + 1

    def plain(s):
        return "".join(piece for piece, _ in latex_runs(s))

    def conv(s, script):
        i = 0
        while i < len(s):
            c = s[i]
            if c == "\\":
                m = re.match(r"\\([A-Za-z]+)\s*", s[i:])
                if not m:  # \, \; \{ \} \| ...
                    ch = s[i + 1] if i + 1 < len(s) else ""
                    emit({",": " ", ";": " ", ":": " ", "!": "", " ": " ", "|": "‖", "\\": " "}.get(ch, ch), script)
                    i += 2
                    continue
                name = m.group(1)
                i += len(m.group(0))
                if name == "text":
                    arg, i = read_arg(s, i)
                    emit(arg, script)
                elif name in ("mathrm", "mathbf", "mathit", "operatorname", "textbf", "textit"):
                    arg, i = read_arg(s, i)
                    conv(arg, script)
                elif name in ACCENTS:
                    arg, i = read_arg(s, i)
                    inner = plain(arg)
                    emit(inner[:1] + ACCENTS[name] + inner[1:], script)
                elif name == "xrightarrow":
                    arg, i = read_arg(s, i)
                    emit(" —", script)
                    conv(arg, script)
                    emit("→ ", script)
                elif name in INVISIBLE:
                    pass
                elif name in GREEK:
                    emit(GREEK[name], script)
                elif name in SYMBOLS:
                    emit(SYMBOLS[name], script)
                else:
                    emit(name, script)
            elif c in "^_":
                arg, i = read_arg(s, i + 1)
                conv(arg, "sup" if c == "^" else "sub")
            elif c in "{}":
                i += 1
            else:
                emit(c, script)
                i += 1

    conv(src, None)
    return out


SUB_MAP = str.maketrans("0123456789+-=()aehijklmnoprstuvx", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ")
SUP_MAP = str.maketrans("0123456789+-=()in", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁱⁿ")


def plain_text(markdown):
    """Inline Markdown -> plain text (used for table cells drawn in a monospace grid)."""
    parts = []
    for piece, style in parse_inline(markdown):
        if "sub" in style:
            ok = all(ch in "0123456789+-=()aehijklmnoprstuvx" for ch in piece)
            piece = piece.translate(SUB_MAP) if ok else "_" + piece
        elif "sup" in style:
            ok = all(ch in "0123456789+-=()in" for ch in piece)
            piece = piece.translate(SUP_MAP) if ok else "^" + piece
        parts.append(piece)
    return sanitize("".join(parts))


def split_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", s)]


def is_separator(cells):
    return all(re.fullmatch(r":?-{2,}:?", c.strip()) for c in cells if c.strip()) and any(cells)


LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")


# ---------------------------------------------------------------------------
# GUI
# ---------------------------------------------------------------------------

try:
    import tkinter as tk
    from tkinter import font as tkfont
    from tkinter import messagebox, ttk
except ImportError:  # handled in main()
    tk = None


class FontBook:
    """Shared fonts; changing the base size resizes every widget at once."""

    def __init__(self, root, base):
        families = set(tkfont.families(root))
        self.family = "DejaVu Sans" if "DejaVu Sans" in families else tkfont.nametofont("TkDefaultFont").actual("family")
        self.mono = "DejaVu Sans Mono" if "DejaVu Sans Mono" in families else tkfont.nametofont("TkFixedFont").actual("family")
        self.base = base
        self.cache = {}

    def size(self, scale, mono):
        return max(6, round(self.base * scale * (0.92 if mono else 1.0)))

    def get(self, bold=False, italic=False, mono=False, scale=1.0):
        key = (bold, italic, mono, scale)
        if key not in self.cache:
            self.cache[key] = tkfont.Font(
                family=self.mono if mono else self.family,
                size=self.size(scale, mono),
                weight="bold" if bold else "normal",
                slant="italic" if italic else "roman",
            )
        return self.cache[key]

    def set_base(self, base):
        self.base = base
        for (bold, italic, mono, scale), fnt in self.cache.items():
            fnt.configure(size=self.size(scale, mono))


class MarkdownView:
    """Renders the Markdown subset used in the question bank into a tk.Text widget."""

    def __init__(self, text, fonts, on_link):
        self.t = text
        self.fonts = fonts
        self.on_link = on_link
        self.font_tags = set()
        self.link_tags = []
        t = text
        t.tag_configure("muted", foreground="#666666")
        t.tag_configure("para", spacing1=2, spacing3=2, lmargin1=4, lmargin2=4)
        t.tag_configure("quote", foreground="#555555", lmargin1=20, lmargin2=20, spacing1=2, spacing3=2)
        t.tag_configure("codeblock", background="#f3f4f6", lmargin1=18, lmargin2=18)
        t.tag_configure("code_bg", background="#eceef1")
        t.tag_configure("table", wrap="none", lmargin1=12, lmargin2=12)
        t.tag_configure("stack0", lmargin1=12, lmargin2=26, spacing1=3)
        t.tag_configure("stack1", lmargin1=34, lmargin2=34)
        t.tag_configure("sub", offset=-3)
        t.tag_configure("sup", offset=5)
        t.tag_configure("link", foreground="#1565c0", underline=True)

    def font_tag(self, bold=False, italic=False, mono=False, scale=1.0):
        name = f"font_{int(bold)}{int(italic)}{int(mono)}_{round(scale * 100)}"
        if name not in self.font_tags:
            self.t.tag_configure(name, font=self.fonts.get(bold, italic, mono, scale))
            self.font_tags.add(name)
        return name

    def list_tag(self, level, marker):
        indent = 8 + 22 * level
        hang = self.fonts.get().measure(marker + " ")
        name = f"li_{level}_{hang}"
        self.t.tag_configure(name, lmargin1=indent, lmargin2=indent + hang, spacing1=2, spacing3=1)
        return name

    def clear(self):
        self.t.configure(state="normal")
        self.t.delete("1.0", "end")
        for tag in self.link_tags:
            self.t.tag_delete(tag)
        self.link_tags = []

    def finish(self):
        self.t.tag_raise("link")
        self.t.tag_raise("sub")
        self.t.tag_raise("sup")
        self.t.configure(state="disabled")

    def insert(self, text, tags=()):
        self.t.insert("end", sanitize(text), tags)

    def runs(self, runs, block=(), scale=1.0, bold=False, italic=False, mono=False):
        for piece, style in runs:
            script = "sub" if "sub" in style else "sup" if "sup" in style else None
            tags = [
                self.font_tag(
                    bold or "bold" in style,
                    italic or "italic" in style,
                    mono or "code" in style,
                    scale * (0.75 if script else 1.0),
                ),
                *block,
            ]
            if "code" in style:
                tags.append("code_bg")
            if script:
                tags.append(script)
            url = next((s[1] for s in style if isinstance(s, tuple) and s[0] == "link"), None)
            if url:
                ltag = f"link_{len(self.link_tags)}"
                self.link_tags.append(ltag)
                self.t.tag_bind(ltag, "<Button-1>", lambda _e, u=url: self.on_link(u))
                self.t.tag_bind(ltag, "<Enter>", lambda _e: self.t.configure(cursor="hand2"))
                self.t.tag_bind(ltag, "<Leave>", lambda _e: self.t.configure(cursor=""))
                tags += ["link", ltag]
            self.insert(piece, tuple(tags))

    def inline(self, text, block=(), **kw):
        self.runs(parse_inline(text), block, **kw)

    def render(self, markdown, scale=1.0, base_block=("para",)):
        lines = markdown.split("\n")
        i, blank, list_level = 0, True, None
        while i < len(lines):
            line = lines[i]
            s = line.strip()
            if not s:
                if not blank:
                    self.insert("\n", (self.font_tag(scale=scale * 0.5),))
                blank, list_level = True, None
                i += 1
                continue
            blank = False
            if s.startswith("```"):
                block = []
                i += 1
                while i < len(lines) and not lines[i].strip().startswith("```"):
                    block.append(lines[i])
                    i += 1
                self.insert("\n".join(block) + "\n", (self.font_tag(mono=True, scale=scale), "codeblock"))
                i += 1
                continue
            if s.startswith("|"):
                rows = []
                while i < len(lines) and lines[i].strip().startswith("|"):
                    rows.append(lines[i])
                    i += 1
                self.table(rows, scale)
                continue
            heading = re.match(r"^(#{1,6})\s+(.*)$", s)
            list_item = LIST_RE.match(line)
            if heading:
                size = {1: 1.35, 2: 1.22, 3: 1.12}.get(len(heading.group(1)), 1.05)
                self.inline(heading.group(2), base_block, scale=scale * size, bold=True)
            elif s.startswith(">"):
                self.inline(re.sub(r"^>\s?", "", s), ("quote",), scale=scale, italic=True)
            elif list_item:
                indent, marker, content = list_item.groups()
                list_level = min((len(indent.expandtabs(4)) + 1) // 3, 3)
                if marker in "-*+":
                    marker = "•◦▪▪"[list_level]
                tag = self.list_tag(list_level, marker)
                self.insert(marker + " ", (self.font_tag(scale=scale), tag))
                self.inline(content, (tag,), scale=scale)
            elif list_level is not None and line[:1] in (" ", "\t"):
                level = min((len(line) - len(line.lstrip()) + 1) // 3, 3)
                tag = self.list_tag(level, "  ")
                self.inline(s, (tag,), scale=scale)
            else:
                list_level = None
                self.inline(s, base_block, scale=scale)
            self.insert("\n", (self.font_tag(scale=scale),))
            i += 1

    # -- tables ----------------------------------------------------------------

    def table(self, rows_src, scale):
        rows = [split_row(r) for r in rows_src]
        rows = [r for r in rows if not is_separator(r)]
        if not rows:
            return
        ncols = max(len(r) for r in rows)
        rows = [r + [""] * (ncols - len(r)) for r in rows]
        plain = [[plain_text(c) for c in r] for r in rows]
        mono = self.fonts.get(mono=True, scale=scale)
        width = self.t.winfo_width()
        if width < 100:
            width = int(self.t.cget("width")) * self.fonts.get().measure("0")
        avail = max(20, (width - 40) // max(1, mono.measure("0")))
        has_links = any("](" in cell for row in rows for cell in row)  # grid cells can't hold links
        widths = fit_columns(plain, avail) if ncols <= 4 and not has_links else None
        if widths:
            self.grid(plain, widths, scale)
        else:
            self.stacked(rows, scale)

    def grid(self, plain, widths, scale):
        body = (self.font_tag(mono=True, scale=scale), "table")
        head = (self.font_tag(bold=True, mono=True, scale=scale), "table")
        wrapped_rows = [[textwrap.wrap(c, width=w) or [""] for c, w in zip(r, widths)] for r in plain]
        multi = any(len(cell) > 1 for row in wrapped_rows[1:] for cell in row)
        rule = "─┼─".join("─" * w for w in widths) + "\n"
        for n, row in enumerate(wrapped_rows):
            for k in range(max(len(cell) for cell in row)):
                parts = [(cell[k] if k < len(cell) else "").ljust(w) for cell, w in zip(row, widths)]
                self.insert(" │ ".join(parts).rstrip() + "\n", head if n == 0 else body)
            if n == 0:
                self.insert(rule, body)
            elif multi and n < len(wrapped_rows) - 1:
                self.insert(rule.replace("─", "╌"), body + ("muted",))

    def stacked(self, rows, scale):
        header, data = rows[0], rows[1:]
        for row in data:
            self.insert("• ", (self.font_tag(scale=scale), "stack0"))
            self.inline(row[0], ("stack0",), scale=scale, bold=True)
            self.insert("\n", (self.font_tag(scale=scale),))
            for label, cell in zip(header[1:], row[1:]):
                if not cell.strip():
                    continue
                label = plain_text(label).strip()
                if label:
                    self.insert(label + ": ", (self.font_tag(italic=True, scale=scale), "stack1", "muted"))
                self.inline(cell, ("stack1",), scale=scale)
                self.insert("\n", (self.font_tag(scale=scale),))


def pdf_at_page(path, page):
    """Command that opens a PDF at a given page with the default viewer, if it supports that."""
    try:
        viewer = subprocess.run(["xdg-mime", "query", "default", "application/pdf"],
                                capture_output=True, text=True, timeout=5).stdout.lower()
    except (OSError, subprocess.SubprocessError):
        return None
    if "evince" in viewer and shutil.which("evince"):
        return ["evince", "--page-index", page, path]
    if "okular" in viewer and shutil.which("okular"):
        return ["okular", "--page", page, path]
    return None


def fit_columns(plain, avail):
    """Column widths (in characters) that fit avail, or None if the table is too wide."""
    n = len(plain[0])
    natural = [max(len(r[j]) for r in plain) for j in range(n)]
    longest_word = [max((len(w) for r in plain for w in r[j].split()), default=1) for j in range(n)]
    floor = [min(natural[j], max(10, min(18, longest_word[j]))) for j in range(n)]
    widths = natural[:]
    while sum(widths) + 3 * (n - 1) > avail:
        shrinkable = [j for j in range(n) if widths[j] > floor[j]]
        if not shrinkable:
            return None
        j = max(shrinkable, key=lambda k: widths[k])
        widths[j] -= 1
    # very long text squeezed into a narrow column reads badly: use the stacked layout
    if any(natural[j] > 60 and widths[j] < 24 for j in range(n)):
        return None
    return widths


class FlashcardApp:
    def __init__(self, root, cards, titles, progress, folder):
        self.root = root
        self.cards = cards
        self.by_id = {c.id: c for c in cards}
        self.titles = titles
        self.progress = progress
        self.folder = folder
        self.lectures = sorted({c.lecture for c in cards}, key=lecture_key)
        settings = progress.settings
        chosen = settings.get("lectures") or self.lectures[:1]
        self.var_lecture = {name: tk.BooleanVar(value=name in chosen) for name in self.lectures}
        levels = settings.get("levels") or list(LEVELS)
        self.var_level = {lv: tk.BooleanVar(value=lv in levels) for lv in LEVELS}
        self.var_skip_opt = tk.BooleanVar(value=settings.get("skip_optional", False))
        self.var_mode = tk.StringVar(value=settings.get("mode", "new"))
        self.fonts = FontBook(root, int(settings.get("font_size", 11)))
        # cards answered in this session, per mode ("new" cards are tracked by the progress file)
        self.session_done = {"new": set(), "missed": set(), "all": set()}
        self.session_skipped = set()
        self.current, self.revealed, self.my_answer = None, False, ""
        self._width = 0
        self.build_ui()
        if settings.get("geometry"):
            try:
                root.geometry(settings["geometry"])
            except tk.TclError:
                pass
        root.protocol("WM_DELETE_WINDOW", self.quit)
        self.next_card()

    # -- layout --------------------------------------------------------------

    def build_ui(self):
        root = self.root
        root.title("LoRaLearn Flashcards")
        width = min(1150, root.winfo_screenwidth() - 60)
        height = min(900, root.winfo_screenheight() - 90)
        root.geometry(f"{width}x{height}")
        root.minsize(900, 520)  # narrower would cut off the deck and difficulty rows
        style = ttk.Style(root)
        if "clam" in style.theme_names():
            style.theme_use("clam")
        style.configure("Big.TButton", padding=(14, 6))

        deck = ttk.LabelFrame(root, text=" Deck ", padding=(10, 4))
        deck.pack(fill="x", padx=10, pady=(8, 4))

        row = ttk.Frame(deck)
        row.pack(fill="x", pady=2)
        ttk.Label(row, text="Subjects:", width=11).pack(side="left")
        for name in self.lectures:
            ttk.Checkbutton(row, text=name, variable=self.var_lecture[name], takefocus=False,
                            command=self.on_filter).pack(side="left", padx=(0, 8))
        ttk.Button(row, text="All", width=5, takefocus=False,
                   command=lambda: self.set_all(self.var_lecture, True)).pack(side="left", padx=(8, 2))
        ttk.Button(row, text="None", width=5, takefocus=False,
                   command=lambda: self.set_all(self.var_lecture, False)).pack(side="left")

        row = ttk.Frame(deck)
        row.pack(fill="x", pady=2)
        ttk.Label(row, text="Difficulty:", width=11).pack(side="left")
        for lv, (name, tests, _bg, _fg) in LEVELS.items():
            ttk.Checkbutton(row, text=f"{name} ({tests})", variable=self.var_level[lv], takefocus=False,
                            command=self.on_filter).pack(side="left", padx=(0, 10))

        row = ttk.Frame(deck)
        row.pack(fill="x", pady=2)
        ttk.Label(row, text="Show:", width=11).pack(side="left")
        for value, text in (("new", "New cards (not answered yet)"), ("missed", "Cards I missed (✗)"),
                            ("all", "All cards (ignore progress)")):
            ttk.Radiobutton(row, text=text, value=value, variable=self.var_mode, takefocus=False,
                            command=self.on_filter).pack(side="left", padx=(0, 12))

        row = ttk.Frame(deck)
        row.pack(fill="x", pady=2)
        ttk.Label(row, text="", width=11).pack(side="left")
        ttk.Checkbutton(row, text="Skip optional cards (not exam-relevant)", variable=self.var_skip_opt,
                        takefocus=False, command=self.on_filter).pack(side="left")
        ttk.Button(row, text="Reset progress…", takefocus=False, command=self.reset).pack(side="right")

        self.progress_label = ttk.Label(deck, foreground="#444444")
        self.progress_label.pack(fill="x", pady=(4, 2))

        # the button bar is packed before the card so it stays visible in a small window
        bar = ttk.Frame(root, padding=(10, 6, 10, 10))
        bar.pack(side="bottom", fill="x")

        card = ttk.Frame(root, padding=(10, 4))
        card.pack(fill="both", expand=True)
        head = ttk.Frame(card)
        head.pack(fill="x")
        self.badge = tk.Label(head, padx=8, pady=2, font=self.fonts.get(bold=True, scale=0.9))
        self.badge.pack(side="left")
        self.opt_badge = tk.Label(head, text="optional · not exam-relevant", padx=6, pady=2, bg="#e0e0e0",
                                  fg="#333333", font=self.fonts.get(scale=0.85))
        self.card_id = ttk.Label(head, foreground="#777777", font=self.fonts.get(scale=0.9))
        self.card_id.pack(side="right")
        self.where = ttk.Label(card, font=self.fonts.get(bold=True, scale=0.95), justify="left")
        self.where.pack(fill="x", pady=(4, 0))
        card.bind("<Configure>", lambda e: self.where.configure(wraplength=max(200, e.width - 30)))

        common = dict(wrap="word", relief="flat", borderwidth=0, highlightthickness=0, padx=14, pady=10,
                      cursor="arrow", background="#ffffff", foreground="#1f1f1f", width=80)
        self.qtext = tk.Text(card, height=3, font=self.fonts.get(scale=1.18), **common)
        self.qtext.pack(fill="x", pady=(6, 6))
        self.qview = MarkdownView(self.qtext, self.fonts, self.open_link)

        abox = ttk.Frame(card)
        abox.pack(fill="both", expand=True)
        # Before "Show answer" this box is where you write your own answer (never saved);
        # afterwards it shows your text above the model answer.
        self.atext = tk.Text(abox, height=8, font=self.fonts.get(), undo=True, maxundo=-1,
                             background=WRITE_BG, highlightthickness=1, highlightbackground="#cfcfcf",
                             highlightcolor="#1565c0", insertbackground="#1f1f1f",
                             **{k: v for k, v in common.items() if k not in ("background", "highlightthickness")})
        scroll = ttk.Scrollbar(abox, orient="vertical", command=self.atext.yview)
        self.atext.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.atext.pack(side="left", fill="both", expand=True)
        self.aview = MarkdownView(self.atext, self.fonts, self.open_link)
        self.atext.tag_configure("mine", background=MINE_BG, lmargin1=10, lmargin2=10, rmargin=10,
                                 spacing1=2, spacing3=2)
        self.atext.bind("<Configure>", self.on_resize)
        self.atext.bind("<Control-Return>", self.reveal_from_box)
        self.atext.bind("<Control-KP_Enter>", self.reveal_from_box)
        for sequence in ("<Key>", "<ButtonRelease>", "<<Paste>>"):
            self.atext.bind(sequence, lambda e: self.root.after_idle(self.update_hint), add="+")
        self.hint = tk.Label(self.atext, text="Write your answer here, as in the exam (it is not saved).   "
                             "Ctrl+Enter = show answer", font=self.fonts.get(italic=True), fg="#9a9a9a",
                             bg=WRITE_BG, padx=0, pady=0, cursor="xterm")
        self.hint.bind("<Button-1>", lambda e: self.atext.focus_set())

        self.btn_show = ttk.Button(bar, text="Show answer  [Ctrl+Enter]", style="Big.TButton", command=self.reveal)
        self.btn_show.pack(side="left")
        self.btn_skip = ttk.Button(bar, text="Skip for now  [Ctrl+S]", command=self.skip)
        self.btn_skip.pack(side="left", padx=8)
        self.btn_missed = ttk.Button(bar, text="✗  I missed it  [M]", style="Big.TButton",
                                     command=lambda: self.mark("missed"))
        self.btn_missed.pack(side="right")
        self.btn_knew = ttk.Button(bar, text="✓  I knew it  [K]", style="Big.TButton",
                                   command=lambda: self.mark("knew"))
        self.btn_knew.pack(side="right", padx=8)
        self.status = ttk.Label(bar, foreground="#666666")
        self.status.pack(side="left", padx=12)

        root.bind("<space>", lambda e: None if self.typing(e) else self.reveal())
        root.bind("<Control-Return>", lambda e: self.reveal())
        root.bind("<Control-KP_Enter>", lambda e: self.reveal())
        for key, action in (("k", lambda: self.mark("knew")), ("m", lambda: self.mark("missed"))):
            root.bind(f"<KeyPress-{key}>", lambda e, a=action: None if self.typing(e) else a())
            root.bind(f"<KeyPress-{key.upper()}>", lambda e, a=action: None if self.typing(e) else a())
        root.bind("<Control-s>", lambda e: self.skip())
        root.bind("<Control-S>", lambda e: self.skip())
        root.bind("<Control-plus>", lambda e: self.zoom(+1))
        root.bind("<Control-equal>", lambda e: self.zoom(+1))
        root.bind("<Control-KP_Add>", lambda e: self.zoom(+1))
        root.bind("<Control-minus>", lambda e: self.zoom(-1))
        root.bind("<Control-KP_Subtract>", lambda e: self.zoom(-1))
        root.bind("<Control-q>", lambda e: self.quit())

    # -- deck logic ----------------------------------------------------------

    def selection(self):
        lectures = {n for n, v in self.var_lecture.items() if v.get()}
        levels = {lv for lv, v in self.var_level.items() if v.get()}
        skip_opt = self.var_skip_opt.get()
        return [c for c in self.cards
                if c.lecture in lectures and c.level in levels and not (skip_opt and c.optional)]

    def pool(self, selection):
        mode = self.var_mode.get()
        if mode == "new":
            cards = [c for c in selection if not self.progress.entry(c.id).get("seen")]
        elif mode == "missed":
            cards = [c for c in selection if self.progress.entry(c.id).get("result") == "missed"
                     and c.id not in self.session_done["missed"]]
        else:
            cards = [c for c in selection if c.id not in self.session_done["all"]]
        fresh = [c for c in cards if c.id not in self.session_skipped]
        if not fresh and cards:  # only skipped cards are left: offer them again
            self.session_skipped -= {c.id for c in cards}
            fresh = cards
        return fresh

    def next_card(self):
        selection = self.selection()
        pool = self.pool(selection)
        self.current = random.choice(pool) if pool else None
        self.revealed = False
        self.my_answer = ""  # what you wrote for the previous card is discarded
        self.show(selection)

    def on_filter(self):
        self.save_settings()
        self.next_card()

    def set_all(self, variables, value):
        for var in variables.values():
            var.set(value)
        self.on_filter()

    def typing(self, event):
        """True while you are writing your answer: letter keys and Space go into the text box."""
        return event.widget is self.atext and not self.revealed

    def reveal(self):
        if self.current is None or self.revealed:
            return
        self.my_answer = self.atext.get("1.0", "end-1c").strip()
        self.revealed = True
        self.render_answer()
        self.update_buttons()
        self.root.focus_set()  # K / M now mark the card
        self.status.configure(text="Compare, then mark it →")

    def reveal_from_box(self, _event=None):
        self.reveal()
        return "break"  # no newline in the text box

    def mark(self, result):
        if self.current is None:
            return
        if not self.revealed:
            self.status.configure(text="Show the answer first")
            return
        self.progress.record(self.current.id, result)
        self.session_done[self.var_mode.get()].add(self.current.id)
        self.status.configure(text=f"{self.current.id}: {'✓ knew it' if result == 'knew' else '✗ missed'}")
        self.next_card()

    def skip(self):
        if self.current is None:
            return
        self.session_skipped.add(self.current.id)
        self.status.configure(text=f"Skipped {self.current.id}")
        self.next_card()

    def reset(self):
        selection = self.selection()
        if not selection:
            return
        ids = [c.id for c in selection if c.id in self.progress.cards]
        if not ids:
            messagebox.showinfo("Reset progress", "No progress is stored for the selected cards.", parent=self.root)
            return
        if messagebox.askyesno("Reset progress",
                               f"Forget the progress (seen / ✓ / ✗) of the {len(ids)} answered cards in the "
                               f"current selection?\n\nCards outside the selection are not affected.",
                               parent=self.root):
            self.progress.forget(ids)
            for done in self.session_done.values():
                done -= set(ids)
            self.session_skipped -= set(ids)
            self.status.configure(text=f"Progress reset for {len(ids)} cards")
            self.next_card()

    # -- drawing -------------------------------------------------------------

    def show(self, selection):
        self.update_progress(selection)
        self.update_buttons()
        card = self.current
        self.qview.clear()
        self.aview.clear()
        if card is None:
            self.badge.configure(text="", bg=self.root.cget("background"))
            self.opt_badge.pack_forget()
            self.where.configure(text="")
            self.card_id.configure(text="")
            self.qview.render(self.empty_message(selection), scale=1.1)
            self.qview.finish()
            self.aview.finish()
            self.update_hint()
            self.fit_question()
            return
        name, tests, bg, fg = LEVELS[card.level]
        self.badge.configure(text=f"{name} · {tests}", bg=bg, fg=fg)
        if card.optional:
            self.opt_badge.pack(side="left", padx=(6, 0), after=self.badge)
        else:
            self.opt_badge.pack_forget()
        title = self.titles.get(card.lecture, "")
        self.where.configure(text=sanitize(f"{card.lecture} · {title}  —  {card.section}"))
        self.card_id.configure(text=card.id)
        self.qview.render(card.question, scale=1.18, base_block=())
        self.qview.finish()
        self.fit_question()
        if self.revealed:
            self.render_answer()
        else:
            self.start_writing()

    def start_writing(self):
        """Empty, editable answer box; the hint shows until you type."""
        self.aview.clear()
        self.atext.configure(state="normal", cursor="xterm", background=WRITE_BG)
        self.atext.edit_reset()
        self.atext.yview_moveto(0)
        self.update_hint()
        self.atext.focus_set()

    def update_hint(self):
        writing = self.current is not None and not self.revealed
        if writing and not self.atext.get("1.0", "end-1c"):
            self.hint.place(x=15, y=11)
        else:
            self.hint.place_forget()

    def render_answer(self, keep_scroll=False):
        """After "Show answer": your own text (if you wrote any) above the model answer."""
        card = self.current
        if card is None or not self.revealed:
            return  # never touch the box while you are writing
        top = self.atext.yview()[0] if keep_scroll else 0.0
        self.aview.clear()
        self.atext.configure(cursor="arrow", background=ANSWER_BG)
        self.update_hint()
        label = (self.aview.font_tag(bold=True, scale=0.85), "para", "muted")
        if self.my_answer:
            self.aview.insert("Your answer (not saved)\n", label)
            self.aview.insert(self.my_answer + "\n", (self.aview.font_tag(), "mine"))
            self.aview.insert("\n", (self.aview.font_tag(scale=0.5),))
            self.aview.insert("Model answer\n", label)
        self.aview.render(card.answer)
        if card.review:
            self.aview.insert("\n")
            self.aview.inline(card.review.replace("📖", "").strip(), ("para", "muted"), scale=0.9,
                              italic=True)
            self.aview.insert("\n")
        self.aview.finish()
        self.atext.yview_moveto(top)

    def fit_question(self):
        """Make the question box exactly as tall as its (wrapped) text."""
        self.qtext.update_idletasks()
        linespace = self.fonts.get(scale=1.18).metrics("linespace")
        try:
            pixels = self.qtext.count("1.0", "end-1c", "update", "ypixels")
            pixels = pixels[0] if isinstance(pixels, tuple) else pixels
        except tk.TclError:
            pixels = None
        lines = -(-(pixels or 3 * linespace) // linespace)  # ceiling division
        self.qtext.configure(height=max(1, min(lines, 14)))

    def empty_message(self, selection):
        if not selection:
            return "**No cards selected.**\n\nTick at least one subject and one level above."
        seen = sum(1 for c in selection if self.progress.entry(c.id).get("seen"))
        knew = sum(1 for c in selection if self.progress.entry(c.id).get("result") == "knew")
        missed = sum(1 for c in selection if self.progress.entry(c.id).get("result") == "missed")
        mode = self.var_mode.get()
        if mode == "missed":
            return ("**No missed cards left in this selection.**\n\n"
                    "Every card you marked ✗ has been reviewed in this session (or you have none). "
                    "Switch to *New cards* to continue.")
        if mode == "all":
            return (f"**You went through all {len(selection)} cards of this selection in this session.**\n\n"
                    "Restart the app or change the selection to go again.")
        return (f"**Well done: all {len(selection)} cards of this selection are answered!**\n\n"
                f"✓ {knew} known · ✗ {missed} missed · {seen} seen in total.\n\n"
                "Next steps: choose *Cards I missed (✗)* to drill the ones you missed, "
                "or press *Reset progress…* to go through this selection again.")

    def update_progress(self, selection):
        seen = sum(1 for c in selection if self.progress.entry(c.id).get("seen"))
        knew = sum(1 for c in selection if self.progress.entry(c.id).get("result") == "knew")
        missed = sum(1 for c in selection if self.progress.entry(c.id).get("result") == "missed")
        mode = self.var_mode.get()
        if mode == "new":
            left = len(selection) - seen
        elif mode == "missed":
            left = sum(1 for c in selection if self.progress.entry(c.id).get("result") == "missed"
                       and c.id not in self.session_done["missed"])
        else:
            left = sum(1 for c in selection if c.id not in self.session_done["all"])
        self.progress_label.configure(
            text=f"{len(selection)} cards selected   ·   answered {seen} (✓ {knew}   ✗ {missed})   ·   "
                 f"{left} left to show")

    def update_buttons(self):
        has_card = self.current is not None
        self.btn_show.state(["!disabled"] if has_card and not self.revealed else ["disabled"])
        self.btn_skip.state(["!disabled"] if has_card else ["disabled"])
        for btn in (self.btn_knew, self.btn_missed):
            btn.state(["!disabled"] if has_card and self.revealed else ["disabled"])

    def on_resize(self, event):
        if abs(event.width - self._width) > 40:
            self._width = event.width
            if self.current is not None and self.revealed:
                self.root.after_idle(lambda: self.render_answer(keep_scroll=True))
            if self.current is not None:
                self.root.after_idle(self.fit_question)

    def zoom(self, step):
        size = max(8, min(26, self.fonts.base + step))
        self.fonts.set_base(size)
        self.save_settings()
        self.render_answer(keep_scroll=True)
        self.fit_question()

    # -- links ---------------------------------------------------------------

    def open_link(self, url):
        m = re.match(r"^(?:[A-Z][A-Z0-9]*-SelfTest-(?:Answers|Questions)\.md)?#([a-z][a-z0-9]*-[a-z][a-z0-9]*-\d+)$", url)
        if m:
            card = self.by_id.get(m.group(1).upper())
            if card:
                self.popup(card)
            return
        if re.match(r"^https?://", url):
            webbrowser.open(url)
            return
        target, _, fragment = url.partition("#")
        path = os.path.normpath(os.path.join(self.folder, target))
        if not os.path.exists(path):
            messagebox.showinfo("Link", f"File not found:\n{path}", parent=self.root)
            return
        page = re.fullmatch(r"page=(\d+)", fragment)
        command = ["xdg-open", path]
        if page and path.lower().endswith(".pdf"):
            command = pdf_at_page(path, page.group(1)) or command
        try:
            subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            name = os.path.basename(path)
            opened = f"page {page.group(1)}" if page and command[0] != "xdg-open" else name[:28]
            self.status.configure(text=f"Opened {opened}")
        except OSError:
            messagebox.showinfo("Link", f"Open this file yourself:\n{path}", parent=self.root)

    def popup(self, card):
        win = tk.Toplevel(self.root)
        win.title(f"{card.id} — {LEVELS[card.level][0]}")
        win.geometry("820x600")
        text = tk.Text(win, wrap="word", padx=14, pady=10, relief="flat", background="#ffffff",
                       foreground="#1f1f1f", cursor="arrow", width=80)
        scroll = ttk.Scrollbar(win, orient="vertical", command=text.yview)
        text.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        text.pack(fill="both", expand=True)
        view = MarkdownView(text, self.fonts, self.open_link)
        view.clear()
        view.inline(f"**{card.id}** ({card.lecture} · {card.section})", ("para",), scale=0.95)
        view.insert("\n")
        view.inline(card.question, ("para",), scale=1.1)
        view.insert("\n\n")
        view.render(card.answer)
        view.finish()
        win.bind("<Escape>", lambda e: win.destroy())

    # -- settings ------------------------------------------------------------

    def save_settings(self):
        self.progress.settings.update({
            "lectures": [n for n, v in self.var_lecture.items() if v.get()],
            "levels": [lv for lv, v in self.var_level.items() if v.get()],
            "skip_optional": self.var_skip_opt.get(),
            "mode": self.var_mode.get(),
            "font_size": self.fonts.base,
        })
        self.progress.save()

    def quit(self):
        self.progress.settings["geometry"] = self.root.winfo_geometry()
        self.save_settings()
        self.root.destroy()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def print_summary(cards, titles, warnings):
    total = 0
    for lecture in sorted({c.lecture for c in cards}, key=lecture_key):
        mine = [c for c in cards if c.lecture == lecture]
        total += len(mine)
        per_level = " ".join(f"{LEVELS[lv][0]}={sum(c.level == lv for c in mine)}" for lv in LEVELS)
        optional = sum(c.optional for c in mine)
        print(f"{lecture:>5}  {len(mine):4d} cards   {per_level}   optional={optional}   {titles.get(lecture, '')}")
    print(f"total {total} cards")
    for warning in warnings:
        print("warning:", warning)


def tk_has_xft(root):
    """True if this Tk draws text with Xft/fontconfig (needed for Greek letters, arrows, ...).

    Anaconda's Tk is built without Xft: it only has old X11 bitmap fonts, and
    characters such as δ → ∧ come out as garbage.
    """
    try:
        return root.tk.call("::tk::pkgconfig", "get", "fontsystem") == "xft"
    except tk.TclError:
        return "DejaVu Sans" in tkfont.families(root)


def system_python():
    """A different python3 on this machine whose tkinter uses Xft, or None."""
    current = os.path.realpath(sys.executable)
    probe = ("import tkinter as t; r = t.Tk(); r.withdraw(); "
             "print(r.tk.call('::tk::pkgconfig', 'get', 'fontsystem'))")
    for candidate in ("/usr/bin/python3", "/usr/local/bin/python3", "/bin/python3"):
        if not os.path.exists(candidate) or os.path.realpath(candidate) == current:
            continue
        try:
            out = subprocess.run([candidate, "-c", probe], capture_output=True, text=True, timeout=15)
        except (OSError, subprocess.SubprocessError):
            continue
        if out.returncode == 0 and out.stdout.strip() == "xft":
            return candidate
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser(description="LoRaLearn flash cards")
    parser.add_argument("--dir", default=here, help="folder with the *-SelfTest-Questions.md / *-SelfTest-Answers.md files")
    parser.add_argument("--progress", help="progress file (default: flashcards_progress.json in --dir)")
    parser.add_argument("--check", action="store_true", help="parse the files, print a summary and exit")
    args = parser.parse_args()

    cards, titles, warnings = parse_bank(args.dir)
    if args.check:
        print_summary(cards, titles, warnings)
        return 0 if cards else 1
    if tk is None:
        print("tkinter is not available. Use Anaconda's python3, or install it with:\n"
              "    sudo apt install python3-tk", file=sys.stderr)
        return 1
    if not cards:
        print(f"No *-SelfTest-Questions.md files found in {args.dir}", file=sys.stderr)
        return 1
    for warning in warnings:
        print("warning:", warning, file=sys.stderr)
    root = tk.Tk()
    if not tk_has_xft(root):
        other = None if os.environ.get("FLASHCARDS_NO_SWITCH") else system_python()
        if other:
            root.destroy()
            print(f"note: this Python's Tk cannot draw Greek letters and arrows; restarting with {other}",
                  file=sys.stderr)
            os.environ["FLASHCARDS_NO_SWITCH"] = "1"
            os.execv(other, [other, os.path.abspath(__file__), *sys.argv[1:]])
        print("warning: this Tk has no Xft font support, so symbols such as δ → ∧ will look wrong.\n"
              "         Install the system tkinter (sudo apt install python3-tk) and run:\n"
              "         /usr/bin/python3 flashcards.py", file=sys.stderr)
    progress = Progress(args.progress or os.path.join(args.dir, "flashcards_progress.json"))
    FlashcardApp(root, cards, titles, progress, args.dir)
    root.mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
