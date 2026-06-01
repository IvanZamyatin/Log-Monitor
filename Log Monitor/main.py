from collections import defaultdict
from datetime import datetime

# =========================
# CONFIGURATION
# =========================

LOG_FILE = "security_log.txt"
FAILED_LOGIN_THRESHOLD = 3

# =========================
# DATA STORAGE
# =========================

failed_logins = defaultdict(int)
successful_logins = defaultdict(int)

# =========================
# READ LOG FILE
# =========================

try:
    with open(LOG_FILE, "r") as file:
        for line in file:

            line = line.strip()

            # Skip empty lines
            if not line:
                continue

            # -------------------------
            # FAILED LOGIN DETECTION
            # -------------------------
            if "FAILED LOGIN" in line:

                ip = line.split()[-1]
                failed_logins[ip] += 1

            # -------------------------
            # SUCCESSFUL LOGIN TRACKING
            # -------------------------
            elif "SUCCESSFUL LOGIN" in line:

                ip = line.split()[-1]
                successful_logins[ip] += 1

except FileNotFoundError:
    print(f"[ERROR] Log file '{LOG_FILE}' not found.")
    exit()

# =========================
# ANALYSIS RESULTS
# =========================

print("=" * 50)
print("SECURITY REPORT")
print("=" * 50)

current_time = datetime.now()
print(f"Scan Time: {current_time}")
print()

# =========================
# FAILED LOGIN ANALYSIS
# =========================

print("[FAILED LOGIN ANALYSIS]")
print()

suspicious_found = False

for ip, count in failed_logins.items():

    print(f"IP Address: {ip}")
    print(f"Failed Attempts: {count}")

    if count >= FAILED_LOGIN_THRESHOLD:
        print("[ALERT] Possible brute-force attack detected!")
        suspicious_found = True

    print("-" * 30)

# =========================
# SUCCESSFUL LOGIN SUMMARY
# =========================

print()
print("[SUCCESSFUL LOGIN SUMMARY]")
print()

if successful_logins:

    for ip, count in successful_logins.items():
        print(f"{ip} -> {count} successful login(s)")

else:
    print("No successful logins recorded.")

# =========================
# FINAL STATUS
# =========================

print()
print("=" * 50)

if suspicious_found:
    print("[WARNING] Suspicious activity detected.")
else:
    print("[OK] No major threats detected.")

print("=" * 50)