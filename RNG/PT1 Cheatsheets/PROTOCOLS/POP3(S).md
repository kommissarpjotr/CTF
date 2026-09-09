 Post Office Protocol version 3 (POP3) is designed to allow the client to communicate with a mail server and retrieve email messages.
 Some common POP3 commands are:

- `USER <username>` identifies the user
- `PASS <password>` provides the user’s password
- `STAT` requests the number of messages and total size
- `LIST` lists all messages and their sizes
- `RETR <message_number>` retrieves the specified message
- `DELE <message_number>` marks a message for deletion
-  `RSET` resets (unmarks) messages marked for deletion
- `QUIT` ends the POP3 session applying changes, such as deletions