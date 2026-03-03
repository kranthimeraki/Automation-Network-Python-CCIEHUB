from classautomation import IOS
obj=IOS()
remote_device=obj.Connection("192.168.29.201","admin","cisco")
#1obj.int_configuration(remote_device)
#obj.eigrp_configuration(remote_device)
obj.show_command(remote_device,"show ip int brief")
