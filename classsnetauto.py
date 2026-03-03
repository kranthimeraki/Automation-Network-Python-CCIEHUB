from netmiko import ConnectHandler
class IOS:
    def Connection(self,host_address,username,password,device="cisco_ios"):
        ssh_connection=ConnectHandler(host=host_address,
                                      username=username,
                                      password=password,
                                      device_type=device)
        print(f" Connection has been established with device {host_address}")
        return ssh_connection
    def int_configuration(self,remote_device):
        int_name=input("enter the interface name to configure")
        ip_address=input("please enter ip address: ")
        subnet_mask=input("please enter subnet mask: ")
        description=input("enter the description")
        int_config=[f"int {int_name}",f"ip address {ip_address} {subnet_mask}",f"description {description}" ]
        remote_device.send_config_set(int_config)




