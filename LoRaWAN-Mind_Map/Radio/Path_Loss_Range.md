# Path Loss & Theoretical Range

*RADIO · Book §2.2 · [p.19][b19] · 🎯 Core · 🧮 verified*

> **In one sentence:** Free-space loss grows with **distance²** and **frequency²**; if the whole link budget were spent in the air, LoRa's 157 dB would reach **≈ 1,946 km** — a theoretical figure; the real record is **832 km** with 25 mW.

## The formula ([p.19][b19])

$$\text{Loss (dB)} = 10\cdot\log_{10}\left(D^2\cdot F^2\cdot 1755\right)\quad D\text{ in km},\ F\text{ in MHz}$$

(= the classic free-space path loss $20\log_{10}D + 20\log_{10}F + 32.44$, since $10\log_{10}1755 = 32.44$.)

Solving for the distance, assuming the **link budget is entirely spent in the air**:

$$D = \sqrt{\dfrac{10^{\,\text{Link budget}/10}}{1755\cdot F^2}}$$

## Results at 868 MHz

| Link budget | Theoretical distance |
|---|---|
| 93 dB (book exercise) | ≈ 1.2 km |
| **157 dB** (SX1272) | **≈ 1,946 km** |
| 162 dB (SX1262 at 14 dBm) | ≈ 3,462 km |
| **170 dB** (SX1262 at 22 dBm) | **≈ 8,696 km** |

**Real record (April 2020):** **832 km** in EU868, **25 mW / 14 dBm** (maximum allowed), Thomas Telkamp and team.

## Rules of thumb from the formula
- **+6 dB of budget = ×2 distance** (loss ∝ D²) in free space.
- **Lower frequency = less loss**: 433 MHz loses 6 dB less than 868 MHz at the same distance.

## ⚠️ Traps
- These distances assume **free space** and **no margin**: real terrain, buildings and the Earth's curvature cut them drastically.
- D in **km** and F in **MHz** — mixing units breaks the constant 1755.

## 🚀 Beyond the book
- Realistic ranges: **2–5 km urban**, **10–15 km rural**; long-distance records need **line of sight** and clearance of the **Fresnel zone** (an ellipsoid around the direct path — at 868 MHz over 10 km its radius at mid-path is ≈ 29 m).
- Indoor/deep-indoor devices lose 10–30 dB more: one reason ADR keeps them at high SF.

## 🔗 Links
- ← [Link budget](./Link_Budget.md) · → [SX1262 datasheet & SF–SNR table](./Transceiver_Datasheet.md)

<!-- refs:start -->

[b19]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=19 "Book, PDF p.19"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **2 · Radio fundamentals (Ch. 2)** › Receiving a signal · sheet 6/8  
⬅️ [Link budget](Link_Budget.md) · 🗺️ [RADIO Overview](RADIO_Overview.md) · ➡️ [SX1262 features & the SF–SNR table](Transceiver_Datasheet.md)
<!-- nav:end -->
