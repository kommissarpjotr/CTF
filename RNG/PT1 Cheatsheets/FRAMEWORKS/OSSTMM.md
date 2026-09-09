**Open Source Security Testing Methodology Manual (OSSTMM)**  is a peer-reviewed, open-source framework for conducting scientific security audits and penetration tests, maintained by the **Institute for Security and Open Methodologies (ISECOM)**.
OSSTMM organizes testing around five **security channels**, reflecting its philosophy that security is not just a network problem:

- **Human Security (HUMSEC)**: Social engineering and human-factor vulnerabilities.
- **Physical Security (PHYSSEC)**: Physical access controls, from badge readers to tailgating.
- **Wireless Communications (SPECSEC)**: Wi-Fi, Bluetooth, RFID, and other electromagnetic signals.
- **Telecommunications (COMSEC)**: Phone systems, VoIP, fax, and modem infrastructure.
- **Data Networks (DATASEC)**: Network services, firewalls, and application-layer protocols.

At the heart of OSSTMM's quantitative approach are **Risk Assessment Values (RAVs)**. A RAV measures the balance between the total attack surface (exposure) and the controls protecting it. A positive RAV indicates residual risk; a RAV near zero suggests controls are well-matched to exposure. This numeric output means that two testers assessing the same target should arrive at comparable results, much as two engineers measuring the same beam should calculate similar stress tolerances.

### OSSTMM testing cycle phases.
| **Phase**              | **Purpose**                                                                                                                |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **1. Induction**       | Examine the environment and how it may have affected the target (e.g., external factors, context)                          |
| **2. Interaction**     | Read emanations from the target pulse, signals, observable behavior (passive/semi-active observation)                      |
| **3. Inquest/Inquiry** | Probe deeper privilege escalation, verification of measured exposure can be turned into unauthorized access                |
| **4. Intervention**    | Change and stress operating conditions active penetration, quarantine verification, survivability testing, and remediation |

OSSTMM prescribes the **Security Test Audit Report (STAR)** format for deliverables, enforcing consistency and enabling cross-team comparability.
