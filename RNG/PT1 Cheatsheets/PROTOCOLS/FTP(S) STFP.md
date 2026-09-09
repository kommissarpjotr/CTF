**File Transfer Protocol** (FTP) is very efficient for file transfer, and when all conditions are equal, it can achieve higher speeds than [[HTTP(S)]]. FTP server listens on [[TCP]] port `21` by default; data transfer is conducted via another connection from the client to the server. Example commands defined by the FTP protocol are:

- `USER` is used to input the username
- `PASS` is used to enter the password
- `RETR` (retrieve) is used to download a file from the FTP server to the client.
- `STOR` (store) is used to upload a file from the client to the FTP server.

- **Connect**: Type `ftp [hostname or IP]` and press Enter. Enter your username and password when prompted. 
- **Navigate**: Use `cd [directory]` to change remote directories and `lcd [directory]` for local directories. 
- **Transfer**: Use `get [filename]` to download a file, `put [filename]` to upload, `mget *` to download all files, and `mput *` to upload all files. 
- **List**: Use `ls` or `dir` to view remote directory contents. 
- **Exit**: Type `bye` or `quit` to disconnect.

#### FTP has two modes:

1. Active modes
2. Passive mode

##### Active Mode

In active connection mode, the client establishes the control connection to send commands/authentication parameters to the server. After authentication and upon the client’s request to initiate data transfer, the server establishes the data connection to the client to transfer the data. In brief:

1. The FTP client connects to the FTP server at TCP port 21 to establish a command connection.
2. The FTP server connects to the FTP client at TCP port 20 to establish a data connection.

It is worth mentioning that this type of connection is unsuitable in an environment where the client is behind a firewall, as it will block incoming connections to the client. In the case of a client behind a firewall, a passive connection would be necessary.

##### Passive Mode

In passive connection mode, the client establishes the control and data connections. The client sends the `PASV` command to the server over the command channel; the server sends a random port to the client. As soon as the client receives the port number, the client establishes a connection to the provided port number so that the server can initiate the data transfer to the client.

This type of connection works well when the client is behind the firewall.

### FTP Servers and Clients

There are various FTP server software options available:

- [vsftpd](https://security.appspot.com/vsftpd.html) (Very Secure FTP Daemon) is one of the most common FTP servers on Linux systems.
- [ProFTPD](http://www.proftpd.org/) is highly configurable and modular.
- [Pure-FTPd](https://www.pureftpd.org/) focuses on security and simplicity.
- On Windows, IIS includes FTP server capabilities.

For FTP clients, in addition to the console FTP client commonly found on Linux systems, you can use a GUI-based client such as [FileZilla](https://filezilla-project.org/). Note that major web browsers have removed FTP support in recent years, so browser-based FTP access is no longer available.

## SFTP
**SFTP** stands for **SSH File Transfer Protocol** and allows secure file transfer. It is part of the [[SSH]] protocol suite and shares the same port number, 22. If enabled in the OpenSSH server configuration, you can connect using a command such as `sftp username@hostname`. Once logged in, you can issue commands such as `get filename` and `put filename` to download and upload files, respectively.

SFTP should not be confused with FTPS. You are right to think that FTPS stands for File Transfer Protocol Secure. How is FTPS secured? Yes, you are correct to estimate that it is secured using [[TLS]], just like [[HTTP(S)]]. While FTP uses port 21, FTPS usually uses port 990. It requires certificate setup, and it can be tricky to allow over strict firewalls as it uses separate connections for control and data transfer.