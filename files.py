# file=open("file.txt","a")
# # file.write("This is my first file handling program")
# # data=file.read()
# # print(data)
# file.write("\n WElcome students\n")
# file.close()

# name=input("Enter your name: ")
# age=int(input("Enter your age: "))

# with open("file.txt","a") as file:
#     file.write(f"Name: {name}\n")
#     file.write(f"Age: {age}\n")

# print("Data has been written to the file.")


# with open("devices.txt","r") as file:
#     devices=file.readlines()

# for ip in devices:
#     print("connecting to",ip.strip())


# device_ip="192.168.0.15"
# config_data="""
# hostname Router1
# interface GigabitEthernet0/0
# ip address 192.168.0.1 255.255.255.0"""

# filename=device_ip +"_backup.txt"
# with open(filename,"w") as file:
#     file.write(config_data)

# print(f"Configuration data has been saved to {filename}.")

# result="ping to 192.168.1.12 successful"
# with open("ping_results.txt","a") as file:
#     file.write(result + "\n")

# print("Ping result has been saved to ping_results.txt")


# with open("commands.txt","r") as file:
#     commands=file.readlines()

# for command in commands:
#     print("Executing:",command.strip())



with open("devices.txt","r") as file:
    devices=file.readlines()

for ip in devices:
    ip=ip.strip()

    if ip.endswith("1"):
        with open("success.txt","a") as success:
            success.write(f"Successfully connected to {ip}\n")
    else:
        with open("failure.txt","a") as failure:
            failure.write(f"Failed to connect to {ip}\n")















  












