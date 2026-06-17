import socket
import threading
import time
from queue import Queue
from colorama import Fore, init

init(autoreset=True)

common_services = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL"
}

target = input("Enter Target IP or Website: ")

try:
    target_ip = socket.gethostbyname(target)
except:
    print("Invalid Host!")
    exit()

print(f"\nScanning {target} ({target_ip})...\n")

start_time = time.time()

open_ports = []
queue = Queue()
lock = threading.Lock()

# 🔥 Banner grabbing function
def grab_banner(ip, port):
    try:
        s = socket.socket()
        s.settimeout(1)

        s.connect((ip, port))

        # try to receive banner
        banner = s.recv(1024).decode(errors="ignore").strip()

        s.close()
        return banner
    except:
        return None


def scan_port():
    while not queue.empty():
        port = queue.get()

        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)

            result = s.connect_ex((target_ip, port))

            if result == 0:
                service = common_services.get(port, "Unknown Service")

                banner = grab_banner(target_ip, port)

                with lock:
                    open_ports.append((port, service, banner))

                    print(Fore.GREEN + f"[OPEN] Port {port} -> {service}")

                    if banner:
                        print(Fore.YELLOW + f"    [+] Banner: {banner}")

            s.close()

        except:
            pass

        queue.task_done()


for port in range(1, 1025):
    queue.put(port)

for _ in range(100):
    t = threading.Thread(target=scan_port)
    t.daemon = True
    t.start()

queue.join()

end_time = time.time()

print("\n" + "=" * 50)
print("SCAN COMPLETE")
print("=" * 50)

print(f"Target: {target}")
print(f"IP: {target_ip}")
print(f"Open Ports: {len(open_ports)}")

print("\nOpen Ports Detail:\n")

for port, service, banner in sorted(open_ports):
    print(f"Port {port} -> {service}")

    if banner:
        print(f"   Banner: {banner}")
    else:
        print("   Banner: Not available")

print(f"\nTime Taken: {round(end_time - start_time, 2)} seconds")
print("=" * 50)