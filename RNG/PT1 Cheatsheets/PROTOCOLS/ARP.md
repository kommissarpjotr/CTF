**Address Resolution Protocol (ARP)** is a fundamental networking protocol that maps an [[IP ADDRESSES]] address to a physical [[MAC ADDRESSES]] address within a [[LAN]].  It operates at the **data-link layer** (look [[ISO OSI]] and [[TCP_IP]]) to enable devices to communicate by resolving logical [[IP ADDRESSES]] into the physical hardware addresses required for frame transmission.

**How it works:** 
A device broadcasts an ARP request asking "who has this IP address?" The device with that IP replies with its [[MAC ADDRESSES]]. The result is stored in an **ARP cache** (table) for future lookups, reducing repeated broadcasts.

**Key points:**
- Works only within the same broadcast domain ([[LAN]])
- Used with IPv4; IPv6 uses NDP (Neighbor Discovery Protocol) instead
- Vulnerable to **ARP spoofing** attacks since it has no built-in authentication
- Variants include Proxy ARP, Gratuitous ARP, Reverse ARP, and Inverse ARP