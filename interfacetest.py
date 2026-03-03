output='''Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
R2.cisco.com     Gig 0/1           124              R B             Gig 0/1'''
print(output)
print(type(output))
output=output.splitlines()
print(output)
print(type(output))



# The splitlines() method in Python is a built-in string function that splits a multi-line string into a list of lines