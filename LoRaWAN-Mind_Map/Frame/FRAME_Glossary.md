# FRAME Glossary — the LoRa / LoRaWAN frame

*Every term of Book §6.1 and §6.3, compact. Gateway ↔ server terms (§6.2) → [LNS Glossary](../Networks_Servers/LNS_Glossary.md).*

## 1 · Layers — [§6.1 p.79–80][b79]
- **LoRa PHY** — physical layer: the modulation that moves data from one point to another.
- **LoRa MAC** — the LoRaWAN layer: device authentication, data encryption, acknowledgment, network administration.
- **Application layer** — the (encrypted) user data, plus optional standard services.
- **Encapsulation** — each layer wraps the one above when the frame is sent.

## 2 · Application layer — [§6.1.1 p.80][b80]
- **User data / Frame Payload** — free format, any size up to the frame limit; **encrypted with the AppSKey**.
- **Codec** — encoder/decoder for a payload format (the LoRa Alliance works on publishing formats and codecs).
- **Remote multicast setup** — sends frames to a **group** of devices; **port 200**.
- **Fragmented data block transport** — sends a large data block in **fragments**; **port 201**.
- **Clock synchronisation** — synchronizes the device's RTC to the network GPS clock (second accuracy); **port 202**.
- **Firmware management** — manages the firmware version; **port 203**.
- **FUOTA** — Firmware Update Over The Air: uses all four packages.

## 3 · MAC layer — [§6.1.2 p.80–81][b80]
- **MAC Header (MHDR, 1 byte)** — message type: Join-Request, Join-Accept, data up/down, confirmed/unconfirmed.
- **DevAddr (4 bytes)** — device address.
- **FCtrl (Frame Control, 1 byte)** — ADR, acknowledgment bits, length of FOpts.
- **FCnt (Frame Counter, 2 bytes)** — frame counter (replay protection).
- **FOpts (Frame Options, 0–15 bytes)** — carries MAC commands.
- **Frame header (FHDR)** — DevAddr + FCtrl + FCnt + FOpts.
- **FPort (1 byte)** — application port.
- **FRMPayload (N bytes)** — the encrypted user data.
- **MAC Payload (M bytes)** — FHDR + FPort + FRMPayload.
- **MIC (4 bytes)** — Message Integrity Code; lets the NS authenticate the message.
- **Maximum payload** — 51 bytes (DR0–DR2), 115 (DR3), 242 (DR4–DR6) in EU868.

## 4 · PHY layer — [§6.1.3 p.81–82][b81]
- **Preamble** — 8 + 4.25 = **12.25 symbols**.
- **Explicit header** — default mode; optional PHY header (**20 bits** incl. its CRC) sent at **CR 4/8**: payload size, coding rate of the rest, CRC presence.
- **PHY payload (P bytes)** — the whole LoRa MAC frame.
- **CRC (2 bytes)** — detects errors in the LoRa frame.

## 5 · IP side — [§6.3 p.86–91][b86]
- **JSON** — text format of **name/value pairs** inside braces `{ }`; value types: **string, number, object, boolean**.
- **Binary (base 2)** — 1 char per bit; 50 bytes = 400 characters.
- **Hexadecimal (base 16)** — 4 bits per char (0–9, A–F); 4 × more compact than binary.
- **Base64** — 6 bits per char, 64 **printable** ASCII characters (A–Z, a–z, 0–9, +, /), padding "="; 6 × more compact than binary; used for the PHY payload.
- **Base 256 (ASCII)** — 8 bits per char, but many characters are **non-printable** → unusable for binary data.
- **LoRaWAN packet decoder** — online tool (front-end of the `lora-packet` library) that decodes a Base64/hex frame and, with the keys, checks the MIC and decrypts.

<!-- refs:start -->

[b79]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=79 "Book, PDF p.79"
[b80]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=80 "Book, PDF p.80"
[b81]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=81 "Book, PDF p.81"
[b86]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=86 "Book, PDF p.86"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **6 · The LoRa / LoRaWAN frame (Ch. 6)** › 📖 Study guide · sheet 2/9  
⬅️ [FRAME Overview](FRAME_Overview.md) · ➡️ [Protocol layers & encapsulation](Protocol_Layers.md)
<!-- nav:end -->
