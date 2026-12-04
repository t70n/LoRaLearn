# Subject 5 — Self-Test Questions: Security & Activation

*Answers: [SEC-SelfTest-Answers.md](SEC-SelfTest-Answers.md) · Levels: 🟢 beginner (core ideas) · 🟡 intermediate (reasoning) · 🟠 advanced (calculations and scenarios) · 🔴 expert (design and synthesis) · IDs: SEC-ST-07 = short-answer question 7, SEC-MC-02 = multiple choice 2*

> **Scope.** What LoRaWAN protects against and how: authentication, encryption, end-to-end security, device activation and replay protection. LoRaWAN 1.0.x unless stated. Every question stands on its own: all the data you need is in the question. Answer in your own words before opening the answer.

---

## 1. Authenticating and Encrypting

**SEC-ST-01** 🟢 What is the difference between authenticating a message and encrypting it? [→ A](SEC-SelfTest-Answers.md#sec-st-01)

**SEC-ST-02** 🟢 Why does LoRaWAN use two different session keys rather than one? [→ A](SEC-SelfTest-Answers.md#sec-st-02)

**SEC-ST-03** 🟡 Is an encrypted frame automatically safe from tampering? Why does LoRaWAN add an integrity code? [→ A](SEC-SelfTest-Answers.md#sec-st-03)

**SEC-ST-04** 🟡 The sender encrypts first and computes the MIC second; the receiver checks the MIC first and decrypts second. Why that order? [→ A](SEC-SelfTest-Answers.md#sec-st-04)

**SEC-ST-05** 🟡 How can the receiver check a MIC if the key itself is never transmitted? [→ A](SEC-SelfTest-Answers.md#sec-st-05)

**SEC-ST-06** 🟡 The MIC is only 4 bytes. Why is that acceptable, and how does the network limit guessing? [→ A](SEC-SelfTest-Answers.md#sec-st-06)

**SEC-ST-07** 🟢 The gateway and the Network Server both handle your frame. What can each one learn from it? [→ A](SEC-SelfTest-Answers.md#sec-st-07)

---

## 2. End-to-End Security

**SEC-ST-08** 🟢 What does end-to-end security mean? [→ A](SEC-SelfTest-Answers.md#sec-st-08)

**SEC-ST-09** 🟡 Your payload appears in clear in your network provider's console. What does it tell you, and why might it matter? [→ A](SEC-SelfTest-Answers.md#sec-st-09)

**SEC-ST-10** 🟡 How can you get end-to-end security when someone else runs your network? [→ A](SEC-SelfTest-Answers.md#sec-st-10)

**SEC-ST-11** 🟠 Your payload is encrypted over the air, and the link from the server to your platform uses HTTPS. A colleague concludes that it is "end-to-end encrypted". Are they right? [→ A](SEC-SelfTest-Answers.md#sec-st-11)

---

## 3. Activating a Device

**SEC-ST-12** 🟢 What must a device and the network share before they can exchange secure frames? [→ A](SEC-SelfTest-Answers.md#sec-st-12)

**SEC-ST-13** 🟢 Describe the two ways of activating a device, in one sentence each. [→ A](SEC-SelfTest-Answers.md#sec-st-13)

**SEC-ST-14** 🟡 In OTAA, session keys are never sent over the air. How can both sides end up with the same keys? [→ A](SEC-SelfTest-Answers.md#sec-st-14)

**SEC-ST-15** 🟡 Why is the Join-Request sent in clear while the Join-Accept is encrypted? [→ A](SEC-SelfTest-Answers.md#sec-st-15)

**SEC-ST-16** 🟢 Why does a join need a value that changes each time? [→ A](SEC-SelfTest-Answers.md#sec-st-16)

**SEC-ST-17** 🟡 What besides keys does a device receive in the join exchange, and why is that useful? [→ A](SEC-SelfTest-Answers.md#sec-st-17)

**SEC-ST-18** 🟡 A deployment doesn't use a Join Server. Why can its join identifier then be left as zeros? [→ A](SEC-SelfTest-Answers.md#sec-st-18)

**SEC-ST-19** 🟠 A captured Join-Request reads, after the message type: `0000000000000000` `eebf44feff434fe2` `3c3a` `06ed7af5`, i.e. join identifier, device identifier, nonce, integrity code. Multi-byte fields travel with the least significant byte first. Write the device identifier and nonce as humans read them. Why can you read them at all? [→ A](SEC-SelfTest-Answers.md#sec-st-19)

**SEC-ST-20** 🟠 After a successful join, which of these holds what: the device, the Network Server, the Application Server? (address, network key, application key) [→ A](SEC-SelfTest-Answers.md#sec-st-20)

---

## 4. Replay Attacks and Counters

**SEC-ST-21** 🟢 What is a replay attack, and why does it work even if the attacker can't read the frame? [→ A](SEC-SelfTest-Answers.md#sec-st-21)

**SEC-ST-22** 🟡 How does a frame counter stop replay attacks? Why can't the attacker just change the counter? [→ A](SEC-SelfTest-Answers.md#sec-st-22)

**SEC-ST-23** 🟡 Every time a developer resets a prototype using ABP, the server ignores its frames. Why? Why is disabling the counter check a bad fix? [→ A](SEC-SelfTest-Answers.md#sec-st-23)

**SEC-ST-24** 🟡 Why does OTAA avoid the counter-reset problem? [→ A](SEC-SelfTest-Answers.md#sec-st-24)

**SEC-ST-25** 🟠 A device's last valid uplink counter on the server is 41. Which of these uplinks are accepted: 41, 40, 42, or 45 (with a valid MIC)? Why isn't a jump to 45 a problem? [→ A](SEC-SelfTest-Answers.md#sec-st-25)

**SEC-ST-26** 🟠 Your Application Server executed the same command twice, minutes apart, with the same counter. What happened, and which setting made it possible? [→ A](SEC-SelfTest-Answers.md#sec-st-26)

**SEC-ST-27** 🟠 An ABP device works until it reboots, then the server silently drops it. Give the proper production fix. [→ A](SEC-SelfTest-Answers.md#sec-st-27)

---

## 5. Choosing an Activation Method

**SEC-ST-28** 🟢 Why is ABP popular for first experiments, and why is OTAA preferred for real deployments? [→ A](SEC-SelfTest-Answers.md#sec-st-28)

**SEC-ST-29** 🟡 In each activation method, which secret would an attacker most want to extract from a device? Why is it worse in one case? [→ A](SEC-SelfTest-Answers.md#sec-st-29)

**SEC-ST-30** 🟡 What makes moving devices to a new network operator painful with ABP and manageable with OTAA? [→ A](SEC-SelfTest-Answers.md#sec-st-30)

**SEC-ST-31** 🟠 A utility deploys 50,000 meters for 15 years and may change operator. Which activation method and key storage do you recommend? [→ A](SEC-SelfTest-Answers.md#sec-st-31)

**SEC-ST-32** 🔴 How is a MIC computed in LoRaWAN 1.0.x, and why does it include the direction and the full counter? [→ A](SEC-SelfTest-Answers.md#sec-st-32)

**SEC-ST-33** 🔴 The payload cipher XORs data with a keystream built from address, counter and direction. Why would reusing a counter with the same key be dangerous? [→ A](SEC-SelfTest-Answers.md#sec-st-33)

**SEC-ST-34** 🔴 Session keys in 1.0.x are derived as AES(root key, tag \| JoinNonce \| NetID \| DevNonce). Why must the DevNonce never repeat? [→ A](SEC-SelfTest-Answers.md#sec-st-34)

**SEC-ST-35** 🔴 Only the low 16 bits of the frame counter travel in the frame. How can protection still rely on a 32-bit counter? [→ A](SEC-SelfTest-Answers.md#sec-st-35)

**SEC-ST-36** 🔴 LoRaWAN 1.1 splits the keys further, with separate root keys for network and application, and several network session keys. What problem does that solve? [→ A](SEC-SelfTest-Answers.md#sec-st-36)

---

## 6. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**SEC-MC-01** 🟡 Which statements about the join exchange are true?
- **A)** Session keys are sent in the Join-Accept.
- **B)** Anyone listening can read the device identifier in a Join-Request.
- **C)** Only a device holding the root key can produce a valid Join-Request.
- **D)** Each join creates new session keys. [→ A](SEC-SelfTest-Answers.md#sec-mc-01)

**SEC-MC-02** 🟡 Which statements about the session keys are true?
- **A)** The Network Server needs the network key to check frames.
- **B)** A gateway can read the application payload.
- **C)** A frame failing its integrity check is never decrypted.
- **D)** The Application Server is the one that decrypts user data. [→ A](SEC-SelfTest-Answers.md#sec-mc-02)

**SEC-MC-03** 🟠 Which statements about frame counters are true?
- **A)** An uplink with the same counter as the previous one is accepted.
- **B)** A jump of several counter values is accepted if the MIC is valid.
- **C)** Turning off counter validation makes replay attacks possible.
- **D)** A counter that survives reboots keeps protection in place on ABP devices. [→ A](SEC-SelfTest-Answers.md#sec-mc-03)

**SEC-MC-04** 🟡 Which statements comparing ABP and OTAA are true?
- **A)** ABP is unencrypted.
- **B)** OTAA devices can receive their channel list from the network.
- **C)** With OTAA, a device needs a working downlink to activate.
- **D)** ABP session keys remain the same for the device's whole life. [→ A](SEC-SelfTest-Answers.md#sec-mc-04)
