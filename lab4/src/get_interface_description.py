from netmiko import ConnectHandler

# Router 1
r1 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.101",
    "username": "student",
    "password": "Meilab123",
    "port": 22,
}

# Router 2
r2 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.102",
    "username": "student",
    "password": "Meilab123",
    "port": 22,
}

# Router 3
r3 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.103",
    "username": "student",
    "password": "Meilab123",
    "port": 22,
}

# Connect to all routers
for device in (r1, r2, r3):

    print("-" * 100)
    print(f"Connecting to {device['ip']}")
    print("-" * 100)

    net_connect = ConnectHandler(**device)

    output = net_connect.send_command("show interface description")

    print(output)

    net_connect.disconnect()

    print("-" * 100)
