import socket
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
print(f"host name is {hostname}")
print(f"ip adress is {ip_address}")

