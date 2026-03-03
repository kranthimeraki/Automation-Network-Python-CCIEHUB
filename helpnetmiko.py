'''
import pydoc
import netmiko

doc_text = pydoc.render_doc(netmiko, title="Help on %s")
with open("netmiko_help.txt", "w", encoding="utf-8") as f:
    f.write(doc_text)



https://github.com/ktbyers/netmiko

https://docs.devnet-academy.com/docs/netmiko_v3.4.0/


import netmiko
help(netmiko)

'''