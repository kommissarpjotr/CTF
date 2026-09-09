Simple Mail Transfer Protocol (SMTP) defines how a mail client talks with a mail server and how a mail server talks with another. The SMTP server listens on [[TCP]] port 25 by default. 
Commands used by your mail client when it transfers an email to an SMTP server:

- `HELO` or `EHLO` initiates an SMTP session
- `MAIL FROM` specifies the sender’s email address
- `RCPT TO` specifies the recipient’s email address
- `DATA` indicates that the client will begin sending the content of the email message
- `.` is sent on a line by itself to indicate the end of the email message

### Email Delivery Components

Email delivery over the Internet requires the following components:

1. **Mail User Agent (MUA)**: The email client (e.g., Thunderbird, Outlook, a webmail interface).
2. **Mail Submission Agent (MSA)**: Receives mail from the MUA, checks for errors, and forwards it.
3. **Mail Transfer Agent (MTA)**: Routes and delivers mail between servers.
4. **Mail Delivery Agent (MDA)**: Stores the email in the recipient's mailbox for retrieval.

### SMTP Ports and Encryption
The original SMTP uses cleartext, where all commands are sent without encryption. However, modern email infrastructure uses several ports with different security models:

- Port 25 is the traditional SMTP port used for server-to-server communication (MTA to MTA). It is often blocked by ISPs for residential connections to prevent spam. On port 25, encryption is optional and negotiated via STARTTLS.
- Port 587 is the submission port, used by email clients (MUA) to submit messages to their mail server (MSA). This is the recommended port for sending email and typically requires authentication. [[TLS]] encryption is negotiated via the STARTTLS command.
- Port 465 was originally designated for SMTPS (SMTP over implicit TLS), then deprecated, and has since been reinstated. On this port, TLS encryption begins immediately upon connection.