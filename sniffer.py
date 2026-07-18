import argparse
from scapy.all import sniff, IP, TCP, UDP, Raw

verbose_mode = False  # will be set from CLI args

def process_packet(packet):
    if IP in packet:
        ip_layer = packet[IP]
        src_ip = ip_layer.src
        dst_ip = ip_layer.dst
        proto = ip_layer.proto

        if TCP in packet:
            proto_name = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
        elif UDP in packet:
            proto_name = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport
        else:
            proto_name = f"Other (proto={proto})"
            src_port = "-"
            dst_port = "-"

        payload_size = len(packet)
        print(f"[{proto_name}] {src_ip}:{src_port} -> {dst_ip}:{dst_port} | Size: {payload_size} bytes")

        if verbose_mode and Raw in packet:
            raw_bytes = bytes(packet[Raw].load)
            preview = raw_bytes[:32]  # only first 32 bytes, just to demonstrate access
            print(f"    Payload preview (hex): {preview.hex()}")


def main():
    global verbose_mode

    parser = argparse.ArgumentParser(description="Basic Network Sniffer - CodeAlpha Task 1")
    parser.add_argument("-c", "--count", type=int, default=0,
                         help="Number of packets to capture (0 = capture forever until Ctrl+C)")
    parser.add_argument("-f", "--filter", type=str, default="ip",
                         help="BPF filter, e.g. 'tcp', 'udp', 'port 443', 'host 8.8.8.8'")
    parser.add_argument("-v", "--verbose", action="store_true",
                         help="Show a hex preview of packet payload data")

    args = parser.parse_args()
    verbose_mode = args.verbose

    print(f"Starting capture | filter: '{args.filter}' | count: {'unlimited' if args.count == 0 else args.count}")
    print("Press Ctrl+C to stop.\n")

    sniff(prn=process_packet, count=args.count, filter=args.filter)


if __name__ == "__main__":
    main()