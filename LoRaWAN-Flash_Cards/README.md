# LoRaWAN — Self-Test Questions (9 subjects × 4 levels)

One pair of files per subject, with questions and answers kept separate so you can test yourself first. **316 questions** (286 short-answer + 30 multiple-choice), built from **Sylvain Montagny, "LoRa – LoRaWAN and Internet of Things for beginners"** (v2, July 2022) — [the book (PDF)](../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf).

| # | Subject | Book | Questions | Answers | Cards (🟢/🟡/🟠/🔴) |
|---|---|---|---|---|---|
| 1 | IoT, LPWAN & medium sharing | Ch. 1 | [IOT-SelfTest-Questions.md](IOT-SelfTest-Questions.md) | [IOT-SelfTest-Answers.md](IOT-SelfTest-Answers.md) | 29 (12/11/4/2) |
| 2 | Radio fundamentals | Ch. 2 | [RADIO-SelfTest-Questions.md](RADIO-SelfTest-Questions.md) | [RADIO-SelfTest-Answers.md](RADIO-SelfTest-Answers.md) | 30 (11/9/7/3) |
| 3 | LoRa modulation (PHY) | Ch. 3 | [LORA-SelfTest-Questions.md](LORA-SelfTest-Questions.md) | [LORA-SelfTest-Answers.md](LORA-SelfTest-Answers.md) | 38 (14/10/10/4) |
| 4 | LoRaWAN architecture & MAC | Ch. 4 | [WAN-SelfTest-Questions.md](WAN-SelfTest-Questions.md) | [WAN-SelfTest-Answers.md](WAN-SelfTest-Answers.md) | 47 (18/17/8/4) |
| 5 | Security & activation | Ch. 4 | [SEC-SelfTest-Questions.md](SEC-SelfTest-Questions.md) | [SEC-SelfTest-Answers.md](SEC-SelfTest-Answers.md) | 42 (15/16/6/5) |
| 6 | The LoRa/LoRaWAN frame | Ch. 6 | [FRAME-SelfTest-Questions.md](FRAME-SelfTest-Questions.md) | [FRAME-SelfTest-Answers.md](FRAME-SelfTest-Answers.md) | 32 (12/9/6/5) |
| 7 | Networks, gateways & LoRaWAN servers (LNS) | Ch. 5, 6.2, 9 | [LNS-SelfTest-Questions.md](LNS-SelfTest-Questions.md) | [LNS-SelfTest-Answers.md](LNS-SelfTest-Answers.md) | 36 (16/11/6/3) |
| 8 | Exporting data & IoT platforms | Ch. 7, 10 | [APP-SelfTest-Questions.md](APP-SelfTest-Questions.md) | [APP-SelfTest-Answers.md](APP-SelfTest-Answers.md) | 35 (17/8/7/3) |
| 9 | Designing an end-device | Ch. 8 | [DEV-SelfTest-Questions.md](DEV-SelfTest-Questions.md) | [DEV-SelfTest-Answers.md](DEV-SelfTest-Answers.md) | 27 (12/8/4/3) |
| | **Total** | | | | **316 (127/99/58/32)** |

## Levels
| Level | Badge | What it tests | For whom |
|---|---|---|---|
| Beginner | 🟢 | **recall** — definitions, values, names | first pass through the book |
| Intermediate | 🟡 | **distinctions** — X vs Y, why, when | consolidating |
| Advanced | 🟠 | **application** — calculations, decoding frames, scenarios | practitioners |
| Expert | 🔴 | **synthesis & beyond the book** (⭐) — spec details, current tools, design choices | advanced users who want to stay up to date |

## How each set is built
- **Short-answer questions** follow the book's order, in themed sections; each is answerable in **one to three sentences**. Their IDs read `RADIO-ST-07` = Radio deck, self-test question 7.
- **Scenario questions** (🟠) put several notions to work: choosing a class, a network type or an architecture, diagnosing a counter problem, decoding a capture.
- **⭐ Expert questions** go beyond the book: LoRaWAN 1.0.4/1.1 details, Regional Parameters, Basics Station, ChirpStack v4, MQTT 5… Their answers carry no book link.
- **Multiple-choice questions** close each deck (`RADIO-MC-02`): mark **every** option A–D True or False; the answer gives the key and a justification per option.
- **Answers** are model answers with a **Trap** where useful. Every claim links to the **book page** it comes from (`p.N` = PDF page, which is the printed page + 1). Each section starts with a **📖 Review** line linking to the matching mind-map sheets.
- **Every number was re-computed** by script: Time on Air, bit rates, distances, Base64, and the AES-CMAC MIC / AES decryption of the book's frames.

## Two ways to practise
**1. On the website (GitHub Pages):** open the **Flash cards** tab of the site (`index.html` at the repository root). Pick subjects and levels; progress is kept in your browser.

**2. Desktop app** — [flashcards.py](flashcards.py), the same app as the TDT4137 course, adapted to these decks. Start it from this folder:

```bash
python3 flashcards.py
```

- **Deck:** tick the subjects and the levels you want: **Beginner** 🟢, **Intermediate** 🟡, **Advanced** 🟠, **Expert** 🔴.
- **No repeats:** a card you have answered (**✓ I knew it** or **✗ I missed it**) is not shown again; **Skip for now** keeps it in the deck.
- **Show:** *New cards* (default) · *Cards I missed (✗)* · *All cards*.
- **Progress** is saved in `flashcards_progress.json` in this folder; **Reset progress…** forgets it for the current selection only.
- **Write your answer first** in the box under the question; it stays on screen above the model answer after **Show answer**.
- **Keys:** `Ctrl+Enter` show answer · then `K` I knew it · `M` I missed it · `Ctrl+S` skip · `Ctrl +` / `Ctrl -` text size · `Ctrl Q` quit.
- **Links:** blue links in an answer open the mind-map sheet, another answer, or the book PDF at the cited page.
- `python3 flashcards.py --check` only checks the files and prints the number of cards per subject and level.

## How to use it (suggested)
1. Read the subject's **Overview** in the [mind map](../LoRaWAN-Mind_Map/LoRaWAN_MarkMap.md) first.
2. Answer **out loud or on paper** before opening the answer.
3. Mark each question ✔ / ✘, then redo the ✘ ones (*Cards I missed*).
4. Move up one level when a subject's level is above ~80 % ✔.

## Notes on scope
- The book follows **LoRaWAN 1.0.x** in the **EU868** region; so do the questions, unless marked ⭐.
- The book calls the Network Server + Application Server the "**LoRaWAN server**"; the subject on networks and servers uses the common acronym **LNS**.
