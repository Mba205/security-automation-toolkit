import socket
import json
import os

COMMON_PORTS = [22, 80, 433, 3389]

def check_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    try:
        result = s.connect_ex((host, port))
        return result == 0
    finally:
        s.close()

def scan_host(host):
    results = []

    for port in COMMON_PORTS:
        is_open = check_port(host, port)
        results.append({
            "port": port,
            "open": is_open
        })

    return {
        "host": host,
        "results": results
    }

def save_report(data, host):
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{host}_ports.json"
    with open(filename, "w")as file:
        json.dump(data, file, indent=4)
    print(f"Report saved as {filename}")

if __name__ == "__main__":
    host = input("Enter a host or IP address: ")
    report = scan_host(host)

    print("\nPort Check Report:")
    print(json.dumps(report, indent=4))

    save_report(report, host)                            