**Information Systems Security Assessment Framework (ISSAF)** is a comprehensive, peer-reviewed methodology for conducting security assessments and penetration tests, originally developed by the **Open Information Systems Security Group (OISSG)**.  It is designed to standardize security evaluation processes across various industries and technology platforms, providing detailed procedures for identifying vulnerabilities and assessing risks.

The framework is structured around three main phases:

| **Phase**                       | **Key Activities**                                                                                                                      |
| ------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Planning and Preparation** | This phase sets the engagement boundaries, establish escalation protocols and emergency contacts, identify constraints.                 |
| **2. Assessment**               | ISSAF and its core nine-step model                                                                                                      |
| **3. Reporting and Cleanup**    | Produce a detailed report with findings, risk ratings, and remediation recommendations, also clean up any changes made during the test. |
### The 9 steps of Assessment: 

| **Phase**                                    | **Key Activities**                                                                                                                                             |
| -------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Information Gathering**                 | Use both technical (OSINT, DNS, WHOIS) and non-technical (social engineering, observation) methods to collect intelligence about the target.                   |
| **2. Network Mapping**                       | Discover live hosts, perform port/service scanning, map perimeter devices (routers, firewalls), identify critical services, and fingerprint operating systems. |
| **3. Vulnerability Identification**          | Run vulnerability scanners and manual checks to find exploitable weaknesses in discovered systems.                                                             |
| **4. Penetration**                           | Exploit identified vulnerabilities to gain **unauthorized access**, bypassing security controls.  Aim for the widest possible access.                          |
| **5. Gaining Access & Privilege Escalation** | Escalate from initial foothold to **administrator/root** level on compromised systems.                                                                         |
| **6. Enumerating Further**                   | Use the elevated access to gather additional information about internal processes, move laterally, and identify further exploitation paths.                    |
| **7. Compromise Remote Users/Sites**         | Exploit trust relationships, VPNs, and remote communication channels to compromise other users or remote sites.                                                |
| **8. Maintaining Access**                    | Establish persistent access through backdoors, rootkits, and covert channels to hide the attacker's presence.                                                  |
| **9. Covering the Tracks**                   | Remove logs, modify timestamps, and clean up artifacts to avoid detection.                                                                                     |
