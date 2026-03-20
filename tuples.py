devices=("router", "switch", "firewall")
print(devices[1])
print(len(devices))
# devices[3]="access point"
# print(devices)
updated_devices=list(devices)
updated_devices[1]="access point"
devices=tuple(updated_devices)
print(devices)
updated_devices.append("load balancer")
devices=tuple(updated_devices)
print(devices)
