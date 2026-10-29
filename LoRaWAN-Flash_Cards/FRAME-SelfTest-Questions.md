# Subject 6 — Self-Test Questions: The LoRa / LoRaWAN Frame

*Answers: [FRAME-SelfTest-Answers.md](FRAME-SelfTest-Answers.md) · Levels: 🟢 beginner (recall) · 🟡 intermediate (distinctions) · 🟠 advanced (application, decoding) · 🔴 expert (synthesis, beyond the book) · IDs: FRAME-ST-07 = Frame deck, question 7*

> **Scope.** Book Ch. 6: §6.1 (protocol layers) and §6.3 (IP frame analysis: JSON, Base64, decoding). The gateway–server protocol (§6.2) is in the LNS deck. 🔴 ⭐ = beyond the book.

---

## 1. Protocol Layers

**FRAME-ST-01** 🟢 Name the three LoRaWAN protocol layers and what each one adds. [→ A](FRAME-SelfTest-Answers.md#frame-st-01)

**FRAME-ST-02** 🟡 How many bytes does the MAC layer add around N bytes of user data when FOpts is empty? Detail them. [→ A](FRAME-SelfTest-Answers.md#frame-st-02)

---

## 2. Application Layer

**FRAME-ST-03** 🟢 How is the application payload formatted, and how is it protected? [→ A](FRAME-SelfTest-Answers.md#frame-st-03)

**FRAME-ST-04** 🟢 Name the four standard application services with their default ports. [→ A](FRAME-SelfTest-Answers.md#frame-st-04)

**FRAME-ST-05** 🟡 What do these four services enable together, and why is multicast useful for it? [→ A](FRAME-SelfTest-Answers.md#frame-st-05)

---

## 3. MAC Layer

**FRAME-ST-06** 🟢 List the MAC-layer fields in order, with their sizes. [→ A](FRAME-SelfTest-Answers.md#frame-st-06)

**FRAME-ST-07** 🟢 What does the MAC header indicate, and what does FCtrl carry? [→ A](FRAME-SelfTest-Answers.md#frame-st-07)

**FRAME-ST-08** 🟢 Which field carries MAC commands, and how large can it be? [→ A](FRAME-SelfTest-Answers.md#frame-st-08)

**FRAME-ST-09** 🟢 Give the maximum payload sizes per data rate in EU868. [→ A](FRAME-SelfTest-Answers.md#frame-st-09)

**FRAME-ST-10** 🟡 What is the difference between the maximum FRMPayload size N and the maximum MAC payload size M, and what are the values of each? [→ A](FRAME-SelfTest-Answers.md#frame-st-10)

---

## 4. PHY Layer

**FRAME-ST-11** 🟢 Why is the LoRa PHY layer "very light", and what does it contain? [→ A](FRAME-SelfTest-Answers.md#frame-st-11)

**FRAME-ST-12** 🟢 How long is the preamble, and what does the explicit header contain? [→ A](FRAME-SelfTest-Answers.md#frame-st-12)

**FRAME-ST-13** 🟡 What is the difference between the PHY CRC and the MIC? [→ A](FRAME-SelfTest-Answers.md#frame-st-13)

---

## 5. JSON and Base64

**FRAME-ST-14** 🟢 What does the gateway extract from a received LoRa frame, and in which format does it send it to the server? [→ A](FRAME-SelfTest-Answers.md#frame-st-14)

**FRAME-ST-15** 🟢 Name the four JSON value types with one example each. [→ A](FRAME-SelfTest-Answers.md#frame-st-15)

**FRAME-ST-16** 🟡 Compare binary, hexadecimal, Base64 and base-256 for representing binary data. Why is Base64 used? [→ A](FRAME-SelfTest-Answers.md#frame-st-16)

**FRAME-ST-17** 🟠 Encode 0x4869 in Base64, step by step. [→ A](FRAME-SelfTest-Answers.md#frame-st-17)

**FRAME-ST-18** 🟠 Encode the ASCII text "AA" in Base64. [→ A](FRAME-SelfTest-Answers.md#frame-st-18)

**FRAME-ST-19** 🟡 What is the role of "=" in Base64, and how many characters are needed for a 14-byte PHY payload? [→ A](FRAME-SelfTest-Answers.md#frame-st-19)

---

## 6. Decoding an Uplink

**FRAME-ST-20** 🟢 For the book's uplink, which radio values does the gateway report to the Network Server? [→ A](FRAME-SelfTest-Answers.md#frame-st-20)

**FRAME-ST-21** 🟠 Split the PHY payload `40D31A01260007000FD686EE5074` into MHDR, MACPayload and MIC, then the MACPayload into frame header, FPort and FRMPayload. [→ A](FRAME-SelfTest-Answers.md#frame-st-21)

**FRAME-ST-22** 🟠 In that frame, decode DevAddr, FCtrl and FCnt. Why is DevAddr `D31A0126` on air but displayed as 26011AD3? [→ A](FRAME-SelfTest-Answers.md#frame-st-22)

**FRAME-ST-23** 🟡 Which fields of an uplink can anyone read, and which part is secret? [→ A](FRAME-SelfTest-Answers.md#frame-st-23)

**FRAME-ST-24** 🟠 What does the AS find when it decrypts the FRMPayload `D6`, and which server checked the MIC before? [→ A](FRAME-SelfTest-Answers.md#frame-st-24)

**FRAME-ST-25** 🔴 ⭐ Give the bit layout of the MHDR and decode 0x40, 0x80, 0x60 and 0xA0. [→ A](FRAME-SelfTest-Answers.md#frame-st-25)

**FRAME-ST-26** 🔴 ⭐ Give the bit layout of the uplink FCtrl and decode 0xA0 and 0x83. [→ A](FRAME-SelfTest-Answers.md#frame-st-26)

**FRAME-ST-27** 🔴 ⭐ What are FPort 0 and FPort 224 reserved for, and which range is free for applications? [→ A](FRAME-SelfTest-Answers.md#frame-st-27)

**FRAME-ST-28** 🔴 ⭐ Decode the FOpts bytes `03 51 FF 00 01`. [→ A](FRAME-SelfTest-Answers.md#frame-st-28)

**FRAME-ST-29** 🔴 ⭐ Name two PHY-level differences between LoRaWAN uplinks and downlinks. [→ A](FRAME-SelfTest-Answers.md#frame-st-29)

---

## 7. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**FRAME-MC-01** 🟡 Which statements about the MAC frame are true?
- **A)** FCnt takes 2 bytes in the frame header.
- **B)** The MIC is 4 bytes.
- **C)** FOpts is always present.
- **D)** FPort is 1 byte. [→ A](FRAME-SelfTest-Answers.md#frame-mc-01)

**FRAME-MC-02** 🟡 Which statements about Base64 are true?
- **A)** Each character encodes 6 bits.
- **B)** It uses only printable ASCII characters.
- **C)** It is 8 times more compact than binary.
- **D)** "=" marks a missing 6-bit block. [→ A](FRAME-SelfTest-Answers.md#frame-mc-02)

**FRAME-MC-03** 🟠 About the PHY payload `40D31A01260007000FD686EE5074`:
- **A)** It is a confirmed data up.
- **B)** Its FCnt is 7.
- **C)** Its FPort is 15.
- **D)** Its payload can be read without the AppSKey. [→ A](FRAME-SelfTest-Answers.md#frame-mc-03)
