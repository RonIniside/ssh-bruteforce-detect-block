\# SOC Incident Report



\*\*Incident ID:\*\* SSH-BF-001  

\*\*Date:\*\* 05-Feb-2026  



\## Summary

Multiple failed SSH login attempts were detected from a single IP address, indicating a brute-force attack. Automated blocking was applied to prevent unauthorized access.



\## Details

\- \*\*Attack Type:\*\* SSH Brute Force  

\- \*\*Source IP:\*\* 172.20.10.7  

\- \*\*Log Source:\*\* auth.log  

\- \*\*Failed Attempts:\*\* 5  



\## Detection

The attack was detected using an automated Python script that analyzed authentication logs (`auth.log`) and counted failed login attempts per IP.



\## Response

The attacker IP was blocked using the UFW firewall to prevent further access attempts.



\## Outcome

\- Attack contained  

\- No system compromise  

\- SSH access protected  



\## Status

Closed



