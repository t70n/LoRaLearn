# Hosting Your Own LNS & IP Reachability

*LNS · Book §9.1 · [p.120–123][b120] · 🎯 Core*

> **In one sentence:** To go fully private you need **your own gateways pointed at your own LNS**; the gateway must be able to **reach** the server over IP — easy unless the **server sits behind NAT** — and **Docker** lets you run the LNS on almost any host.

## Preliminaries ([p.120][b120])
- So far the book used a **hybrid** network (own gateway, someone else's LNS); Ch. 9 builds a **private** one.
- **Order your own gateway(s)** and reconfigure them to point to **your** LNS (Figure 143).
- **Check the packet forwarder**: for **ChirpStack** and **The Things Stack**, **Basics Station** is preferred; Semtech **UDP** is still available for development.

## Can the gateway reach the server? (Figures 144–147 · [p.120–122][b120])

| Gateway | LNS | Works? |
|---|---|---|
| public IP | public IP | ✅ easy |
| same private network | same private network | ✅ common network address |
| **private** (behind a router) | **public** | ✅ the router's **port translation** lets the gateway connect; once active, the server can also send data **back** |
| public (or another private network) | **private** | ❌ unless a **static port translation** is configured manually on the router |

## Where to host the LNS ([p.122][b122])
On the **gateway** itself · your **local PC** (Windows, Linux, macOS) · an **external computer** (Raspberry Pi…) · a **virtual machine** (VirtualBox, VMware…) · a **provider's server** (OVH, AWS…).

## Docker & Docker Compose (Figure 148 · [p.122–123][b122])
So many architectures → standardize the install. **Containers** isolate each service so it becomes:
- independent of the **host OS** (Linux, macOS, Windows);
- independent of the **hardware** (ARM, x86);
- independent of the **other services** on the machine.
Docker acts as an **abstraction layer**: no per-OS dependencies or libraries to manage. Install Docker and Docker Compose from docs.docker.com.

## ⚠️ Traps
- NAT works **outbound**: the side behind NAT must **initiate** the connection.
- "It works on my LAN" ≠ "it works from the field": a server on a private LAN is unreachable from gateways elsewhere.

## 🚀 Beyond the book
- With the UDP PF, the gateway's periodic **PULL_DATA** keeps the NAT mapping alive so downlinks (PULL_RESP) can come back; Basics Station keeps a **WebSocket** open for the same reason.
- Expose only what you need: UDP 1700 (or the Basics Station port) to gateways, the web UI behind HTTPS/VPN.

## 🔗 Links
- ← [Semtech UDP protocol](./Semtech_UDP_Protocol.md) · → [ChirpStack](./ChirpStack.md) · related: [Network types](./Network_Types.md)

<!-- refs:start -->

[b120]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=120 "Book, PDF p.120"
[b122]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=122 "Book, PDF p.122"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › Running your own server · sheet 7/9  
⬅️ [Semtech UDP protocol: PUSH_DATA / PUSH_ACK](Semtech_UDP_Protocol.md) · 🗺️ [LNS Overview](LNS_Overview.md) · ➡️ [ChirpStack](ChirpStack.md)
<!-- nav:end -->
