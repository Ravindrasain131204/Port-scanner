# 🔍 Advanced Multithreaded Port Scanner with Banner Grabbing

A Python-based cybersecurity tool that scans open ports on a target system using multithreading and performs basic banner grabbing to identify running services.

---

## 🚀 Features

- ⚡ Fast Multithreaded Port Scanning
- 🌐 Hostname to IP resolution
- 🔓 Open port detection
- 🧠 Service identification (HTTP, SSH, FTP, SMB, etc.)
- 📡 Banner grabbing (basic service response detection)
- ⏱️ Scan time calculation
- 🧵 Thread-safe execution for stable results

---

## 🛠️ Technologies Used

- Python 3
- socket (networking)
- threading (parallel execution)
- queue (task management)
- colorama (colored terminal output)

---

## 📂 Project Structure
port_scanner/
│
├── scanner.py
├── README.md
├── requirements.txt


---

## ⚙️ Installation

### 1. Install Python (if not installed)
Make sure Python 3 is installed:
```bash
python --version
2. Install dependencies
pip install -r requirements.txt
▶️ Usage

Run the scanner:

python scanner.py

Enter target IP or domain:

127.0.0.1

or

scanme.nmap.org
📊 Example Output
Scanning 127.0.0.1 (127.0.0.1)...

[OPEN] Port 135 -> Unknown Service
[OPEN] Port 445 -> SMB

Port 445 -> SMB
Banner: Not available

========================================
SCAN COMPLETE
========================================
Target: 127.0.0.1
Open Ports: 2
Time Taken: 1.21 seconds