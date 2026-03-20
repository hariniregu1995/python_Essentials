import re
txt = "The rain in Spain stays mainly in the  45 plain"
x = re.findall("\d", txt)
print(x)
# if x:
#     print("Yes, there is at least one match!")
# else:
#     print("No match")