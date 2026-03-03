import paramiko
from paramiko import SSHClient
import time

Remote_connection=SSHClient()
Remote_connection.set_missing_host_key_policy(paramiko.AutoAddPolicy())
Remote_connection.connect("192.168.29.201",username="admin",password="cisco")
command_list=["show ip int bri\n","show ip route\n","show ip arp\n"]
obj=Remote_connection.invoke_shell()
for command in command_list:
    obj.send(command)
    time.sleep(2)
output=obj.recv(65535).decode()
print(output)


obj.send("conf t\n")
time.sleep(1)
obj.send("int loop 211\n")
time.sleep(1)
obj.send("ip address 1.1.1.1 255.255.255.255\n")
time.sleep(2)
obj.send("description configured by paramiko\n")
time.sleep(2)
output=obj.recv(65535).decode()
print(output)