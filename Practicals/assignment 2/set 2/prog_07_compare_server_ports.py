# Compare open ports of two servers using sets

server1_ports = {22, 80, 443, 3306, 8080}

server2_ports = {22, 23, 80, 445, 3389}

print("Server 1 Open Ports:", server1_ports)

print("Server 2 Open Ports:", server2_ports)


# Union
print("\nUnion of Ports:")

print(server1_ports | server2_ports)


# Intersection
print("\nCommon Open Ports:")

print(server1_ports & server2_ports)


# Difference
print("\nPorts only in Server 1:")

print(server1_ports - server2_ports)


print("\nPorts only in Server 2:")

print(server2_ports - server1_ports)
