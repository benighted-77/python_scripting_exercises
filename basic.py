firewall_logs = [
    "2026-05-22 192.168.1.105 ALLOWED TCP port 443",
    "2026-05-22 10.0.0.15 BLOCKED TCP port 22",
    "2026-05-22 192.168.1.210 ALLOWED UDP port 53",
    "2026-05-22 172.16.0.45 BLOCKED TCP port 3389",
    "2026-05-22 10.0.0.22 ALLOWED TCP port 80",
]
new_list = []
blocked_ips = []
for string in firewall_logs:
    new_list = string.split()

    if "BLOCKED" in new_list:
        blocked_ips.append(new_list[1])

print(f"here are the blocked ips {blocked_ips}")
