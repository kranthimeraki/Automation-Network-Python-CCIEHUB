from netmiko import ConnectHandler
#text=input("Please enter your details")

data = open(
    r"E:\Python314\Programs Created\filehandling\Devices_test.txt",
    "r"
)

for x in data:
    host_address=x.strip()
    ssh_connection=ConnectHandler(host=host_address,
                                  username="admin",
                                  password="cisco",
                                  device_type="cisco_ios")
    print(f"You are connected with device {host_address}")

    
    print("Please wait we are working on it ..... ")
    command_list=open(r"E:\Python314\Programs Created\filehandling\command_list.txt", "r")
    file=open(rf"E:\Python314\Programs Created\filehandling\\{host_address}.txt",'w')
    for command in command_list:
        output=ssh_connection.send_command(command)
        file.writelines("="*70)
        #file.writelines()
        file.writelines(f"Output for the command {command}")
        file.writelines("="*70)
        file.writelines(output)


'''
Output flow (easy to understand)
Device 1
 ├── show version
 ├── show ip interface brief
 └── show running-config

Device 2
 ├── show version
 ├── show ip interface brief
 └── show running-config

'''