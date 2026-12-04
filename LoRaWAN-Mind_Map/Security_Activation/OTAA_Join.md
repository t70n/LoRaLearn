# OTAA — Over The Air Activation and the Join Procedure

*SEC · Book §4.4.2–4.4.3, §4.5.6, §5.2.3 · [p.50–55][b50] · [p.58–59][b58] · [p.78][b78] · 🎯 Core*

> **In one sentence:** In OTAA the device starts with **DevEUI, JoinEUI and a root key AppKey**; it sends a **Join-Request**, the server answers with an **AppKey-encrypted Join-Accept** (5 s or 6 s later) carrying **JoinNonce, NetID, DevAddr** and radio settings, and **both sides derive the same NwkSKey and AppSKey** — the session keys never travel over the air.

## Before and after the join (Figures 46–47 · [p.50–51][b50])

| | Device | Network Server | Application Server |
|---|---|---|---|
| **Before** | DevEUI · AppEUI/JoinEUI · AppKey | DevEUI · AppEUI/JoinEUI · AppKey | nothing |
| **After** | **DevAddr · NwkSKey · AppSKey** | **DevAddr · NwkSKey** | **AppSKey** |

- **EUI = Extended Unique Identifier**: always **unique**, **8 bytes**.
- **DevEUI** — like an Ethernet **MAC address**; often fixed in the factory firmware.
- **AppKey** — **AES-128** key that **authenticates the Join-Request**, **encrypts the Join-Accept** and **generates the session keys**; never shared.
- **AppEUI / JoinEUI** — up to 1.0.3 an **application** identifier (AppEUI); from **1.0.4** a **Join Server** identifier (JoinEUI). Without a Join Server, use **0000000000000000** ([p.51–52][b51]).
- **DevAddr** — 32-bit identifier inside the network.

## The five steps (Figure 49 · [p.53–54][b53])

| Step | What happens |
|---|---|
| **(1) Join-Request** (device → NS) | **JoinEUI (8 B) · DevEUI (8 B) · DevNonce (2 B)** + **MIC (4 B)** computed with the **AppKey** over JoinEUI, DevEUI and DevNonce → only a **registered** device can trigger a Join-Accept. **Not encrypted**: DevEUI and JoinEUI are visible in gateway/NS logs. **DevNonce** prevents **replay**. |
| **(2) Key generation** (NS) | if the device is authenticated, the NS generates **NwkSKey** and **AppSKey** |
| **(3) Join-Accept** (NS → device) | scheduled **5 s (RX1)** or **6 s (RX2)** after the Join-Request; **encrypted with the AppKey**; **keys are not transferred**. Payload: **JoinNonce (3) · NetID (3) · DevAddr (4) · DLSettings (1) · RXDelay (1) · CFList (16, optional)** |
| **(4) Key derivation** (device) | the device computes the **same** NwkSKey and AppSKey from the Join-Accept content (**JoinNonce**…) |
| **(5) AppSKey transfer** | the AppSKey is sent to the **Application Server** |

## What the Join-Accept also configures ([p.54][b54], [p.58–59][b58])
- **DLSettings** — SF/BW (data rates) of the **RX1 and RX2** windows.
- **RXDelay** — delay between the end of the uplink and **RX1**.
- **CFList** — channels **3 to 7** on top of the mandatory 868.1/868.3/868.5 MHz (max 8 channels).
→ Only OTAA devices get them; ABP needs MAC commands or firmware ([ABP vs OTAA](./ABP_vs_OTAA.md)).

## Real captures (Actility Wireless-Logger)
- **Join-Request** (Figure 51): `Mac (hex): 00 0000000000000000 eebf44feff434fe2 3c3a 06ed7af5` → MType JoinRequest · **JoinEUI 0x0000000000000000** · **DevEUI 0xE24F43FFFE44BFEE** · **DevNonce 0x3A3C** · MIC 06ED7AF5 (fields are sent **little-endian**, i.e. byte-reversed).
- **Join-Accept** (Figure 53): 5 s later, `Requested RX1/RX2Delay: 5000`, `Mac (hex) 2073b5…` → **Encrypted Content**.

## The Join Server ([p.55][b55])
In recent revisions the join is handled by a **Join Server**, not the NS: the **AppSKey is never known by the NS** → it cannot read user data ([End-to-end security](./End_to_End_Security.md)).

## Registering an OTAA device ([p.78][b78])
- **JoinEUI**: from the manufacturer; otherwise (no Join Server) **00 00 00 00 00 00 00 00**.
- **AppKey**: from the manufacturer; otherwise **generate** one and program it.

## ⚠️ Traps
- The Join-Request is **authenticated (MIC) but not encrypted**; the Join-Accept is **encrypted**.
- Join-Accept delays are **5 s / 6 s**, not the 1 s / 2 s of data frames.
- **Session keys are derived, not transmitted.**
- A re-join creates **new session keys and resets the frame counters** on both sides.

## 🚀 Beyond the book
- MHDR **0x00** = Join-Request, **0x20** = Join-Accept. DevNonce: random before 1.0.4; an **incrementing counter kept in NVM** from 1.0.4 (the server rejects any value already used). JoinNonce also increments on the server side.
- Key derivation (1.0.x): NwkSKey = AES-128(AppKey, **0x01** \| JoinNonce \| NetID \| DevNonce \| pad₁₆) · AppSKey = AES-128(AppKey, **0x02** \| …).
- The server "encrypts" the Join-Accept with an AES **decrypt** operation so that the device only needs AES **encrypt** to read it.
- LoRaWAN 1.1 adds **Rejoin-Requests** (types 0, 1, 2) to renew keys or move to a new network without a full reset.

## 🔗 Links
- ← [ABP](./ABP.md) · → [Replay attacks & frame counters](./Replay_Frame_Counters.md) · [Channels & CFList](../LoRaWAN_MAC/Channels_Frequency_Plans.md)

<!-- refs:start -->

[b50]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=50 "Book, PDF p.50"
[b51]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=51 "Book, PDF p.51"
[b53]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=53 "Book, PDF p.53"
[b54]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=54 "Book, PDF p.54"
[b55]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=55 "Book, PDF p.55"
[b58]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=58 "Book, PDF p.58"
[b78]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=78 "Book, PDF p.78"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **5 · Security & activation (Ch. 4)** › Activation · sheet 6/9  
⬅️ [ABP](ABP.md) · 🗺️ [SEC Overview](SEC_Overview.md) · ➡️ [Replay attacks & frame counters](Replay_Frame_Counters.md)
<!-- nav:end -->
