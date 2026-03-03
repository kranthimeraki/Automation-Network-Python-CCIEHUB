
'''
evice1 = {
   "ip": "192.168.9.201",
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
'''

from netmiko import ConnectHandler


device1 = {"ip": "192.168.29.201",
          "username" : "admin",
          "password" : "cisco",
          "device_type" : "cisco_ios"
          }

print(type(device1))

device2 = {"ip" : "192.168.29.202",
           "username" : "admin",
           "password" : "cisco",
           "device_type": "cisco_ios"
           }

print(type(device2))

device_list = [device1, device2]

print(device_list)

print(type(device_list))

for device in device_list:
    print(f"Now you are connected with {device['ip']}")
    ssh_connection=ConnectHandler(**device)
    ssh_connection.send_command("sh ip int bri")
    output = ssh_connection.send_command("show ip interface brief")
    print(output)
    ssh_connection.disconnect()




