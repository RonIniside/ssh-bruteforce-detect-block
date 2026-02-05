import re
import subprocess
from collections import defaultdict

# Path to authentication log file
LOG_FILE = "auth.log"

# Threshold for failed login attempts
THRESHOLD = 5

# Dictionary to store failed attempts per IP
failed_attempts = defaultdict(int)

# Read the authentication log
with open(LOG_FILE, "r") as log:
    for line in log:
        if "Failed password" in line:
            match = re.search(r'from (\d+\.\d+\.\d+\.\d+)', line)
            if match:
                ip = match.group(1)
                failed_attempts[ip] += 1

print("\n🚨 Brute Force Detection & Response Report\n")

# Detect and block malicious IPs
for ip, count in failed_attempts.items():
    print(f"IP: {ip} | Failed Attempts: {count}")

    if count >= THRESHOLD:
        print(f"🛑 Blocking IP: {ip}")
        subprocess.run(["ufw", "deny", "from", ip], check=False)
