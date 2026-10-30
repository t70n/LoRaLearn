// LoRaLearn site configuration: where the Markdown lives and how subjects are presented.
// Paths are relative to index.html (the repository root on GitHub Pages).
window.LORALEARN = {
  title: "LoRaLearn",
  map: "LoRaWAN-Mind_Map/LoRaWAN_MarkMap.md",
  startHere: "LoRaWAN-Mind_Map/Start_Here.md",
  cardsReadme: "LoRaWAN-Flash_Cards/README.md",
  cardsDir: "LoRaWAN-Flash_Cards/",
  book: "Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf",
  bookTitle: "LoRa – LoRaWAN and Internet of Things for beginners (S. Montagny, Université Savoie Mont Blanc, v2 2022)",
  // One entry per subject = one mind-map branch = one flash-card deck, in the book's order.
  subjects: [
    { id: "IOT", name: "IoT & LPWAN", chapters: "Ch. 1", dir: "IoT_LPWAN",
      blurb: "IoT devices, LPWAN, free bands, FDM/TDM/spread spectrum, CDMA codes" },
    { id: "RADIO", name: "Radio fundamentals", chapters: "Ch. 2", dir: "Radio",
      blurb: "dB & dBm, RSSI, sensitivity, SNR, link budget, path loss, datasheets" },
    { id: "LORA", name: "LoRa modulation (PHY)", chapters: "Ch. 3", dir: "LoRa_PHY",
      blurb: "Chirps, Spreading Factor, bit rate, coding rate, Time on Air, duty cycle" },
    { id: "WAN", name: "LoRaWAN architecture & MAC", chapters: "Ch. 4", dir: "LoRaWAN_MAC",
      blurb: "Versions, architecture, classes A/B/C, confirmed frames, MAC commands, ADR, channels" },
    { id: "SEC", name: "Security & activation", chapters: "Ch. 4", dir: "Security_Activation",
      blurb: "NwkSKey/AppSKey, MIC, end-to-end security, ABP, OTAA join, replay attacks" },
    { id: "FRAME", name: "The LoRa/LoRaWAN frame", chapters: "Ch. 6", dir: "Frame",
      blurb: "Layers, MAC fields, payload limits, JSON, Base64, decoding a real frame" },
    { id: "LNS", name: "Networks & LoRaWAN servers", chapters: "Ch. 5, 6.2, 9", dir: "Networks_Servers",
      blurb: "Public/private/hybrid, setup steps, packet forwarders, ChirpStack" },
    { id: "APP", name: "Data export & IoT platforms", chapters: "Ch. 7, 10", dir: "Data_Export",
      blurb: "HTTP GET/POST, MQTT (QoS, topics), IoT platforms, TICK stack + Grafana" },
    { id: "DEV", name: "Designing an end-device", chapters: "Ch. 8", dir: "End_Device",
      blurb: "LoRaWAN stacks, four hardware architectures, trade-offs" },
  ],
  levels: {
    1: { name: "Beginner", tests: "core ideas" },
    2: { name: "Intermediate", tests: "reasoning" },
    3: { name: "Advanced", tests: "calculations, scenarios" },
    4: { name: "Expert", tests: "design, synthesis" },
  },
};
