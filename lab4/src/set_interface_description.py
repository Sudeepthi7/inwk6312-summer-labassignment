from netmiko import Netmiko

devices = [

    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": 22,
    },

    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "port": 22,
    }

]

description_config = [

    "interface GigabitEthernet3",
    "description Configured by Netmiko"

]

for device in devices:

    print("=" * 60)
    print(f"Connecting to {device['ip']}")
    print("=" * 60)

    net_connect = Netmiko(**device)

    output = net_connect.send_config_set(description_config)

    print(output)

    net_connect.disconnect()
