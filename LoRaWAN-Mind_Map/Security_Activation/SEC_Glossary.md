# SEC Glossary — security & activation

*Every term of Book §4.2.3–4.2.9, §4.4–4.5, compact.*

## 1 · Keys and protection — [§4.2.3–4.2.9 p.40–45][b40]
- **AES-128** — the symmetric block cipher used for all LoRaWAN keys (128-bit keys).
- **NwkSKey (Network Session Key)** — key shared by the device and the **NS**; used for **authentication** (the MIC).
- **AppSKey (Application Session Key)** — key shared by the device and the **AS**; used to **encrypt/decrypt** user data.
- **Symmetric encryption** — the same key encrypts (device) and decrypts (AS).
- **MIC (Message Integrity Code)** — 4-byte field computed from the (encrypted) frame and the NwkSKey; recomputed by the NS — equal values ⇒ frame **authenticated**.
- **Authentication** — proof that the frame comes from a device that holds the key and was not modified.
- **Confidentiality** — gateways and NS cannot read the user data.
- **Encrypt-then-MIC** — the frame is encrypted with AppSKey, then authenticated with NwkSKey; the server decrypts **only if authentication succeeds**.
- **End-to-end security** — data encrypted on the device and decrypted only on the **user's side**; lost when NS and AS run in the **same infrastructure**.
- **Join Server (JS)** — server that runs the join and holds the root key; the NS then never learns the AppSKey.

## 2 · Activation — [§4.4 p.49–55][b49]
- **Activation** — giving **DevAddr, NwkSKey, AppSKey** to both the device and the LoRaWAN server.
- **ABP (Activation By Personalization)** — DevAddr and session keys **stored statically** in device and server.
- **OTAA (Over The Air Activation)** — DevAddr and session keys **generated during a Join procedure**.
- **EUI (Extended Unique Identifier)** — always unique, **8 bytes**.
- **DevEUI** — unique device identifier, like an Ethernet MAC address; sometimes fixed at the factory.
- **AppEUI / JoinEUI** — ≤ 1.0.3: application identifier (AppEUI); ≥ 1.0.4: **Join Server identifier** (JoinEUI); `0000000000000000` when no JS is used.
- **AppKey** — AES-128 **root key**: authenticates the Join-Request, encrypts the Join-Accept, generates the session keys; must stay secret.
- **DevAddr** — **32-bit** device address within a LoRaWAN network.
- **Join-Request** — uplink with **JoinEUI (8) · DevEUI (8) · DevNonce (2)** + MIC (4); **not encrypted**.
- **DevNonce** — value that prevents Join-Request replays (random in older versions; stored in NVM since 1.0.4).
- **Join-Accept** — downlink with **JoinNonce (3) · NetID (3) · DevAddr (4) · DLSettings (1) · RXDelay (1) · CFList (16, optional)**; **encrypted with the AppKey**; sent at **5 s (RX1) or 6 s (RX2)**.
- **JoinNonce** — server value used by the device to compute the session keys.
- **NetID** — network identifier.
- **DLSettings** — SF/BW (data rates) for RX1 and RX2. **RXDelay** — delay before RX1. **CFList** — extra channels 3–7.

## 3 · Replay protection and comparison — [§4.5 p.55–59][b55]
- **Replay attack** — recording encrypted frames and transmitting them again later to trigger the same action.
- **Frame counter (FCnt)** — incremented for each frame; the server accepts an uplink only if FCnt is **strictly greater** than the last valid one; otherwise **silent drop**.
- **Downlink frame counter** — incremented by the server; the device accepts a downlink only if the counter is **≥** its own.
- **Reset Frame Counters / Frame Counter Validation** — server options (TTN / ChirpStack) that disable the check — **security risk**.
- **Non-volatile memory (NVM)** — where FCnt (and DevNonce) must be saved across resets (mandatory in recent versions).
- **Secured memory** — where the stored keys must live (session keys in ABP, AppKey in OTAA).
- **Brute force attack** — easier against keys used forever (ABP).
- **Network change** — ABP: copy every DevAddr and session key to the new provider (insecure); OTAA: tell the JS the new NS and re-join.

<!-- refs:start -->

[b40]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=40 "Book, PDF p.40"
[b49]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=49 "Book, PDF p.49"
[b55]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=55 "Book, PDF p.55"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **5 · Security & activation (Ch. 4)** › 📖 Study guide · sheet 2/9  
⬅️ [SEC Overview](SEC_Overview.md) · ➡️ [NwkSKey & AppSKey: authenticate, encrypt](Session_Keys.md)
<!-- nav:end -->
