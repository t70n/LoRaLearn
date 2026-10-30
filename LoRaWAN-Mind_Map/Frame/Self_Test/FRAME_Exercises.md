# FRAME — Exercises (answers hidden: click ▸ to reveal)

*Part A = core exercises · Part B = decoding drills · every value re-computed with Python (`base64`, AES)*

---

## Part A — Core exercises

**A1 — Base64 by hand.** Encode the ASCII text "AA" (0x41 0x41) in Base64, step by step.
<details><summary>Answer</summary>

"AA" = `0x41 0x41` = `01000001 01000001` → 6-bit groups `010000 · 010100 · 0001`**`00`** (two zeros added) → 16 **Q** · 20 **U** · 4 **E** → 3 blocks, one missing → **"QUE="**. → [JSON & Base64](../JSON_Base64.md)
</details>

**A2 — Decode an uplink.** Convert `QNMaASYABwAP1obuUHQ=` to hexadecimal and split it into all its fields.
<details><summary>Answer</summary>

Hex `40D31A01260007000FD686EE5074` (14 bytes) → MHDR **40** (unconfirmed data up) · DevAddr **26011AD3** · FCtrl **00** · FCnt **0007** · FOpts — · FPort **0F** · FRMPayload **D6** · MIC **86EE5074**. → [Decoding walkthrough](../Decoding_Walkthrough.md)
</details>

**A3 — Who reads what.** In the frame above, which fields can anyone read without a key, which key checks the MIC, and who can decrypt the payload `D6`?
<details><summary>Answer</summary>

All **headers** (MHDR, DevAddr, FCtrl, FCnt, FPort) are readable by anyone. The **NS** checks the **MIC** with the **NwkSKey**. Only the **AS** decrypts `D6`, with the **AppSKey**.
</details>

---

## Part B — Decoding drills

**B1 — Base64 by hand.** Encode `0x01` and the ASCII text "HELLO".
<details><summary>Answer</summary>

`0x01` = `000000 01`**`0000`** → **A Q** + "==" → **"AQ=="** · "HELLO" (`48 45 4C 4C 4F`) → **"SEVMTE8="**.
</details>

**B2 — Size of the frame.** A device sends 10 bytes of user data with 3 bytes of FOpts. What are the sizes of the FRMPayload (N), the MACPayload (M) and the PHY payload (P)?
<details><summary>Answer</summary>

N = **10** · M = 4 + 1 + 2 + 3 + 1 + 10 = **21** · P = 1 + 21 + 4 = **26** bytes (13 + 10 + 3).
</details>

**B3 — MHDR values.** What message types are MHDR `0x80`, `0x60`, `0x00`, `0x20`?
<details><summary>Answer</summary>

`0x80` **Confirmed Data Up** · `0x60` **Unconfirmed Data Down** · `0x00` **Join-Request** · `0x20` **Join-Accept** (MType = the 3 high bits). → [MAC layer](../MAC_Layer_Fields.md)
</details>

**B4 — FCtrl bits.** An uplink has FCtrl `0xA0`; a downlink has FCtrl `0x30`. Decode them.
<details><summary>Answer</summary>

Uplink `1010 0000` → **ADR = 1**, ADRACKReq 0, **ACK = 1**, FOptsLen 0. Downlink `0011 0000` → ADR 0, **ACK = 1**, **FPending = 1**, FOptsLen 0.
</details>

**B5 — A MAC command in FOpts.** A downlink's FOpts is `03 51 FF 00 01`. Decode it.
<details><summary>Answer</summary>

CID **0x03 LinkADRReq** · DataRate_TXPower `0x51` → **DR5**, **TXPower 1** · ChMask `FF 00` (little-endian) = **0x00FF** → channels 0–7 · Redundancy `0x01` → ChMaskCntl 0, **NbTrans 1**. The device answers `03 07` (LinkADRAns, all three acks). → [ADR](../../LoRaWAN_MAC/Data_Rates_ADR.md)
</details>

**B6 — Payload budget.** At DR2 you need to send 48 bytes of data plus a 5-byte MAC answer in FOpts. Does it fit?
<details><summary>Answer</summary>

DR2 max **N = 51** with no FOpts (M = 59). With 5 bytes of FOpts, M = 7 + 5 + 1 + 48 = **61 > 59** → **no**: send the MAC answer in another frame, cut the data, or move to DR3.
</details>

<!-- nav:start -->

---
📍 **6 · The LoRa / LoRaWAN frame (Ch. 6)** › Practice · sheet 9/9  
⬅️ [Decoding an uplink, field by field](../Decoding_Walkthrough.md) · 🗺️ [FRAME Overview](../FRAME_Overview.md) · ➡️ [LNS Overview](../../Networks_Servers/LNS_Overview.md)
<!-- nav:end -->
