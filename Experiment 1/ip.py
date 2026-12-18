import subprocess

commands = [
    "ipconfig",
    "ipconfig /all",
    "ping 127.0.0.1",
    "ping 192.168.1.1",
    "ping 8.8.8.8",
    "nslookup google.com",
    "tracert google.com",
    "getmac",
]

for cmd in commands:
    print("=" * 60)
    print(f"RUNNING: {cmd}")
    print("=" * 60)

    # Run the command and capture both standard output and errors
    result = subprocess.run(
        cmd,
        shell=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )

    print(result.stdout)


  #  ----------------------------->>>OUTPUT<<<----------------------------------------------


# PS C:\Users\Mohd mujtaba\OneDrive\Music\Documents\CN_LAB\Experiment 1> python ip.py
# ============================================================
# RUNNING: ipconfig
# ============================================================

# Windows IP Configuration


# Wireless LAN adapter Local Area Connection* 8:

#    Media State . . . . . . . . . . . : Media disconnected
#    Connection-specific DNS Suffix  . : 

# Wireless LAN adapter Local Area Connection* 10:

#    Media State . . . . . . . . . . . : Media disconnected
#    Connection-specific DNS Suffix  . : 

# Wireless LAN adapter Wi-Fi:

#    Connection-specific DNS Suffix  . : domain.name
#    Link-local IPv6 Address . . . . . : fe80::8d6d:68c1:ce28:e12e%15
#    IPv4 Address. . . . . . . . . . . : 192.168.0.7
#    Subnet Mask . . . . . . . . . . . : 255.255.255.0
#    Default Gateway . . . . . . . . . : fe80::1262:ebff:fe1d:4f77%15
#                                        192.168.0.1

# Ethernet adapter Bluetooth Network Connection:

#    Media State . . . . . . . . . . . : Media disconnected
#    Connection-specific DNS Suffix  . : 

# ============================================================
# RUNNING: ipconfig /all
# ============================================================

# Windows IP Configuration

#    Host Name . . . . . . . . . . . . : DESKTOP-QQ18TF2
#    Primary Dns Suffix  . . . . . . . : 
#    Node Type . . . . . . . . . . . . : Mixed
#    IP Routing Enabled. . . . . . . . : No
#    WINS Proxy Enabled. . . . . . . . : No

# Wireless LAN adapter Local Area Connection* 8:

#    Media State . . . . . . . . . . . : Media disconnected
#    Connection-specific DNS Suffix  . : 
#    Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter
#    Physical Address. . . . . . . . . : 5A-CD-C9-93-AA-F5
#    DHCP Enabled. . . . . . . . . . . : Yes
#    Autoconfiguration Enabled . . . . : Yes

# Wireless LAN adapter Local Area Connection* 10:

#    Media State . . . . . . . . . . . : Media disconnected
#    Connection-specific DNS Suffix  . : 
#    Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter #2
#    Physical Address. . . . . . . . . : 5E-CD-C9-93-AA-F5
#    DHCP Enabled. . . . . . . . . . . : No
#    Autoconfiguration Enabled . . . . : Yes

# Wireless LAN adapter Wi-Fi:

#    Connection-specific DNS Suffix  . : domain.name
#    Description . . . . . . . . . . . : Realtek 8821CE Wireless LAN 802.11ac PCI-E NIC
#    Physical Address. . . . . . . . . : 58-CD-C9-93-AA-F5
#    DHCP Enabled. . . . . . . . . . . : Yes
#    Autoconfiguration Enabled . . . . : Yes
#    Link-local IPv6 Address . . . . . : fe80::8d6d:68c1:ce28:e12e%15(Preferred) 
#    IPv4 Address. . . . . . . . . . . : 192.168.0.7(Preferred) 
#    Subnet Mask . . . . . . . . . . . : 255.255.255.0
#    Lease Obtained. . . . . . . . . . : 17 December 2026 21:27:56
#    Lease Expires . . . . . . . . . . : 18 December 2026 00:28:06
#    Default Gateway . . . . . . . . . : fe80::1262:ebff:fe1d:4f77%15
#                                        192.168.0.1
#    DHCP Server . . . . . . . . . . . : 192.168.0.1
#    DHCPv6 IAID . . . . . . . . . . . : 291032521
#    DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-2F-E8-72-F4-58-CD-C9-93-AA-F5
#    DNS Servers . . . . . . . . . . . : 192.168.15.1
#    NetBIOS over Tcpip. . . . . . . . : Enabled

# Ethernet adapter Bluetooth Network Connection:

#    Media State . . . . . . . . . . . : Media disconnected
#    Connection-specific DNS Suffix  . : 
#    Description . . . . . . . . . . . : Bluetooth Device (Personal Area Network)
#    Physical Address. . . . . . . . . : 58-CD-C9-93-AA-F6
#    DHCP Enabled. . . . . . . . . . . : Yes
#    Autoconfiguration Enabled . . . . : Yes

# ============================================================
# RUNNING: ping 127.0.0.1
# ============================================================

# Pinging 127.0.0.1 with 32 bytes of data:
# Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
# Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
# Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
# Reply from 127.0.0.1: bytes=32 time<1ms TTL=128

# Ping statistics for 127.0.0.1:
#     Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
# Approximate round trip times in milli-seconds:
#     Minimum = 0ms, Maximum = 0ms, Average = 0ms

# ============================================================
# RUNNING: ping 192.168.1.1
# ============================================================

# Pinging 192.168.1.1 with 32 bytes of data:
# Request timed out.
# Request timed out.
# Request timed out.
# Request timed out.

# Ping statistics for 192.168.1.1:
#     Packets: Sent = 4, Received = 0, Lost = 4 (100% loss),

# ============================================================
# RUNNING: ping 8.8.8.8
# ============================================================

# Pinging 8.8.8.8 with 32 bytes of data:
# Reply from 8.8.8.8: bytes=32 time=20ms TTL=113
# Reply from 8.8.8.8: bytes=32 time=17ms TTL=113
# Reply from 8.8.8.8: bytes=32 time=19ms TTL=113
# Reply from 8.8.8.8: bytes=32 time=32ms TTL=113

# Ping statistics for 8.8.8.8:
#     Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
# Approximate round trip times in milli-seconds:
#     Minimum = 17ms, Maximum = 32ms, Average = 22ms

# ============================================================
# RUNNING: nslookup google.com
# ============================================================
# Non-authoritative answer:

# Server:  UnKnown
# Address:  192.168.15.1

# Name:    google.com.domain.name
# Addresses:  185.38.109.206
#           185.38.109.208
#           185.38.109.205
#           185.38.109.202
#           185.38.109.201
#           185.38.109.207
#           185.38.109.204
#           185.38.109.203
#           185.38.109.200
#           185.38.109.209


# ============================================================
# RUNNING: tracert google.com
# ============================================================

# Tracing route to google.com [142.250.134.100]
# over a maximum of 30 hops:

#   1     3 ms     2 ms     4 ms  DNS1 [192.168.0.1] 
#   2     4 ms     3 ms     5 ms  192.168.15.1 
#   3     8 ms    12 ms     6 ms  static-45-112-50-65.pol.net.in [45.112.50.65] 
#   4     4 ms     6 ms     7 ms  10.127.41.226 
#   5     *        *        9 ms  10.127.42.34 
#   6     *       14 ms    11 ms  10.127.45.51 
#   7     *        *       10 ms  10.127.45.34 
#   8     *        *        *     Request timed out.
#   9     *        *        *     Request timed out.
#  10     *        *        *     Request timed out.
#  11    26 ms    27 ms    26 ms  192.178.69.242 
#  12    23 ms    23 ms    22 ms  fx-in-f100.1e100.net [142.250.134.100] 

# Trace complete.

# ============================================================
# RUNNING: getmac
# ============================================================

# Physical Address    Transport Name                                            
# =================== ==========================================================
# 58-CD-C9-93-AA-F6   Media disconnected                                        
# 58-CD-C9-93-AA-F5   \Device\Tcpip_{F13C3162-5601-4E01-9D8B-2EC0A9EAE852}      