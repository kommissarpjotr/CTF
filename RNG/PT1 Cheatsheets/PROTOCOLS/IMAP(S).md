 Internet Message Access Protocol (IMAP) allows synchronizing read, moved, and deleted messages. IMAP is quite convenient when you check your email via multiple clients. Unlike [[POP3(S)]], which tends to minimize server storage as email is downloaded and deleted from the remote server, IMAP tends to use more storage as email is kept on the server and synchronized across the email clients.
 IMAP server listens on [[TCP]] port `143`
 The IMAP protocol commands are more complicated than the [[POP3(S)]] protocol commands. We list a few examples below:

- `LOGIN <username> <password>` authenticates the user
- `LIST "" "*"` lists all mailbox folders
- `EXAMINE <folder>` opens a folder for read-only access
- `SELECT <mailbox>` selects the mailbox folder to work with
- `FETCH <mail_number> <data_item_name>` Example `fetch 3 body[]` to fetch message number 3, header and body.
- `MOVE <sequence_set> <mailbox>` moves the specified messages to another mailbox
- `COPY <sequence_set> <data_item_name>` copies the specified messages to another mailbox
- `LOGOUT` logs out

### Security Implications
IMAP sends the login credentials in cleartext. Anyone observing the network traffic would be able to see a user's username and password.

Beyond credential exposure, compromised IMAP access is particularly valuable to attackers because:

- **Persistent access:** Unlike [[POP3(S)]], emails remain on the server. An attacker with IMAP credentials can continue reading new emails indefinitely.
- **Historical data:** The entire mailbox history is accessible, potentially containing years of sensitive communications.
- **Password reset abuse:** Attackers can search for password reset emails to gain access to other accounts.
- **Business email compromise:** Access to corporate email enables invoice fraud, impersonation, and data theft.
- **Lateral movement:** Emails often contain credentials, internal documentation, and information useful for further attacks.