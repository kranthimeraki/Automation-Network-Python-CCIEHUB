from netmiko import ConnectHandler
failed_device_list=[]
device_list=["192.168.20.201","192.168.29.207","192.168.29.203"]

for host_address in device_list:
    try:
        print("trying to build the connect with {host_address}")
        ssh_connection=ConnectHandler(host=host_address,
                                      username="admin",
                                      password="cisco",
                                      device_type="cisco_ios")
        print(f"Connection has been established with device {host_address}")
    except:
        failed_device_list.append(host_address)
        continue
print("Not able to configure the dbelow device,\nPlease check the connectvity from ADMIN PC to Device")
for failed_device in failed_device_list:
    print(failed_device)