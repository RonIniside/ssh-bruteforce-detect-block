\# SSH Brute Force Detection \& Automated Blocking



This project detects SSH brute-force login attempts on a Linux system and automatically blocks malicious IP addresses using the UFW firewall.



\## Features

\- Detects failed SSH login attempts from authentication logs

\- Counts failed attempts per IP address

\- Automatically blocks attacker IPs using UFW

\- Demonstrates SOC-style detection and response workflow



\## Requirements

\- Ubuntu Linux

\- Python 3

\- OpenSSH Server

\- UFW Firewall



\## How to Run

1\. Copy authentication logs:

```bash

sudo cp /var/log/auth.log ~/auth.log

sudo chown $USER:$USER ~/auth.log





\##Run the detection and blocking script:



sudo python3 detect\_and\_block.py





\##Verify blocked IPs:



sudo ufw status



\## Sample Output

🚨 Brute Force Detection \& Response Report

IP: 172.20.10.7 | Failed Attempts: 5

🛑 Blocking IP: 172.20.10.7



\## Disclaimer



This project was created for educational purposes and tested in a controlled lab environment.



