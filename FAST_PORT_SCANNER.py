import socket
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

def scan_port(host, port, timeout=0.5):
    """Scan a single port."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                return port
    except:
        return None

def scan_range(host, start_port, end_port):
    """Scan a range of ports using multi-threading."""
    open_ports = []
    with ThreadPoolExecutor(max_workers=200) as executor:
        futures = {executor.submit(scan_port, host, port): port for port in range(start_port, end_port + 1)}

        for f in as_completed(futures):
            port = f.result()
            if port:
                open_ports.append(port)

    return sorted(open_ports)

def save_results(host, start, end, open_ports):
    """Save scan results to a file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = "scan_results.txt"

    with open(filename, "a") as file:
        file.write(f"\n--- Scan on {timestamp} ---\n")
        file.write(f"Host: {host}\nRange: {start}-{end}\n")
        
        if open_ports:
            file.write("Open ports:\n")
            for p in open_ports:
                file.write(f" - {p}\n")
        else:
            file.write("No open ports found.\n")

    print(f"Results saved to {filename}")

if __name__ == "__main__":
    print("=== FAST PORT SCANNER v3.0 ===")
    
    host = input("Enter host (IP or domain): ").strip()
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))

    print(f"\nScanning {host} from port {start_port} to {end_port} ...\n")

    ports = scan_range(host, start_port, end_port)

    if ports:
        print("Open ports found:", ports)
    else:
        print("No open ports found.")

    save_results(host, start_port, end_port, ports)