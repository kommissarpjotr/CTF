**Transmission Control Protocol (TCP)** is a core internet protocol that ensures **reliable, ordered, and error-checked delivery** of data streams between applications on different devices. It operates at the **transport layer** (look [[ISO OSI]] and [[TCP_IP]] and is a fundamental component of the [[TCP_IP]] suite.

A TCP connection is established using what’s called a three-way handshake. Two flags are used: SYN (Synchronise) and ACK (Acknowledgment). The packets are sent as follows:

1. **SYN Packet**: The client initiates the connection by sending a SYN packet to the server. This packet contains the client’s randomly chosen initial sequence number.
2. **SYN-ACK Packet**: The server responds to the SYN packet with a SYN-ACK packet, which adds the initial sequence number randomly chosen by the server.
3. **ACK Packet**: The three-way handshake is completed as the client sends an ACK packet to acknowledge the reception of the SYN-ACK packet.