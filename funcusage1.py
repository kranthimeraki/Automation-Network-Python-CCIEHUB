from netmiko import ConnectHandler

def execute_show_command(ssh_connection, command):
    output = ssh_connection.send_command(command)
    print(output)

device1 = {
    "ip": "192.168.29.201",
    "username": "admin",
    "password": "cisco",
    "device_type": "cisco_ios"
}

device2 = {
    "ip": "192.168.29.202",
    "username": "admin",
    "password": "cisco",
    "device_type": "cisco_ios"
}

device_list = [device1, device2]

print(type(device_list))


for device in device_list:
    print(f"Now you are connected with {device['ip']}")
    ssh_connection = ConnectHandler(**device)
    execute_show_command(ssh_connection, "show run int g0/0")
    ssh_connection.disconnect()


    
