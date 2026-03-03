from netmiko import ConnectHandler
def Execute_show_command(command):
    output=ssh_connection.send_command(command)
    print(output)

device1={"ip":"192.168.29.201",
         "username":"admin",
         "password":"cisco",
         "device_type":"cisco_ios"}

device2={"ip":"192.168.29.202",
         "username":"admin",
         "password":"cisco",
         "device_type":"cisco_ios"}

device_list=[device1,device2]
for device in device_list:
    print(f"Now you are connected with {device["ip"]}")
    ssh_connection=ConnectHandler(**device)

Execute_show_command("show run int g0/0")
'''
Good practical example 👍 (very relevant for network/security automation).
Your code has **3 main problems**. I’ll explain them **simply** and then give you the **correct working code**.

---

## ❌ Problem 1: Syntax error in f-string

### Your line:

```python
print(f"Now you are connected with {device["ip"]}")
```

### ❌ Why error?

* You used **double quotes inside double quotes**
* Python gets confused

### ✅ Fix (use single quotes inside):

```python
print(f"Now you are connected with {device['ip']}")
```

---

## ❌ Problem 2: `ssh_connection` used before it exists

### Your function:

```python
def Execute_show_command(command):
    output = ssh_connection.send_command(command)
    print(output)
```

❌ Problem:

* `ssh_connection` is created **inside the loop**
* But the function is called **outside the loop**
* Python doesn’t know which device’s connection to use

👉 This is called a **scope problem**

---

## ❌ Problem 3: Command runs only once (outside loop)

```python
Execute_show_command("show run int g0/0")
```

❌ This runs only **after the loop ends**, using the **last device only** (or may crash).

---

## ✅ CORRECT & CLEAN VERSION (BEST PRACTICE)

### ✔ Pass `ssh_connection` to the function

```python
from netmiko import ConnectHandler

def execute_show_command(ssh_connection, command):
    output = ssh_connection.send_command(command)
    print(output)

device1 = {
    "ip": "192.168.29.201",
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

for device in device_list:
    print(f"Now you are connected with {device['ip']}")
    ssh_connection = ConnectHandler(**device)
    execute_show_command(ssh_connection, "show run int g0/0")
    ssh_connection.disconnect()
```

---

## 🔍 What happens now (Step-by-step)

1. Loop picks **device1**
2. SSH connection created
3. Command executed
4. Output printed
5. Connection closed
6. Same steps repeated for **device2**

---

## 🧠 Simple Rule to Remember (VERY IMPORTANT)

> **Functions should not depend on outside variables**
> **Always pass what they need as arguments**

---

## 🎯 Interview Tip (Netmiko / Python)

**Q:** Why pass `ssh_connection` to the function?
**A:** To avoid global variables and ensure correct device execution.

---

If you want next:
✅ Error handling (`try/except`)
✅ Run multiple commands
✅ Save output to file
✅ Parallel execution (threads)

Just tell me 🔥

'''