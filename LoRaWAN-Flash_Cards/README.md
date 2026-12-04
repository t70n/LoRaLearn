# LoRaWAN — Self-Test Questions (9 subjects × 4 levels)

One pair of files per subject, with questions and answers kept separate so you can test yourself first. **321 questions** (291 short-answer + 30 multiple-choice) on **concepts and understanding**. Each question stands on its own: the data you need is in the question, and you don't need the book to answer. The [mind-map sheets](../LoRaWAN-Mind_Map/Start_Here.md) cover everything they ask about.

| # | Subject | Questions | Answers | Cards (🟢/🟡/🟠/🔴) |
|---|---|---|---|---|
| 1 | IoT, LPWAN & medium sharing | [IOT-SelfTest-Questions.md](IOT-SelfTest-Questions.md) | [IOT-SelfTest-Answers.md](IOT-SelfTest-Answers.md) | 29 (9/10/8/2) |
| 2 | Radio fundamentals | [RADIO-SelfTest-Questions.md](RADIO-SelfTest-Questions.md) | [RADIO-SelfTest-Answers.md](RADIO-SelfTest-Answers.md) | 31 (7/12/9/3) |
| 3 | LoRa modulation (PHY) | [LORA-SelfTest-Questions.md](LORA-SelfTest-Questions.md) | [LORA-SelfTest-Answers.md](LORA-SelfTest-Answers.md) | 42 (8/18/12/4) |
| 4 | LoRaWAN architecture & MAC | [WAN-SelfTest-Questions.md](WAN-SelfTest-Questions.md) | [WAN-SelfTest-Answers.md](WAN-SelfTest-Answers.md) | 52 (10/25/10/7) |
| 5 | Security & activation | [SEC-SelfTest-Questions.md](SEC-SelfTest-Questions.md) | [SEC-SelfTest-Answers.md](SEC-SelfTest-Answers.md) | 40 (9/18/8/5) |
| 6 | The LoRa/LoRaWAN frame | [FRAME-SelfTest-Questions.md](FRAME-SelfTest-Questions.md) | [FRAME-SelfTest-Answers.md](FRAME-SelfTest-Answers.md) | 31 (7/12/8/4) |
| 7 | Networks, gateways & LoRaWAN servers (LNS) | [LNS-SelfTest-Questions.md](LNS-SelfTest-Questions.md) | [LNS-SelfTest-Answers.md](LNS-SelfTest-Answers.md) | 35 (7/13/10/5) |
| 8 | Exporting data & IoT platforms | [APP-SelfTest-Questions.md](APP-SelfTest-Questions.md) | [APP-SelfTest-Answers.md](APP-SelfTest-Answers.md) | 38 (8/16/10/4) |
| 9 | Designing an end-device | [DEV-SelfTest-Questions.md](DEV-SelfTest-Questions.md) | [DEV-SelfTest-Answers.md](DEV-SelfTest-Answers.md) | 23 (6/8/6/3) |
| | **Total** | | | **321 (71/132/81/37)** |

## Levels

| Level | Badge | What it tests | For whom |
|---|---|---|---|
| Beginner | 🟢 | **core ideas** — what it is and why it exists | first pass through the subject |
| Intermediate | 🟡 | **reasoning** — why it works this way, X vs Y | consolidating |
| Advanced | 🟠 | **calculations and scenarios** — computing, decoding, diagnosing | practitioners |
| Expert | 🔴 | **design and synthesis** — trade-offs and how the pieces interact | advanced users |

## How each set is built
- **Short-answer questions** are grouped in themed sections; each is answerable in **one to three sentences**. Their IDs read `RADIO-ST-07` = Radio deck, self-test question 7.
- **Scenario questions** (🟠) put several notions to work: choosing a class, a network type or an architecture, diagnosing a counter problem, decoding a capture.
- **Multiple-choice questions** close each deck (`RADIO-MC-02`): mark **every** option A–D True or False; the answer gives the key and a justification per option.
- **Answers** are short model answers. Each section starts with a **📖 Review** line linking to the matching mind-map sheets.
- **Every number was re-computed** by script: Time on Air, bit rates, distances, link budgets, Base64 and the AES-CMAC MIC / AES decryption of real frames.

## Two ways to practise
**1. Online:** the [flash-card page on my blogfolio](https://t70n.github.io/blogfolio/toolbox/loralearn/LoRaWAN-Flash_Cards/) opens with a trainer. Pick subjects and levels; progress is kept in your browser.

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
- **Links:** blue links in an answer open the mind-map sheet or another answer.
- `python3 flashcards.py --check` only checks the files and prints the number of cards per subject and level.

## How to use it (suggested)
1. Read the subject's **Overview** in the [mind map](../LoRaWAN-Mind_Map/LoRaWAN_MarkMap.md) first.
2. Answer **out loud or on paper** before opening the answer.
3. Mark each question ✔ / ✘, then redo the ✘ ones (*Cards I missed*).
4. Move up one level when a subject's level is above ~80 % ✔.

## Notes on scope
- Unless a question says otherwise, it assumes **LoRaWAN 1.0.x** in the **EU868** region.
- **LNS** = LoRaWAN Network Server. "LoRaWAN server" means the Network Server and Application Server together.
