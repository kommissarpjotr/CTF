**MITRE ATT&CK** (Adversarial Tactics, Techniques, and Common Knowledge) is a globally accessible, continuously updated knowledge base of real-world adversary behavior, maintained by MITRE Corporation since 2013.  It catalogs the **tactics, techniques, and procedures (TTPs)** threat actors use post-compromise, giving defenders a common language to understand, detect, and mitigate attacks.

The framework is built on a **hierarchy of four layers**, each more granular than the last:

| **Layer**         | **What it is**                                       | **Example**                                          |
| ----------------- | ---------------------------------------------------- | ---------------------------------------------------- |
| **Tactic**        | The adversary's _goal_ (the "why")                   | Defense Evasion                                      |
| **Technique**     | A specific _method_ to achieve that goal (the "how") | Obfuscated Files or Information (`T1027`)            |
| **Sub-technique** | A granular _variant_ of a technique                  | Encoding (`T1027.001`)                               |
| **Procedure**     | A _real-world instance_ observed in the wild         | A specific APT group using Base64-encoded PowerShell |
Every technique carries a unique ID (e.g. `T1059.001`), making it machine-referenceable in detection rules, threat reports, and tools.

Tactics form the **columns** of a visual matrix; techniques (and their sub-techniques) are the **cells** beneath each column.

MITRE maintains **three primary matrices** for different environments:

| **Environment** | **Key Activities**                                                                                                                                                                                              |
| --------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Enterprise**  | Covers attacks on corporate infrastructure. Includes sub-matrices for **Windows**, **macOS**, **Linux**, **Network**, **Cloud**, **Containers**, and a **PRE** (preparatory) matrix for pre-intrusion activity. |
| **Mobile**      | Adversary behavior targeting Android and iOS.                                                                                                                                                                   |
| **ICS**         | Behavior targeting industrial control and operational technology.                                                                                                                                               |
### The 14 Enterprise Tactics (attack lifecycle)

| Tactic                  | Description                                                             | ID     |
| ----------------------- | ----------------------------------------------------------------------- | ------ |
| 1. Reconnaissance       | Gathering info about the target                                         | TA0043 |
| 2. Resource Development | Setting up infrastructure (domains, tools, accounts)                    | TA0042 |
| 3. Initial Access       | Breaking in (phishing, exploits, valid accounts)                        | TA0001 |
| 4. Execution            | Running malicious code                                                  | TA0002 |
| 5. Persistence          | Maintaining a foothold (registry keys, scheduled tasks, cloud accounts) | TA0003 |
| 6. Privilege Escalation | Gaining higher-level permissions                                        | TA0004 |
| 7. Defense Evasion      | Avoiding detection (disabling AV, obfuscation, log tampering)           | TA0005 |
| 8. Credential Access    | Stealing passwords/tokens (LSASS dumping, keylogging)                   | TA0006 |
| 9. Discovery            | Mapping the environment (network scanning, process enumeration)         | TA0007 |
| 10. Lateral Movement    | Moving across systems (RDP, SSH, SMB)                                   | TA0008 |
| 11. Collection          | Gathering data of interest                                              | TA0009 |
| 12. Command and Control | Communicating with compromised systems (C2 channels, tunneling)         | TA0011 |
| 13. Exfiltration        | Stealing data out (cloud storage, web services)                         | TA0010 |
| 14. Impact              | Disrupting or destroying systems (ransomware, data destruction)         | TA0040 |
