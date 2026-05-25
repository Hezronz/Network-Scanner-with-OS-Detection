# Network Scanner with OS Detection

A Python-based network reconnaissance tool that uses `python-nmap` to perform:

* Operating System Detection
* Service Version Detection
* Open Port Enumeration
* Protocol Discovery
* JSON Scan Result Export

This script wraps around the powerful Nmap engine and provides structured scan results directly in Python.

---

# Features

* Detect target operating systems
* Identify service versions running on open ports
* Enumerate protocols and open ports
* Export scan results to a text file in JSON format
* Simple and lightweight Python implementation

---

# Requirements

## Install Nmap

This project requires Nmap to be installed on your system.

### Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install nmap
```

### Fedora

```bash
sudo dnf install nmap
```

### Arch Linux

```bash
sudo pacman -S nmap
```

### Windows

Download and install Nmap from:

[Nmap Official Website](https://nmap.org/download.html)

---

# Install Python Dependency

Install the Python wrapper for Nmap:

```bash
pip install python-nmap
```

---

# Usage

Run the script with administrator/root privileges because OS detection (`-O`) requires elevated permissions.

## Linux/macOS

```bash
sudo python3 scanner.py
```

## Windows

Run Command Prompt or PowerShell as Administrator:

```powershell
python scanner.py
```

---

# Scan Configuration

The script currently scans:

```python
10.193.95.200
```

with the following Nmap arguments:

```bash
-O -T4 -Pn -sV
```

## Argument Breakdown

| Argument | Description               |
| -------- | ------------------------- |
| `-O`     | Enable OS detection       |
| `-T4`    | Faster execution speed    |
| `-Pn`    | Skip host discovery       |
| `-sV`    | Service version detection |

---

# Example Output

```text
Host: 10.193.95.200
OS Name: Linux 5.x
Accuracy: 98%

Vendor: Linux
OS Family: Linux
OS Generation: 5.X
Type: general purpose
--------------------

Protocol: tcp
Open Ports: [22, 80]

Port: 22    Service: ssh     Version: OpenSSH
Port: 80    Service: http    Version: Apache
```

---

# Output File

The script exports raw scan data to:

```text
Scan_results.txt
```

The results are stored in JSON format for easy parsing and analysis.

---


# Important Notes

## Root/Admin Privileges Required

OS fingerprinting requires elevated privileges.

Without admin/root access:

* OS detection may fail
* Some scan features may be unavailable

---

## Legal Disclaimer

Only scan systems you own or have explicit permission to test.

Unauthorized scanning may violate:

* Company policies
* ISP terms
* Local laws and regulations

Use responsibly.

---

# Author

Python Nmap Reconnaissance Tool
Built using:

* Python
* Nmap
* python-nmap

---

# License

This project is provided for educational and authorized security testing purposes only.
