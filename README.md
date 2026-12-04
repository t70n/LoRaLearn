# LoRaLearn

[Where to download the book](https://www.univ-smb.fr/lorawan/wp-content/uploads/2022/01/Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf)
[Also here](./Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf)

Study material for **Sylvain Montagny, "LoRa – LoRaWAN and Internet of Things for beginners"** (Université Savoie Mont Blanc, v2, July 2022): a complete **mind map**, one-idea **sheets**, **exercises** and **321 flash cards** at four levels, organized like the TDT4137 Cognitive Systems material and published as a **GitHub Pages** site.

## What's inside

| Folder / file | Content |
|---|---|
| [LoRaWAN-Mind_Map/LoRaWAN_MarkMap.md](LoRaWAN-Mind_Map/LoRaWAN_MarkMap.md) | the **mind map** (Markmap): 9 subjects → sections → sheets |
| [LoRaWAN-Mind_Map/](LoRaWAN-Mind_Map/Start_Here.md) | **92 sheets**: per subject an Overview (storyline, tables, traps), a Glossary, leaf sheets and an Exercises page; plus [Start here](LoRaWAN-Mind_Map/Start_Here.md), [Formula sheet](LoRaWAN-Mind_Map/Formula_Sheet.md), [Acronyms](LoRaWAN-Mind_Map/Acronyms.md), [What changed since 2022](LoRaWAN-Mind_Map/Updates_Since_2022.md) |
| [LoRaWAN-Flash_Cards/](LoRaWAN-Flash_Cards/README.md) | **321 questions** on concepts and understanding, usable without the book (one Questions + one Answers file per subject), levels 🟢 beginner · 🟡 intermediate · 🟠 advanced · 🔴 expert, and the desktop app `flashcards.py` |
| `index.html`, `site/` | the website: interactive mind map with a sheet panel, sheet pages, flash-card trainer, search |
| `tools/site_tools.py` | maintenance: book-page links, prev/next bars, link check, card counts |

The 9 subjects follow the book: **IOT** IoT & LPWAN (Ch. 1) · **RADIO** radio fundamentals (Ch. 2) · **LORA** LoRa modulation (Ch. 3) · **WAN** LoRaWAN architecture & MAC (Ch. 4) · **SEC** security & activation (Ch. 4) · **FRAME** the frame (Ch. 6) · **LNS** networks & LoRaWAN servers (Ch. 5, 6.2, 9) · **APP** data export & IoT platforms (Ch. 7, 10) · **DEV** end-device design (Ch. 8).

Every number of the book was re-computed (Time on Air, bit rates, distances, Base64, and the AES-CMAC MIC / AES decryption of the book's frames). "🚀 Beyond the book" boxes keep advanced readers up to date (LoRaWAN 1.0.4/1.1, Regional Parameters, Basics Station, ChirpStack v4…).

## The website (GitHub Pages)
The site is static: `index.html` fetches the Markdown files of this repository and renders them in the browser (no build step). `.nojekyll` makes GitHub Pages serve the `.md` files as they are.

**Publish it:** push the repository, then on GitHub open *Settings › Pages*, choose **Deploy from a branch**, branch **main**, folder **/ (root)**. The site appears at `https://<user>.github.io/LoRaLearn/`. GitHub Pages needs a **public** repository (or a paid plan for private ones). The book's page links point to the PDF in the repository, so keep it committed for them to work.

**Preview locally** (browsers block `fetch` on `file://`):

```bash
python3 -m http.server 8000
```

then open <http://localhost:8000>.

| Route | Page |
|---|---|
| `#/map` | mind map; click a title to read its sheet in the side panel |
| `#/doc/<file.md>` | any sheet as a page (breadcrumbs, table of contents) |
| `#/quiz?decks=RADIO,LORA&levels=3,4` | flash cards for the chosen subjects and levels; progress stays in your browser |
| `#/search?q=DevNonce` | full-text search over the sheets |

## Viewing in VS Code
Open `LoRaWAN-Mind_Map/LoRaWAN_MarkMap.md` with the **Markmap** extension, as for the Cognitive Systems map. Each subject's Overview and Glossary sit under a `### 📖 Study guide` heading: Markmap drops a list that is placed directly under a heading which also has sub-headings.

## After editing
```bash
python3 tools/site_tools.py all
```
rewrites the book-page link definitions (`[p.18][b18]` → PDF page 18), regenerates the ⬅️/➡️ navigation bar of every sheet from the mind-map order, prints the number of cards per subject and level, and reports broken links or anchors.
