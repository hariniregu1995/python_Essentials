#List in Python
#List is a collection which is ordered and changeable. Allows duplicate members.

#Creating a List
myDevices=["Laptop", "Smartphone", "Tablet","Laptop"]
print(type(myDevices[0]))
a=10
print(type(a))
#Accessing List Items
# print(myDevices[2])
# print(myDevices[3]) 
#Negative indexing
# print(myDevices[-1]) # last item
# print(myDevices[-2]) # second last item
# list2=[1, 2, 3, 4, 5]
# list3=["Router", 99.99, True, [1, 2, 3]]
# print(list3)
list2=["Router", "Switch", "Firewall"]
# list2[1]="Access Point"
# print(list2)
# list2[2]="Load Balancer"
# print(list2)
list2[1:2]="Access Point", "Switch"
print(list2)

list2.insert(3,"Load Balancer")
print(list2)

list2.append("Access Point")
print(list2)
list3=["ip_address", "port"]
list2.extend(list3)
print(list2)
list2.remove("Access Point")
print(list2)
list2.pop(3)
print(list2)
 