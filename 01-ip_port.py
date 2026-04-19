# -- 01:
import os
hostname = "8.8.8.8"
response = os.system(f"ping -n 1 {hostname}")
if response == 0:
    print(f"Success: {hostname} is online")
else:
    print(f"Error: {hostname} is not avalable")

# -- 02:
import socket
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
print(f"host name is {hostname}")
print(f"ip address is {ip_address}")

