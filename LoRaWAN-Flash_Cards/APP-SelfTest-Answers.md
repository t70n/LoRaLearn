# Subject 8 — Self-Test Answers: Exporting Data & IoT Platforms

*Questions: [APP-SelfTest-Questions.md](APP-SelfTest-Questions.md) · Model answers explain the reasoning; a **Trap** flags a classic misconception. Each section links to the sheets to review.*

---

## 1. The Application Side
📖 Review: [What an IoT platform does](../LoRaWAN-Mind_Map/Data_Export/IoT_Platform_Services.md) · [APP Overview](../LoRaWAN-Mind_Map/Data_Export/APP_Overview.md)

### APP-ST-01
It must be **imported** into the user's system, **stored**, **formatted** into graphs or tables, and **displayed**. Commands travel the opposite way.

### APP-ST-02
A network server is built to **run the network**, not to keep history or serve dashboards: stored data is usually short-lived, and it doesn't combine data from other sources.

### APP-ST-03
Once data has left the LoRaWAN server, it is just messages on the Internet. **HTTP and MQTT don't care** how the data got there.

---

## 2. HTTP: Pull and Push
📖 Review: [HTTP GET](../LoRaWAN-Mind_Map/Data_Export/HTTP_GET.md) · [HTTP POST](../LoRaWAN-Mind_Map/Data_Export/HTTP_POST.md)

### APP-ST-04
The **client starts** the exchange with a request; the **server waits** and replies. The roles aren't about which machine is bigger, only about who initiates.

### APP-ST-05
The application keeps asking without knowing whether anything is new, so most requests are **wasted**, and data arrives late, up to one polling period after it was sent.

### APP-ST-06
The **LoRaWAN server becomes the client** and posts each message when it arrives; your application becomes the server and just waits. Data arrives at once, and no request is wasted.

### APP-ST-07
Your application must be a **server reachable from the Internet**, available when data arrives (or messages may be lost), and it must **verify who is calling**, since anyone can find the URL.

### APP-ST-08
1,440 requests for **4 useful ones**: over **99.7 % are wasted**. With a push method, there would be just 4.

### APP-ST-09
(a) Client = **script**, server = LNS. (b) Client = **LNS**, server = your service. (c) Client = **dashboard**, server = LNS.

### APP-ST-10
The LoRaWAN server is on the Internet and acts as a client: it **can't reach a private address** behind your router. You need a publicly reachable endpoint.

### APP-ST-11
Not necessarily. 200 means the server **accepted and queued** the message. A class A device only receives after its **next uplink**, so delivery can be much later, or never if the device is out of range.

### APP-ST-12
To prove it comes from an authorized client: without one, anyone could read your data or **send commands to your devices**. Its rights should be limited, and it should only travel over HTTPS.

---

## 3. MQTT
📖 Review: [MQTT publish/subscribe](../LoRaWAN-Mind_Map/Data_Export/MQTT_Basics.md) · [MQTT with a LoRaWAN server](../LoRaWAN-Mind_Map/Data_Export/MQTT_LoRaWAN_Server.md)

### APP-ST-13
Senders **publish** to a named topic and receivers **subscribe** to it. Neither talks to the other directly: a **broker** in the middle passes each message to all the subscribers.

### APP-ST-14
It receives each published message and **forwards it to every client subscribed** to that topic, keeping publishers and subscribers independent.

### APP-ST-15
They **don't need to know each other** and don't have to be online at the same time. You can add a new consumer, such as a dashboard or an alarm, without changing anything on the publisher's side.

### APP-ST-16
The application **opens an outbound connection** to the broker, so it needs no public address, and messages flow back over that connection.

### APP-ST-17
So that the broker can tell a **silent client from a dead one**. If nothing is heard in that time, the broker considers the client disconnected.

### APP-ST-18
`House/+/Temperature`: **Bedroom and Kitchen** temperatures. `House/#`: **all four**. `House/+`: **none**, since every topic has three or more levels.

### APP-ST-19
**One per device**, in a hierarchy such as `site/device/up`. Wildcards still let a consumer take everything, while others can subscribe to a single device. A single flat topic forces every consumer to filter everything.

### APP-ST-20
Anyone can subscribe to its topics, **including wildcards**, and read or publish your messages. It offers no guarantee of availability either.

### APP-ST-21
**Server as broker**: nothing to run, you connect to it and use its topic names. **Server as client**: you need a broker of your own, but you control it, and it can gather data from **several sources**.

---

## 4. Delivery Guarantees
📖 Review: [QoS & persistent sessions](../LoRaWAN-Mind_Map/Data_Export/MQTT_QoS_Sessions.md)

### APP-ST-22
**QoS 0**: sent once, may be lost. **QoS 1**: arrives at least once, possibly several times. **QoS 2**: arrives exactly once.

### APP-ST-23
The sender repeats until it gets an acknowledgment. If the message arrived but the **acknowledgment was lost**, it sends again, so the receiver gets it twice.

### APP-ST-24
It needs a **four-way handshake** per message, which adds traffic, latency and state on the broker. Most applications can tolerate duplicates, or simply ignore them.

### APP-ST-25
(a) **QoS 0** is fine: the next reading replaces a lost one. (b) **QoS 2**, or QoS 1 with duplicate protection: it must not run twice. (c) **QoS 1** with de-duplication: losing data is not acceptable.

### APP-ST-26
**100, 200, 400**: one packet, then one acknowledgment, then a four-step handshake, per message.

### APP-ST-27
At publisher QoS 0: **none**, as messages aren't kept. At QoS 1: **all 5**, since both sides ask for a guarantee and the session persists.

### APP-ST-28
**No.** The chain is only as strong as its weakest link: QoS 2 covers the broker hop, but a frame lost on the radio **never reaches the server at all**. Gaps can be detected from the frame counter, not prevented by MQTT.

### APP-ST-29
Make processing **idempotent**: identify each uplink by **device + frame counter** and ignore any already stored. QoS 1 then gives reliable delivery at low cost.

---

## 5. Platforms
📖 Review: [IoT platforms](../LoRaWAN-Mind_Map/Data_Export/IoT_Platforms.md) · [Build your own](../LoRaWAN-Mind_Map/Data_Export/Build_IoT_Platform.md) · [APP exercises](../LoRaWAN-Mind_Map/Data_Export/Self_Test/APP_Exercises.md)

### APP-ST-30
**Import** data (HTTP endpoint or MQTT client), **store** it (a database), **visualize** it (dashboards), and **serve** it to users (a web interface).

### APP-ST-31
**Buying**: fast results, multi-protocol support and fleet management, at a recurring cost and with less freedom. **Building**: full control and no licence, but you assume development, hosting, security and maintenance.

### APP-ST-32
Sensor data is a **stream of timestamped values**: mostly appended, read over time ranges and averaged. Time-series databases are optimized for exactly that.

### APP-ST-33
For example: an **importer** (Telegraf or a Python script) subscribes to the LNS broker → a **time-series database** (InfluxDB) stores the values → a **dashboard** (Grafana) reads the database and serves graphs.

### APP-ST-34
The operator must never hold the application key, so your side has to act as the **Application Server**: your platform receives **encrypted** payloads and decrypts them itself. Any decoding on the operator's server is no longer possible.

### APP-ST-35
Walk the chain: are its frames in the **gateway log** and **server log**? If yes, the problem lies after the server (integration, broker, database). If they're absent, look at the device or radio. Do other sensors work? If they do, the platform is fine.

---

## 6. Multiple Choice
📖 Review: [APP Overview](../LoRaWAN-Mind_Map/Data_Export/APP_Overview.md)

### APP-MC-01
**Key:** A T · B T · C F · D T
- **A, B, D — True.**
- **C — False.** Data waits until the next poll.

### APP-MC-02
**Key:** A F · B T · C T · D F
- **A — False.** That is the point of decoupling.
- **B, C — True.**
- **D — False.** All traffic goes through the broker.

### APP-MC-03
**Key:** A T · B T · C F · D T
- **A, B, D — True.**
- **C — False.** MQTT doesn't protect the radio link.
