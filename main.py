import socket

target = input("Enter target (IP or website): ")

print(f"\nScanning target: {target}\n")

open_ports = []

for port in range(1, 10000):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)  # faster scanning

    result = sock.connect_ex((target, port))

    if result == 0:
        open_ports.append(port)

    sock.close()


print("Scan Completed!\n")

if open_ports:
    print("Open Ports:")
    for port in open_ports:
        print(f"Port {port}")
else:
    print("No open ports found.")