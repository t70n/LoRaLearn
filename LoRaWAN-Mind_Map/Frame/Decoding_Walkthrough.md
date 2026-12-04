# Decoding an Uplink, Field by Field

*FRAME · Book §6.3.4–6.3.5 · [p.89–91][b89] · 🎯 Core · 🧮 MIC and decryption verified*

> **In one sentence:** From the JSON the NS receives, the Base64 PHY payload `QNMaASYABwAP1obuUHQ=` = `40D31A01260007000FD686EE5074` splits into **MHDR 40** (unconfirmed data up) · **DevAddr 26011AD3** · **FCtrl 00** · **FCnt 0007** · **FPort 0F** · **FRMPayload D6** · **MIC 86EE5074**; the NS checks the MIC with the NwkSKey, and the AS decrypts **D6 → 01** with the AppSKey.

## 1 · What the NS receives (JSON · [p.89][b89])
```json
{ "gw_id": "eui-b827ebfffeae26f6", "payload": "QNMaASYABwAP1obuUHQ=", "f_cnt": 7,
  "lora": { "spreading_factor": 7, "bandwidth": 125, "air_time": 46336000 },
  "coding_rate": "4/5", "timestamp": "2019-03-05T14:00:42.448Z",
  "rssi": -82, "snr": 9, "dev_addr": "26011AD3", "frequency": 867300000 }
```
Gateway-provided values (Figure 102): timestamp · channel **867.3 MHz** · modulation LoRa · CR **4/5** · data rate **SF7/125 kHz (DR5)** · Time on Air **46.3 ms**.

## 2 · The PHY payload (Figure 103 · [p.89–90][b89])
Base64 `QNMaASYABwAP1obuUHQ=` = hex **`40 D3 1A 01 26 00 07 00 0F D6 86 EE 50 74`** → **14 bytes**. Headers are **not** encrypted; only the frame payload is.

## 3 · Split it (Figure 91 → [p.90][b90])

| Level | Field | Hex | Meaning |
|---|---|---|---|
| PHYPayload | **MAC Header** | `40` | **Unconfirmed Data Up** |
| | **MACPayload** | `D31A01260007000FD6` | ↓ |
| | **MIC** | `86EE5074` | Message Integrity Code |
| MACPayload | **Frame Header** | `D31A0126000700` | ↓ |
| | **FPort** | `0F` | port **15** |
| | **FRMPayload** | `D6` | **encrypted** user data |
| Frame header | **DevAddr** | `D31A0126` | **26011AD3** (displayed big-endian) |
| | **FCtrl** | `00` | no ACK, no ADR, FOptsLen 0 |
| | **FCnt** | `0700` | **0007** = 7 |
| | **FOpts** | — | empty |

Check yourself with the online **LoRaWAN 1.0.x packet decoder** (Figure 104, a front-end of `lora-packet`).

## 4 · NS → AS (§6.3.5 · [p.90–91][b90])
- Keys of this transmission: **NwkSKey `E3D90AFBC36AD479552EFEA2CDA937B9`**, **AppSKey `F0BC25E9E554B9646F208E1A8E3C7B24`**.
- The **NS** decodes the frame and checks the **MIC** (NwkSKey). If correct, it passes the **encrypted** FRMPayload `D6` to the AS.
- The **AS** decrypts `D6` with the AppSKey → **`01`** (Figure 105). The AS receives the data **only if the device is registered**.

## ⚠️ Traps
- **Little-endian on air**: the bytes `D3 1A 01 26` mean DevAddr **0x26011AD3**; `07 00` means FCnt **7**.
- The NS can read **every header field** without any key; only FRMPayload is secret.
- Wireless-Logger / decoders display multi-byte fields in **big-endian** for readability.

## 🚀 Beyond the book — the crypto, reproduced
- MIC: AES-CMAC(NwkSKey, `49 00000000 00 D31A0126 07000000 00 0A` \| `40D31A01260007000FD6`) → first 4 bytes **86EE5074** ✅.
- Decryption: AES(AppSKey, `01 00000000 00 D31A0126 07000000 00 01`) ⊕ `D6` → **01** ✅.
- The same keys decrypt the PUSH_DATA capture of §6.2 (FCnt 1, `A723D9F79E`) to **"Hello"** → [SEC exercises](../Security_Activation/Self_Test/SEC_Exercises.md).
- DevAddr **26…** is in The Things Network's address block — the capture comes from TTN.

## 🔗 Links
- ← [JSON & Base64](./JSON_Base64.md) · → next subject: [LNS Overview](../Networks_Servers/LNS_Overview.md) · related: [Session keys](../Security_Activation/Session_Keys.md)

<!-- refs:start -->

[b89]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=89 "Book, PDF p.89"
[b90]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=90 "Book, PDF p.90"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **6 · The LoRa / LoRaWAN frame (Ch. 6)** › On the IP side · sheet 8/9  
⬅️ [JSON & Base64](JSON_Base64.md) · 🗺️ [FRAME Overview](FRAME_Overview.md) · ➡️ [FRAME exercises](Self_Test/FRAME_Exercises.md)
<!-- nav:end -->
