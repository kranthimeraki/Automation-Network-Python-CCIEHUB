from netmiko import ConnectHandler
class IOS:
    def __init__(self):
        self.host_address=input("enter the host address")
        self.user=input("enter the username")
        self.password=input("enter the password")

    def Connection(self):
        self.ssh_connection=ConnectHandler(host=self.host_address,
                                      username=self.user,
                                      password=self.password,
                                      device_type="cisco_ios")
        print(f" Connection has been established with device {self.host_address}")

    def int_configuration(self):
        int_name=input("enter the interface name to configure:")
        ip_address=input("please enter the ip address: ")
        subnet_mask=input("please enter the subnet mask: ")
        description=input("enter the description")
        int_config=[f"int {int_name}",f"ip address {ip_address} {subnet_mask}"]
        self.ssh_connection.send_config_set(int_config)

    def eigrp_configuration(self):
        eigrp_configure=["router eigrp 400", "network 40.0.0.0"]
        self.ssh_connection.send_config_set(eigrp_configure)
    
    def show_command(self,command):
        output=self.ssh_connection.send_command(command)
        print(output)
