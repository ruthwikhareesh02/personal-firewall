from scapy.all import sniff, IP

BLOCKED_IPS = []

def process_packet(packet, log_callback):
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        msg = f"[INFO] {src_ip} -> {dst_ip}"

        if src_ip in BLOCKED_IPS:
            msg = f"[BLOCKED] {src_ip} attempted access!"

        log_callback(msg)

def start_firewall(log_callback):
    sniff(filter="ip", prn=lambda pkt: process_packet(pkt, log_callback), store=0)