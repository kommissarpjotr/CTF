**Transport Layer Security (TLS)** is a cryptographic protocol that provides **privacy, data integrity, and authentication** for communications over computer networks like the Internet.  It is the successor to the deprecated **Secure Sockets Layer (SSL)** protocol, with **TLS 1.3** being the current standard defined in **RFC 8446**.

Nowadays, tens of protocols have received security upgrades with the simple addition of TLS. Examples include HTTP, DNS, MQTT, and SIP, which have become HTTPS, DoT (DNS over TLS), MQTTS, and SIPS, where the appended “S” stands for Secure due to the use of SSL/TLS. In the following tasks, we will visit HTTPS, SMTPS, POP3S, and IMAPS.

TLS operates using two main layers: the **Handshake Protocol**, which authenticates parties and negotiates encryption keys, and the **Record Protocol**, which encrypts and transmits data.  It is widely used to secure **HTTPS** web browsing, **email**, **instant messaging**, and **Voice over IP (VoIP)**.  By encrypting data in transit, TLS prevents eavesdropping, tampering, and message forgery, ensuring that sensitive information like passwords and credit card details remains secure.

### TLS Handshake Protocol:

| **Step** | **Message**             | **Who**         | **What Happens**                                                                                  |
| -------- | ----------------------- | --------------- | ------------------------------------------------------------------------------------------------- |
| 1        | **ClientHello**         | Client → Server | Proposes TLS version, cipher suites, SNI (hostname), and its **key share** **(ECDHE public key)** |
| 2        | **ServerHello**         | Server → Client | Picks version & cipher, sends its own **key share** and random value                              |
| 3        | **EncryptedExtensions** | Server → Client | Negotiated parameters (e.g. ALPN) — _everything from here is encrypted_                           |
| 4        | **Certificate**         | Server → Client | Server's X.509 certificate chain **(leaf + intermediates)**                                       |
| 5        | **CertificateVerify**   | Server → Client | Server signs the handshake transcript with its private key **(proof of identity)**                |
| 6        | **Finished** (server)   | Server → Client | MAC over the transcript, confirming the server's side is complete and untampered                  |
| 7        | **Finished** (client)   | Client → Server | Client's MAC over the transcript, confirming its side                                             |
| 8        | **Application Data**    | Both            | Encrypted data flows using the derived **session keys** **(symmetric, e.g. AES-GCM)**             |

### TLS Record Protocol:
The **data protection** engine, runs continuously for the entire lifetime of the connection. It sits on top of TCP and is responsible for every byte that crosses the wire after (and during) the handshake.

**Sending:**

| **Step** | **Action**                                                |
| -------- | --------------------------------------------------------- |
| 1        | Fragment (≤ 16,384 B)                                     |
| 2        | [Compress] _(optional; removed in TLS 1.3)_               |
| 3        | Apply MAC / AEAD tag                                      |
| 4        | Encrypt                                                   |
| 5        | Prepend 5-byte header (content type \| version \| length) |
| 6        | Transmit over TCP                                         |

**Receiving:**

| **Step** | **Action**                                    |
| -------- | --------------------------------------------- |
| 1        | Receive over TCP                              |
| 2        | Strip 5-byte header                           |
| 3        | Decrypt                                       |
| 4        | Verify MAC                                    |
| 5        | [Decompress] _(optional; removed in TLS 1.3)_ |
| 6        | Reassemble                                    |
| 7        | Deliver to upper protocol                     |
### Chain of Trust

| **Level** | **Name**                  | **Signed By**                     | **Where It Lives**                              | **Role**                                                                       |
| ----- | --------------------- | ----------------------------- | ------------------------------------------- | -------------------------------------------------------------------------- |
| 1     | **Root CA**           | Itself (self-signed)          | Pre-installed in OS/browser **trust store** | Anchors all trust; private key kept offline in HSM                         |
| 2     | **Intermediate CA**   | Root CA's private key         | Sent by server during handshake             | Handles day-to-day issuance; limits blast radius if compromised            |
| 3     | **Leaf (End-Entity)** | Intermediate CA's private key | Sent by server during handshake             | Binds the server's **public key** to its **identity** (e.g. `example.com`) |

Generally speaking, getting a certificate signed requires paying an annual fee. However, [Let’s Encrypt](https://letsencrypt.org/) allows you to get your certificate signed for free.

A self-signed certificate cannot prove the server’s authenticity as no third party has confirmed it.