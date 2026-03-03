from netmiko import ConnectHandler

Device_list = ["192.168.29.201", "192.168.29.202"]

for host_address in Device_list:
    ssh_connect = ConnectHandler(
        host=host_address,
        username="admin",
        password="cisco",
        device_type="cisco_ios"
    )

    print(f"Output for the device: {host_address}")
    output = ssh_connect.send_command("show ip int brief")
    print(output)
    print("*" * 70)

    print(type(ssh_connect))

    print(type(ssh_connect.send_command))
