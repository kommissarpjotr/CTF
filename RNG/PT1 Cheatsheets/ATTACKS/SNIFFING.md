**Sniffing attack** refers to using a network packet capture tool to collect information about the target. When a protocol communicates in cleartext, the data exchanged can be captured by a third party to analyse. A simple network packet capture can reveal information such as the content of private messages and login credentials if the data is not encrypted in transit.

**Significant threat:**

- **Internal corporate networks** where traffic between systems may not be encrypted
- **Legacy systems** that still use cleartext protocols (older mail servers, embedded devices, industrial control systems)
- **Misconfigured services** where TLS is available but not enforced
- **IoT devices** that often use unencrypted protocols for communication
- **Wireless networks** where attackers within range can capture traffic
- **After a successful MITM attack** that downgrades or strips encryption

### Packet Capture Tools
A sniffing attack can be conducted using an Ethernet (802.3) network card, provided that the user has proper permissions (root permissions on Linux and administrator privileges on Windows).

1. **Tcpdump** is a free, open-source command-line interface (CLI) program that has been ported to work on many operating systems. It is lightweight and available on most Linux systems by default.
2. **Wireshark** is a free open-source graphical user interface (GUI) program available for several operating systems, including Linux, macOS, and Windows. It provides powerful filtering, protocol dissection, and visualisation capabilities.
3. **Tshark** is a CLI alternative to Wireshark that uses the same dissection engine. It is useful for scripting and automation.

### Mitigation
The primary mitigation is adding an encryption layer on top of the network protocol. **Transport Layer Security (TLS)** has been added to HTTP, FTP, SMTP, POP3, IMAP, and many others. For remote access, Telnet has been replaced by the secure alternative Secure Shell (SSH).

Additional mitigations include:

- **Network segmentation** limits which systems can see each other's traffic by dividing the network into isolated zones.
- **Encrypted VLANs and tunnels** protect sensitive traffic even on internal networks.
- **802.1X port-based authentication** requires devices to authenticate before gaining network access, preventing unauthorised devices from connecting and sniffing traffic.
- **Zero trust architecture** is a security model that treats all network traffic as potentially hostile, encrypting all communications regardless of whether they originate inside or outside the network perimeter.
- **Monitoring for ARP spoofing** and other traffic redirection techniques helps detect sniffing attempts in progress.

Modern best practice assumes the network is hostile, even internal networks. This means encrypting all traffic, not just traffic that crosses the internet.