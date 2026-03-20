# try:
#     num1=int(input("Enter the first number: "))
#     num2=int(input("Enter the second number: "))

#     result=num1/num2
#     print("The result is:",result)

# except ZeroDivisionError:
#     print("Error: Cannot divide by zero. Please provide a non-zero divisor.")

# except ValueError:
#     print("Error: Invalid input. Please enter valid integers.")

# finally:
#     print("Program execution completed.")

try:
    open("commands.txt", "r")

except PermissionError:
    print("Error: Permission denied. You do not have the necessary permissions to access this file.")