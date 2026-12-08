failed_counts = {}
successful_logins = {}

with open("auth.log", "r") as log_file:
    for line in log_file:
        parts = line.split()
        if "Failed password" in line:
            parts = line.split()
            ip = parts[parts.index("from") + 1]
            failed_counts[ip] = failed_counts.get(ip, 0) + 1
        elif "Accepted" in line:
            ip = parts[parts.index("from") + 1]
            user = parts[parts.index("for") + 1]
            successful_logins[ip] = user

print("--- Security Log Scan Results ---")
for ip, count in failed_counts.items():
    if count >= 3 and ip in successful_logins:
        print(f"[CRITICAL BREACH] {ip} succeeded as '{successful_logins[ip]}' after {count} failed attempts!")
    elif count >= 3:
        print(f"[ALERT] Possible Brute-Force from {ip} ({count} failed attempts)") 
