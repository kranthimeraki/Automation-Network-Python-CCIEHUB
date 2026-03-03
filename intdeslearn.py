from netmiko import ConnectHandler

device1={"ip":"192.168.29.201",
         "username":"admin",
         "password":"cisco",
         "device_type":"cisco_ios"}
'''
device2={"ip":"192.168.29.202",
         "username":"admin",
         "password":"cisco",
         "device_type":"cisco_ios"}
'''

device_list=[device1]

for device in device_list:
    print(f"Now you are coonect with {device['ip']}")
    ssh_connection=ConnectHandler(**device)
    print(ssh_connection.is_alive())
    output=ssh_connection.send_command("show cdp neighbor g0/0 | begin Device ID")
    print(output)
    print(type(output))
    output=output.splitlines()
    print(output)
    print(type(output))
    print((output[1]))
    k=1
    for data in output:
        if k==2:
            hostname=data.split(" ")
            break
        k=k+1
    print(hostname[0])
    k=hostname.__len__()
    command_list=["int g0/0",f"description {hostname[0]} {hostname[k-2]} {hostname[k-1]}"]
    ssh_connection.send_config_set(command_list)




        


   
   
 
    





