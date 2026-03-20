from openpyxl import Workbook
from tuples import updated_devices
wb=Workbook()
ws=wb.active

print(updated_devices)
for i in range(len(updated_devices)):
    ws.cell(row=i+1, column=1).value=updated_devices[i]
wb.save("devices.xlsx")

print("Excel file created successfully.")
