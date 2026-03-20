# age=15
# if(age>=18):
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote.")

# age=int(input("Enter your age: "))
# if (age>=18):
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote.")
# is_logged_in=False
# if is_logged_in:
#     print("Welcome back!")
# else:
#     print("Please log in to continue.")

# xx=10
# y=5
# if xx>y:
#     print("x is greater than y")
# elif xx==y:
#     print("x is equal to y")
# elif xx<y:
#     print("x is less than y")
# else:
#     print("x is less than y")

# a=33
# b=200
# if b>a:
#     pass

num=10
match num:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    # case 10:
    #     print("Ten")
    case _:
        print("Number not found")
day="Tuesday55"
match day:
    case "Monday45":
        print("Start of the week")
    case "Friday":
        print("End of the week")
    case _:
        print("Midweek")