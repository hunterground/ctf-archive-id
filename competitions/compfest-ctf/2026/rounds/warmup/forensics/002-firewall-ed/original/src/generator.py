import os
import subprocess
import base64
import random
import struct

# 1. Create flag.txt and zip it
flag_content = "COMPFEST18{mess4ge_0ver_filt3red_port_sc4n_ad841e}"
with open("flag.txt", "w") as f:
    f.write(flag_content)

password = "89874223acfe6272eeaca8ffbaed6f1d"
subprocess.run(["zip", "-P", password, "flag.zip", "flag.txt"])

# 2. Extract base64 of the zip file
with open("flag.zip", "rb") as f:
    zip_data = f.read()
zip_b64 = base64.b64encode(zip_data)

# 3. Create hint base64
hint_text = f"The password of zipfile is {password}".encode()
hint_b64 = base64.b64encode(hint_text)

# 4. PCAP Construction Functions
def make_pcap_packet(src_ip, dst_ip, dport, ts_sec, ts_usec):
    # Ethernet Header (14 bytes)
    eth = b'\x00\x11\x22\x33\x44\x55' + b'\x66\x77\x88\x99\xaa\xbb' + b'\x08\x00'
    
    # IPv4 Header (20 bytes)
    src_ip_b = bytes(map(int, src_ip.split('.')))
    dst_ip_b = bytes(map(int, dst_ip.split('.')))
    ipv4 = struct.pack('!BBHHHBBH4s4s',
        0x45, 0x00, 40, 0x1234, 0x4000, 0x40, 0x06, 0x0000, src_ip_b, dst_ip_b)
    
    # TCP Header (20 bytes) with SYN flag (0x02)
    tcp = struct.pack('!HHIIBBHHH',
        12345, dport, 0x1000, 0, 0x50, 0x02, 1024, 0x0000, 0)
    
    packet_data = eth + ipv4 + tcp
    
    # Pcap Packet Header (16 bytes)
    incl_len = len(packet_data)
    orig_len = incl_len
    pcap_hdr = struct.pack('<IIII', ts_sec, ts_usec, incl_len, orig_len)
    
    return pcap_hdr + packet_data

def create_stream(src_ip, dst_ip, payload, start_ts):
    pkts = []
    # Append space padding if byte length is odd
    if len(payload) % 2 != 0:
        payload += b' '
    
    ts_sec = int(start_ts)
    ts_usec = int((start_ts - ts_sec) * 1000000)
    
    for i in range(0, len(payload), 2):
        chunk = payload[i:i+2]
        dport = int.from_bytes(chunk, byteorder='big')
        pkts.append((ts_sec, ts_usec, make_pcap_packet(src_ip, dst_ip, dport, ts_sec, ts_usec)))
        
        ts_usec += 100000
        if ts_usec >= 1000000:
            ts_sec += 1
            ts_usec -= 1000000
            
    return pkts

# 5. Generate dual streams mapping to sv.py logic
# Use different source IPs to separate the zip data and hint text in the script output
pkts_zip = create_stream("192.168.1.100", "172.21.30.1", zip_b64, 1600000000.0)
pkts_hint = create_stream("192.168.1.101", "172.21.30.1", hint_b64, 1600000000.0)

all_pkts = pkts_zip + pkts_hint

# Shuffle packets to simulate out-of-order delivery
random.seed(42)
random.shuffle(all_pkts)

# 6. Write final PCAP file
with open("network_log.pcap", "wb") as f:
    # Pcap Global Header (24 bytes)
    f.write(struct.pack('<IHHiIII', 0xa1b2c3d4, 2, 4, 0, 0, 65535, 1))
    for _, _, pkt_data in all_pkts:
        f.write(pkt_data)

print("network_log.pcap")