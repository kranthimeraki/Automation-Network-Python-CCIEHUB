from netmiko import ConnectHandler
class IOS:
    def Connection(self,host_address,username, password,device="cisco_ios"):
        ssh_connection=ConnectHandler(host=host_address,username=username,password=password,device_type=device)
        print(f"connection has been established with device {host_address}")
        return ssh_connection

    def int_configuration(self,remote_device):
        int_name=input("enter the interface name")
        ip_address=input("enter the ip address")
        subnet_mask=input("enter the subnet mask")
        description=input("enter the interface description")
        int_config=[f"int {int_name}",f"ip address {ip_address} {subnet_mask}",f"description {description}"]
        remote_device.send_config_set(int_config)

    def eigrp_configuration(self,remote_device):
        as_number=input("enter the as number")
        network_address=input("enter the network address")
        eigrp_configure=[f"router eigrp {as_number}",f"network {network_address}"]
        remote_device.send_config_set(eigrp_configure)

    def show_command(self,remote_device,command):
        output=remote_device.send_command(command)
        print(output)

