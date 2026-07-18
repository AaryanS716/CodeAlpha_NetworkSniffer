# CodeAlpha_NetworkSniffer

A basic network packet sniffer built in Python using Scapy, developed as part of the CodeAlpha Cyber Security Internship (Task 1).

## What It Does

This tool captures live network traffic on your machine and displays key packet information in real time:
- Source and destination IP addresses
- Source and destination ports
- Transport protocol (TCP/UDP)
- Packet size
- Optional hex preview of payload data (verbose mode)

## Requirements

- Python 3.9+
- [Npcap](https://npcap.com/#download) (Windows) — install with "WinPcap API-compatible Mode" checked
- `scapy` library

## Installation

```bash
git clone https://github.com/AaryanS716/CodeAlpha_NetworkSniffer.git
cd CodeAlpha_NetworkSniffer
python -m venv venv
venv\Scripts\activate
pip install scapy
```

## Usage

Run as Administrator (required for raw packet capture):

```bash
# Capture 10 packets (default filter: all IP traffic)
python sniffer.py -c 10

# Capture only TCP traffic
python sniffer.py -f "tcp" -c 15

# Capture only traffic on port 443 (HTTPS)
python sniffer.py -f "port 443" -c 10

# Show payload hex preview
python sniffer.py -f "tcp" -c 5 -v

# Capture indefinitely (Ctrl+C to stop)
python sniffer.py -f "tcp"
```

### Arguments

| Flag | Description | Default |
|------|-------------|---------|
| `-c`, `--count` | Number of packets to capture (0 = unlimited) | 0 |
| `-f`, `--filter` | BPF filter string (e.g. `tcp`, `udp`, `port 443`, `host 8.8.8.8`) | `ip` |
| `-v`, `--verbose` | Show hex preview of payload data | off |

## How It Works

The tool uses Scapy's `sniff()` function to capture packets at the network interface level, applying BPF (Berkeley Packet Filter) syntax for efficient filtering at the OS/driver level. Each captured packet is inspected layer by layer (Ethernet → IP → TCP/UDP) to extract relevant fields.

Payload previews are intentionally limited to 32 bytes shown as hex (not decoded text), to avoid ever displaying plaintext sensitive data even from unencrypted protocols.

## Disclaimer

This tool is for educational purposes only. Only run it on networks you own or have explicit permission to monitor. Unauthorized packet capture on networks you don't control may be illegal.

## Author

Built by Aaryan as part of the CodeAlpha Cyber Security Internship.