# Subject 5 — Self-Test Questions: Security & Activation

*Answers: [SEC-SelfTest-Answers.md](SEC-SelfTest-Answers.md) · Levels: 🟢 beginner (recall) · 🟡 intermediate (distinctions) · 🟠 advanced (application, decoding) · 🔴 expert (synthesis, beyond the book) · IDs: SEC-ST-07 = Security deck, question 7*

> **Scope.** Book Ch. 4: §4.2.3–4.2.9 (keys, MIC, end-to-end security), §4.4 (ABP, OTAA, Join), §4.5 (pros and cons, replay attacks). LoRaWAN 1.0.x unless stated. 🔴 ⭐ = beyond the book.

---

## 1. Session Keys and the MIC

**SEC-ST-01** 🟢 What are the two session keys of LoRaWAN 1.0.x, their size, and their roles? [→ A](SEC-SelfTest-Answers.md#sec-st-01)

**SEC-ST-02** 🟡 The Network Server "authenticates" each frame. Does it decrypt it? [→ A](SEC-SelfTest-Answers.md#sec-st-02)

**SEC-ST-03** 🟢 What is the MIC, how big is it, and how is it checked? [→ A](SEC-SelfTest-Answers.md#sec-st-03)

**SEC-ST-04** 🟡 In which order are encryption and authentication applied on the device, and in which order does the server undo them? [→ A](SEC-SelfTest-Answers.md#sec-st-04)

**SEC-ST-05** 🟢 Why is the AppSKey encryption called symmetric? [→ A](SEC-SelfTest-Answers.md#sec-st-05)

---

## 2. End-to-End Security

**SEC-ST-06** 🟢 Define end-to-end security. [→ A](SEC-SelfTest-Answers.md#sec-st-06)

**SEC-ST-07** 🟡 You see your sensor's payload `01 02 03 04 05` in clear in your LoRaWAN server's console. What does it tell you? [→ A](SEC-SelfTest-Answers.md#sec-st-07)

**SEC-ST-08** 🟡 Give two ways to obtain end-to-end security. [→ A](SEC-SelfTest-Answers.md#sec-st-08)

**SEC-ST-21** 🟢 What does a Join Server change for security? [→ A](SEC-SelfTest-Answers.md#sec-st-21)

---

## 3. ABP

**SEC-ST-09** 🟢 Which three elements must the device and the server share to communicate, and which two methods provide them? [→ A](SEC-SelfTest-Answers.md#sec-st-09)

**SEC-ST-10** 🟢 How does ABP work? [→ A](SEC-SelfTest-Answers.md#sec-st-10)

**SEC-ST-11** 🟡 Why is the DevEUI still entered when registering an ABP device? [→ A](SEC-SelfTest-Answers.md#sec-st-11)

---

## 4. OTAA and the Join Procedure

**SEC-ST-12** 🟢 Which three parameters does an OTAA device need before the join? [→ A](SEC-SelfTest-Answers.md#sec-st-12)

**SEC-ST-13** 🟢 What size are all EUIs, and what is the DevEUI comparable to? [→ A](SEC-SelfTest-Answers.md#sec-st-13)

**SEC-ST-14** 🟢 What are the three roles of the AppKey? [→ A](SEC-SelfTest-Answers.md#sec-st-14)

**SEC-ST-15** 🟡 AppEUI vs JoinEUI: what changed, and which value do you use when there is no Join Server? [→ A](SEC-SelfTest-Answers.md#sec-st-15)

**SEC-ST-16** 🟢 List the content of the Join-Request. Is it encrypted? [→ A](SEC-SelfTest-Answers.md#sec-st-16)

**SEC-ST-17** 🟢 List the fields of the Join-Accept with their sizes. [→ A](SEC-SelfTest-Answers.md#sec-st-17)

**SEC-ST-18** 🟡 Are the session keys sent in the Join-Accept? How does the device obtain them? [→ A](SEC-SelfTest-Answers.md#sec-st-18)

**SEC-ST-19** 🟢 When is the Join-Accept sent after the Join-Request? [→ A](SEC-SelfTest-Answers.md#sec-st-19)

**SEC-ST-20** 🟡 After the join, which identifiers and keys do the device, the Network Server and the Application Server hold? [→ A](SEC-SelfTest-Answers.md#sec-st-20)

**SEC-ST-30** 🟠 Decode the captured Join-Request `00 0000000000000000 eebf44feff434fe2 3c3a 06ed7af5`. [→ A](SEC-SelfTest-Answers.md#sec-st-30)

---

## 5. Replay Attacks and Frame Counters

**SEC-ST-22** 🟢 What is a replay attack, and why does it work even though frames are encrypted? [→ A](SEC-SelfTest-Answers.md#sec-st-22)

**SEC-ST-23** 🟡 State the uplink frame-counter rule. Why can't an attacker simply increase the counter of a recorded frame? [→ A](SEC-SelfTest-Answers.md#sec-st-23)

**SEC-ST-24** 🟡 Why do frame counters cause trouble during development, and what are the three fixes? [→ A](SEC-SelfTest-Answers.md#sec-st-24)

**SEC-ST-25** 🟢 Which value protects the Join-Request against replay, and what does LoRaWAN 1.0.4 require for it? [→ A](SEC-SelfTest-Answers.md#sec-st-25)

**SEC-ST-26** 🟠 List the five steps of the book's replay-attack lab. [→ A](SEC-SelfTest-Answers.md#sec-st-26)

---

## 6. ABP vs OTAA

**SEC-ST-27** 🟡 What is the weak point of ABP and of OTAA, and where must those keys be stored? [→ A](SEC-SelfTest-Answers.md#sec-st-27)

**SEC-ST-28** 🟡 Why is changing network operator risky with ABP and easy with OTAA? [→ A](SEC-SelfTest-Answers.md#sec-st-28)

**SEC-ST-29** 🟡 Which three parameters can an OTAA device receive that an ABP device cannot, and how does ABP get them? [→ A](SEC-SelfTest-Answers.md#sec-st-29)

**SEC-ST-31** 🔴 ⭐ How is the MIC of a data frame computed in LoRaWAN 1.0.x? [→ A](SEC-SelfTest-Answers.md#sec-st-31)

**SEC-ST-32** 🔴 ⭐ How is the FRMPayload encrypted, and which key is used when FPort = 0? [→ A](SEC-SelfTest-Answers.md#sec-st-32)

**SEC-ST-33** 🔴 ⭐ Give the 1.0.x session-key derivation, and explain why a DevNonce must never repeat. [→ A](SEC-SelfTest-Answers.md#sec-st-33)

**SEC-ST-34** 🔴 ⭐ Name the root keys and the session keys of LoRaWAN 1.1. [→ A](SEC-SelfTest-Answers.md#sec-st-34)

**SEC-ST-35** 🔴 ⭐ Only 16 bits of FCnt travel in the frame. How can replay protection and the MIC still rely on a 32-bit counter? [→ A](SEC-SelfTest-Answers.md#sec-st-35)

---

## 7. Scenarios

**SEC-ST-36** 🟠 Your Application Server shows the same command twice, a few minutes apart, with the same frame counter. What happened, and which server setting made it possible? [→ A](SEC-SelfTest-Answers.md#sec-st-36)

**SEC-ST-37** 🟠 An ABP prototype works until you press its reset button; from then on the server ignores its frames. Diagnose, and give the production-grade fix. [→ A](SEC-SelfTest-Answers.md#sec-st-37)

**SEC-ST-38** 🟠 A utility deploys 50,000 meters for 15 years and may change network operator. ABP or OTAA? Where must the root key live? [→ A](SEC-SelfTest-Answers.md#sec-st-38)

---

## 8. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**SEC-MC-01** 🟡 Which statements about the Join procedure are true?
- **A)** The Join-Request is encrypted with the AppKey.
- **B)** The Join-Accept is encrypted with the AppKey.
- **C)** The Join-Accept carries the NwkSKey.
- **D)** The Join-Request carries the DevNonce. [→ A](SEC-SelfTest-Answers.md#sec-mc-01)

**SEC-MC-02** 🟡 Which statements about keys are true?
- **A)** The NS uses the NwkSKey to verify the MIC.
- **B)** The gateway can read the user payload.
- **C)** The payload is decrypted only after a valid MIC.
- **D)** The AppSKey is shared by the device and the AS. [→ A](SEC-SelfTest-Answers.md#sec-mc-02)

**SEC-MC-03** 🟠 Which statements about frame counters are true?
- **A)** The server accepts an uplink whose FCnt equals the last valid one.
- **B)** An OTAA join resets the counters on both sides.
- **C)** Disabling the frame-counter check opens a replay vulnerability.
- **D)** Saving FCnt in non-volatile memory is mandatory in the most recent specification. [→ A](SEC-SelfTest-Answers.md#sec-mc-03)

**SEC-MC-04** 🟡 According to Table 14 (ABP vs OTAA):
- **A)** ABP is rated "secure" and OTAA "very secure".
- **B)** Adding channels in ABP is managed by a MAC command.
- **C)** A network change with OTAA is supported with a Join Server.
- **D)** OTAA devices store their session keys permanently. [→ A](SEC-SelfTest-Answers.md#sec-mc-04)
