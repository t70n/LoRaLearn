# SEC — Exercises (answers hidden: click ▸ to reveal)

*Part A = the book's lab and captures (Ch. 4 and §6.3.5), worked · Part B = expert exercises: every cryptographic result below was re-computed with Python `cryptography` (AES-CMAC, AES-ECB) on the book's own keys.*

---

## Part A — The book's lab and captures

**A1 — Play the hacker ([p.57][b57]).** List the five steps of the replay-attack lab and say which server setting makes it work.
<details><summary>Answer</summary>

(1) send a frame and check it on the AS · (2) copy its **PHY payload** from the gateway logs · (3) **disable the frame-counter check** (TTN "Resets Frame Counters" / ChirpStack "Frame Counter Validation") · (4) send a **plain LoRa frame** with the stolen PHY payload · (5) the payload appears again on the AS. With the counter check on, the replayed FCnt is **≤ the last one** → dropped. → [Replay attacks](../Replay_Frame_Counters.md)
</details>

**A2 — Read a Join-Request ([p.54][b54]).** `Mac (hex): 00 0000000000000000 eebf44feff434fe2 3c3a 06ed7af5`. Identify MType, JoinEUI, DevEUI, DevNonce, MIC. Why can you read them?
<details><summary>Answer</summary>

MHDR **00** = Join-Request · JoinEUI **0000000000000000** · DevEUI bytes `ee bf 44 fe ff 43 4f e2` reversed = **E24F43FFFE44BFEE** · DevNonce `3c 3a` reversed = **0x3A3C** · MIC **06ED7AF5**. The Join-Request is **authenticated but not encrypted**; fields travel **little-endian**. → [OTAA](../OTAA_Join.md)
</details>

**A3 — Who knows what after the join? ([p.53][b53])** Fill the final configuration of the device, the NS and the AS.
<details><summary>Answer</summary>

Device: **DevAddr, NwkSKey, AppSKey** · NS: **DevAddr, NwkSKey** · AS: **AppSKey** (transferred in step 5). With a Join Server, the NS never sees the AppSKey. → [OTAA](../OTAA_Join.md)
</details>

**A4 — Decrypt the frame of §6.3.5 ([p.89–91][b89]).** FRMPayload `D6`, DevAddr 26011AD3, FCnt 7, AppSKey F0BC25E9E554B9646F208E1A8E3C7B24. What does the AS find, and which server checked the MIC first?
<details><summary>Answer</summary>

The **NS** first checks the **MIC (86EE5074)** with the NwkSKey; then the AS decrypts `D6` with the AppSKey → **01** (shown in the AS, Figure 105). → [Decoding walkthrough](../../Frame/Decoding_Walkthrough.md)
</details>

---

## Part B — ⭐ Expert exercises (beyond the book)

**B1 — The encryption block.** LoRaWAN 1.0.x encrypts the payload in counter mode: $A_1$ = `01 | 00000000 | Dir | DevAddr(LE) | FCnt(32-bit LE) | 00 | 01`, $S_1$ = AES(AppSKey, $A_1$), plaintext = ciphertext ⊕ $S_1$. Build $A_1$ for the book's frame (uplink, Dir = 0).
<details><summary>Answer</summary>

$A_1$ = `01 00 00 00 00 00 | D3 1A 01 26 | 07 00 00 00 | 00 | 01`. AES-encrypting it with the AppSKey and XOR-ing the first byte with `D6` gives **01** — the value displayed by the AS. (Verified in Python.) → [Session keys](../Session_Keys.md)
</details>

**B2 — Verify the MIC.** MIC = first 4 bytes of AES-CMAC(NwkSKey, B0 | MHDR…FRMPayload) with B0 = `49 | 00000000 | Dir | DevAddr(LE) | FCnt(32-bit LE) | 00 | len(msg)`. What is len(msg) for `40D31A01260007000FD6`, and what MIC do you get with NwkSKey E3D90AFBC36AD479552EFEA2CDA937B9?
<details><summary>Answer</summary>

msg = PHY payload without the MIC = **10 bytes** → B0 ends with `00 0A`. AES-CMAC gives a MIC of **86EE5074**, exactly the one in the frame → authenticated. (Verified in Python.)
</details>

**B3 — The PUSH_DATA capture ([p.85][b85]).** The Wireshark capture carries `"data": "QNMaASYAAQAPpyPZ955+SmY/"` from the same device. Decode it with the same keys.
<details><summary>Answer</summary>

Hex `40 D31A0126 00 0100 0F A723D9F79E 7E4A663F` → Unconfirmed Data Up · DevAddr 26011AD3 · FCtrl 00 · **FCnt 1** · FPort 15 · FRMPayload 5 bytes · MIC valid ✓ → decrypted payload = ASCII **"Hello"**. → [Semtech UDP protocol](../../Networks_Servers/Semtech_UDP_Protocol.md)
</details>

**B4 — Why can't the attacker just bump FCnt?** An attacker replays the B3 frame but rewrites FCnt from 0001 to 0009 so it passes the counter check. What fails, and why can't they fix it?
<details><summary>Answer</summary>

The NS recomputes the MIC with **FCnt = 9 inside B0** → it no longer matches 7E4A663F → **dropped**. Computing a valid MIC needs the **NwkSKey**, which the attacker doesn't have. (The decrypted payload would also be garbage: FCnt is in the encryption block.) → [Replay attacks](../Replay_Frame_Counters.md)
</details>

**B5 — Session key derivation.** In 1.0.x, NwkSKey = AES-128(AppKey, `01 | JoinNonce | NetID | DevNonce | 00×7`). Why does a replayed Join-Accept or a reused DevNonce matter for security?
<details><summary>Answer</summary>

The session keys depend on **(JoinNonce, NetID, DevNonce)**: reusing a DevNonce lets an attacker replay an old Join-Request/Join-Accept pair and push the device or server back to **old session keys** (and old counters) → replay of old traffic. Hence **DevNonce must never repeat** (NVM counter since 1.0.4) and the server's **JoinNonce increments**. → [OTAA](../OTAA_Join.md)
</details>

**B6 — Design choice.** A utility deploys 50,000 meters for 15 years and may change operator. ABP or OTAA? Where must the root key live?
<details><summary>Answer</summary>

**OTAA with a Join Server**: changing operator = re-pointing the JS + re-join, no key copying; session keys renewed. Root **AppKey** in a **secure element** on the device and an **HSM/JS** on the server side. → [ABP vs OTAA](../ABP_vs_OTAA.md)
</details>

<!-- refs:start -->

[b53]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=53 "Book, PDF p.53"
[b54]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=54 "Book, PDF p.54"
[b57]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=57 "Book, PDF p.57"
[b85]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=85 "Book, PDF p.85"
[b89]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=89 "Book, PDF p.89"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **5 · Security & activation (Ch. 4)** › Practice · sheet 9/9  
⬅️ [ABP vs OTAA](../ABP_vs_OTAA.md) · 🗺️ [SEC Overview](../SEC_Overview.md) · ➡️ [FRAME Overview](../../Frame/FRAME_Overview.md)
<!-- nav:end -->
