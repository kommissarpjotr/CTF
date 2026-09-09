| Port Scan Type                 | Example Command                          |
| ------------------------------ | ---------------------------------------- |
| TCP Null Scan                  | sudo nmap -sN                            |
| TCP FIN Scan                   | sudo nmap -sF                            |
| TCP Xmas Scan                  | sudo nmap -sX                            |
| TCP Maimon Scan                | sudo nmap -sM                            |
| TCP ACK Scan                   | sudo nmap -sA                            |
| TCP Window Scan                | sudo nmap -sW                            |
| Custom TCP Scan                | sudo nmap --scanflags URGACKPSHRSTSYNFIN |
| Spoofed Source IP              | sudo nmap -S SPOOFED_IP                  |
| Spoofed MAC Address            | --spoof-mac SPOOFED_MAC                  |
| Decoy Scan                     | nmap -D DECOY_IP,ME                      |
| Idle (Zombie) Scan             | sudo nmap -sI ZOMBIE_IP                  |
| Fragment IP data into 8 bytes  | -f                                       |
| Fragment IP data into 16 bytes | -ff                                      |

|Option|Purpose|
|---|---|
|--source-port PORT_NUM|Specify source port number|
|--data-length NUM|Append random data to reach the given length|

|Option|Purpose|
|---|---|
|--reason|explains how Nmap made its conclusion|
|-v|verbose|
|-vv|very verbose|
|-d|debugging|
|-dd|more details for debugging|

**Nmap Scripting Engine (NSE)** is a Lua interpreter that allows Nmap to execute Nmap scripts written in Lua. It contains close to 600 scripts at `/usr/share/nmap/scripts`. run the scripts in the default category using `--script=default` or simply adding `-sC`. In addition to [default](https://nmap.org/nsedoc/categories/default.html), categories include auth, broadcast, brute, default, discovery, dos, exploit, external, fuzzer, intrusive, malware, safe, version, and vuln. 

A brief description is shown in the following table:

|Script Category|Description|
|---|---|
|`auth`|Runs authentication-related scripts|
|`broadcast`|Discovers hosts by sending broadcast messages|
|`brute`|Performs brute-force password auditing against logins|
|`default`|Runs default scripts (same as `-sC`)|
|`discovery`|Retrieves accessible information, such as database tables and DNS names|
|`dos`|Detects servers vulnerable to Denial of Service (DoS)|
|`exploit`|Attempts to exploit various vulnerable services|
|`external`|Checks using a third-party service, such as Geoplugin and Virustotal|
|`fuzzer`|Launches fuzzing attacks|
|`intrusive`|Runs intrusive scripts such as brute-force attacks and exploitation|
|`malware`|Scans for backdoors|
|`safe`|Runs safe scripts that won't crash the target|
|`version`|Retrieves service versions|
|`vuln`|Checks for vulnerabilities or exploits in a vulnerable service|
Specify the script by name using `--script "SCRIPT-NAME"` or a pattern such as `--script "ftp*"`

Save the scan output in all three formats using `-oA FILENAME` to combine `-oN`, `-oG`, and `-oX` for normal, grepable, and XML.

|Option|Meaning|
|---|---|
|`-sV`|Determine service/version info on open ports|
|`-sV --version-light`|Try the most likely probes (2)|
|`-sV --version-all`|Try all available probes (9)|
|`-O`|Detect OS|
|`--traceroute`|Run traceroute to the target|
|`--script=SCRIPTS`|Nmap scripts to run|
|`-sC` or `--script=default`|Run default scripts|
|`-A`|Equivalent to `-sV -O -sC --traceroute`|
|`-oN`|Save output in normal format|
|`-oG`|Save output in a grepable format|
|`-oX`|Save output in XML format|
|`-oA`|Save output in normal, XML and Grepable formats|