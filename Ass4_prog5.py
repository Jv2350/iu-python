from scapy.all import IP, ICMP, send, sr1

packet = IP(dst="127.0.0.1")/ICMP()

print("===Packet layers===")
packet.show()

print("===Sending packet===")
send(packet)
packet2 = IP(dst="192.168.171.137")/ICMP()
packet2.show()
send(packet2)