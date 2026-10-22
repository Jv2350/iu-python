# Write a Python program to create two sets of open ports of two servers and display the union, 
# intersection and difference of the sets. 

server1_ports = {21, 22, 80, 443, 3306, 8080}
server2_ports = {22, 25, 80, 443, 5432, 8443}

print("Server 1 open ports:", sorted(server1_ports))
print("Server 2 open ports:", sorted(server2_ports))
print()

# Union: ports open on at least one server
union_ports = server1_ports | server2_ports
print("Union (open on either server):", sorted(union_ports))

# Intersection: ports open on both servers
common_ports = server1_ports & server2_ports
print("Intersection (open on both servers):", sorted(common_ports))

# Difference: ports open on one server but not the other
only_server1 = server1_ports - server2_ports
only_server2 = server2_ports - server1_ports
print("Difference (Server 1 - Server 2):", sorted(only_server1))
print("Difference (Server 2 - Server 1):", sorted(only_server2))

# Symmetric difference: ports open on exactly one of the servers
print("Symmetric difference:", sorted(server1_ports ^ server2_ports))