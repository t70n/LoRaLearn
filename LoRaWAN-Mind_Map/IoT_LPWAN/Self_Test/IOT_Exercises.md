# IOT — Exercises (answers hidden: click ▸ to reveal)

*Part A = the book's exercises (Ch. 1), worked · Part B = extra exercises in the same spirit · every number re-computed by a short script*

---

## Part A — The book's exercises

**A1 — Finish Table 4 (User 2, [p.14][b14]).** User 2 sends `0 1 0 1` with code `1 1 −1 −1`. Fill blocks 3 and 4 of rows 3', 5' and 6'.
<details><summary>Answer</summary>

Block 3 (bit 0): transmitted `0 0 0 0`, decoded `0 0 0 0`, message **0**. Block 4 (bit 1): transmitted `1 1 −1 −1`, decoded `1 1 1 1`, message 4/4 = **1**. Received message: **0 1 0 1** ✓. → [Spreading codes](../Spreading_Codes_CDMA.md)
</details>

**A2 — Finish Table 5 (User 3).** User 3 sends `1 1 0 0` with code `1 −1 −1 1`. Fill blocks 3 and 4.
<details><summary>Answer</summary>

Both bits are 0 → transmitted `0 0 0 0`, decoded `0 0 0 0`, message **0** and **0**. Received: **1 1 0 0** ✓.
</details>

**A3 — Finish Tables 6–7 (simultaneous transmission, [p.14–15][b14]).** Compute the summed signal for blocks 3 and 4, then decode it for the three users.
<details><summary>Answer</summary>

Σ block 3 = `1 −1 1 −1` (only User 1 sends a 1) · Σ block 4 = `1 1 −1 −1` (only User 2).
- User 1: block 3 × `1 −1 1 −1` = `1 1 1 1` → **1**; block 4 → `1 −1 −1 1` → **0** → full message **1 0 1 0** ✓
- User 2: block 3 → `1 −1 −1 1` → **0**; block 4 → `1 1 1 1` → **1** → **0 1 0 1** ✓
- User 3: block 3 → `1 1 −1 −1` → **0**; block 4 → `1 −1 1 −1` → **0** → **1 1 0 0** ✓
</details>

---

## Part B — Extra exercises

**B1 — Check orthogonality.** Show that codes `1 −1 1 −1` and `1 1 −1 −1` are orthogonal, and that a code is not orthogonal to itself.
<details><summary>Answer</summary>

Element-wise product `1 −1 −1 1`, sum **0** → orthogonal. A code times itself gives `1 1 1 1`, sum **4** = the code length → that is why dividing by 4 returns the bit.
</details>

**B2 — Same code, two users.** Users 1 and 2 both use `1 −1 1 −1` and send bit 1 and bit 0 in the same block. What does receiver 1 decode? And if both send 1?
<details><summary>Answer</summary>

Bits 1 and 0: Σ = `1 −1 1 −1` → decoded **1** (correct by luck: user 2 sent nothing). Both send 1: Σ = `2 −2 2 −2` → decoded 8/4 = **2**, not a valid bit — the two messages **cannot be separated**. Hence "two users cannot have the same code".
</details>

**B3 — Which sharing mode?** For each situation, name FDM, TDM or spread spectrum: (a) a device picks 868.3 MHz instead of 868.1 MHz; (b) a device sends one 50 ms frame every 10 minutes; (c) two devices on 868.1 MHz, one at SF7 and one at SF10, at the same instant.
<details><summary>Answer</summary>

(a) **FDM** (channel choice) · (b) **TDM** (intermittent use, no synchronization) · (c) **spread spectrum** (same time, same channel, different SF). → [Medium sharing](../Medium_Sharing.md)
</details>

**B4 — Protocol choice.** A water meter sends 10 bytes twice a day from a basement, for 10 years on a battery. A security camera streams video. Place each on the range × bandwidth × power chart and name a fitting protocol family.
<details><summary>Answer</summary>

Meter: **low bandwidth, long range, very low power → LPWAN** (LoRaWAN, Sigfox, NB-IoT). Camera: **high bandwidth**, mains power → **Wi-Fi / 4G / 5G**. The chart alone would hide the decisive criterion for the meter: **power**. → [LPWAN](../Wireless_Protocols_LPWAN.md)
</details>

**B5 — Band check.** A colleague says "our LoRaWAN devices in France can use 433 MHz since LoRa works there". Correct the statement.
<details><summary>Answer</summary>

**LoRa** (the modulation) can use 433 MHz, but the **LoRaWAN** network in Europe uses the **868 MHz** band (863–870 MHz). *(Beyond the book: an EU433 regional plan exists in the Regional Parameters, but public networks and the book use EU868.)* → [ISM bands](../ISM_Frequency_Bands.md)
</details>

<!-- refs:start -->

[b14]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=14 "Book, PDF p.14"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **1 · IoT & LPWAN (Ch. 1)** › Practice · sheet 8/8  
⬅️ [Spreading codes (CDMA): worked example](../Spreading_Codes_CDMA.md) · 🗺️ [IOT Overview](../IOT_Overview.md) · ➡️ [RADIO Overview](../../Radio/RADIO_Overview.md)
<!-- nav:end -->
