from netmiko import ConnectHandler
from ipaddress import ip_address, IPv4Address
def is_validipv4(address):
    try:

        IPv4Address(address)
        return True
    except:
        return False
int_name=input("Please enter the interface name")
ip_add=input("Please enter the valid IP Address")
ip_subnet_mask=input("Please enter the subnet mask")

if is_validipv4(ip_add):
    if IPv4Address(ip_add).is_private:
        print("it is an valid ip address and can be configure in the LAN Network")
        ssh=ConnectHandler(host="192.168.29.201",
                               username="admin",
                               password="cisco",
                               device_type="cisco_ios")
        command_set=[f"int {int_name}",f"ip address {ip_add} {ip_subnet_mask}","description configured by Python"]
        ssh.send_config_set(command_set)
        print("Interface Configured!")
    else:
        print("It is a valid but not private ip address")
else:
    print("Either its not a valid ip")
        