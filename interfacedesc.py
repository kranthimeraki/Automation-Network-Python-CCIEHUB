from netmiko import ConnectHandler
device1={"ip":"192.168.29.201",
         "username":"admin",
         "password":"cisco",
         "device_type":"cisco_ios"}


for device in device1:
    print(f"Now you are connected with {device['ip']} ")
    ssh_connection=ConnectHandler(**device)
    print(ssh_connection.is_alive())
    output=ssh_connection.send_command("show cdp neighbor g0/0 | begin Device ID")
    print(output)
    output=output.splitlines()
    k=1
    for data in output:
        if k==2:
            hostname=data.split(" ")
            break
        k=k+1
    print(hostname[0])
    k=hostname._len_()
    command_list=["int g0/0",f"description {hostname[0]} {hostname[k-2]} {hostname[k-1]}"]
    ssh_connection.send_config_set(command_list)