\# SSH Brute Force Detection \& Automated IP Blocking



\## Project Documentation



---



\## 1. Project Overview

This project implements an automated detection and response mechanism for SSH brute-force attacks on a Linux system. It analyzes authentication logs to identify repeated failed login attempts and blocks malicious IP addresses using a host-based firewall.



---



\## 2. Problem Statement

SSH brute-force attacks pose a serious threat to Linux servers. Attackers repeatedly attempt to guess login credentials, which can lead to unauthorized access if successful. Manual monitoring of logs is inefficient and unreliable, making automation essential.



---



\## 3. Threat Description

SSH brute-force attacks involve repeated login attempts using invalid usernames and passwords. Each failed attempt is recorded in the system authentication logs. A high volume of failures from a single IP indicates malicious behavior.



---



\## 4. Environment Setup

\- Operating System: Ubuntu Linux  

\- Programming Language: Python 3  

\- Service Monitored: OpenSSH  

\- Firewall: UFW  

\- Network Type: Private lab network  



---



\## 5. Architecture \& Workflow

1\. SSH service logs authentication failures.

2\. Python script reads the authentication log file.

3\. Failed attempts are counted per IP address.

4\. A predefined threshold is applied.

5\. IP addresses exceeding the threshold are blocked.



---



\## 6. Detection Logic

The script searches for the keyword `Failed password` within the authentication logs. A regular expression is used to extract source IP addresses. Failed attempts are counted, and a threshold value is applied to identify brute-force attacks.



---



\## 7. Blocking \& Response Mechanism

When the number of failed attempts exceeds the threshold, the offending IP address is blocked using the UFW firewall, preventing further access attempts.



---



\## 8. Implementation Details

The solution is implemented in Python using file handling, regular expressions, and subprocess execution to interact with system firewall rules.



---



\## 9. Attack Simulation

SSH brute-force behavior was simulated by performing multiple invalid login attempts from another device on the same network. These attempts were recorded in the authentication logs and detected by the script.



---



\## 10. Results

\- Brute-force attempts were successfully detected.

\- Malicious IP addresses were automatically blocked.

\- The system remained secure with no successful login.



---



\## 11. Limitations

\- Detection limited to SSH authentication logs.

\- Requires administrative privileges.

\- Host-based firewall only.

\- No real-time alerting mechanism.



---



\## 12. Future Enhancements

\- Integration with SIEM platforms

\- Real-time monitoring

\- Alert notifications

\- Automatic IP unblocking after cooldown

\- Support for additional services



---



\## 13. Conclusion

This project demonstrates an effective SOC-style approach to detecting and responding to SSH brute-force attacks through automation and proactive defense mechanisms.



