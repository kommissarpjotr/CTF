**Internet Protocol (IP)** is the network-layer protocol in the [[TCP_IP]] suite responsible for **addressing** and **routing** data packets across networks so they reach their correct destination.

**How it works:**
- Data is broken into small units called **packets** (datagrams), each with [[HEADERS]] containing the source and destination [[IP ADDRESSES]], plus a **payload** with the actual data. 
- Each packet travels independently across routers, which read the destination address and forward it to the next hop, packets can take different routes to the same destination.
- IP is **connectionless** and **best-effort**: it doesn't guarantee delivery, ordering, or integrity.  That's handled by transport-layer protocols like [[TCP]] (reliable, ordered) or [[UDP]] (fast, no guarantees).

**Two versions in use:**

| **Version** | **Address size** | **Example format**  |
| ----------- | ---------------- | ------------------- |
| **IPv4**    | 32-bit           | `192.168.1.1`       |
| **IPv6**    | 128-bit          | `2001:0db8:85a3::8` |
