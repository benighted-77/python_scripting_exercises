common_ports = {21: "FTP", 22: "SSH", 53: "DNS", 80: "HTTP", 443: "HTTPS"}

# Ports discovered on the target machine
target_open_ports = [22, 80, 139, 443, 8080]


for port in target_open_ports:
    if port in common_ports:
        service = common_ports[port]
        print(f"this is a common port {port} : {service}")

    else:
        print(f"{port} : unknown service")
