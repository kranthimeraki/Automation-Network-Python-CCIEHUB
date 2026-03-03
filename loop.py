from netmiko import ConnectHandler
from getpass import getpass
device_list = ["192.168.29.201", "192.168.29.202", "192.168.29.203"]
command_list = ["terminal length 0", "show ip route", "show ip int brief", "show ip arp", "show running-config"]

for host_address in device_list:
    ssh_connection = ConnectHandler(
        host = host_address,
        username = "admin",
        password = "cisco123",
        device_type = "cisco_ios"
    )
    print("*" * 50)
    print(f"Output for the device {host_address}")
    print("*" * 50)

    for command in command_list:
        print(ssh_connection.send_command(command))
