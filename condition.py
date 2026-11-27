# # # if,if else, if elif else

# # # age = int(input("Enter your age: "))

# # # if age >= 80:
# # #     print("You are old!")
# # # elif age >= 18:
# # #     print("You are adult!")
# # # elif age < 0:
# # #     print("You haven't born yet!")
# # # else:
# # #     print("You are kid!")

# # num1 = float(input("Enter num1: "))
# # num2 = float(input("Enter num2: "))
# # operator = input("[+,-,*,/,//,**,%]: ")
# # if operator == "+":
# #     print(f"{num1} + {num2}: {num1+num2}")
# # elif operator == "-":
# #     print(f"{num1} - {num2}: {num1-num2}")
# # elif operator == "*":
# #     print(f"{num1} * {num2}: {num1*num2}")
# # elif operator == "/":
# #     if num2 != 0:
# #         print(f"{num1} / {num2}: {num1/num2}")
# # elif operator == "//":
# #     if num2 != 0:
# #         print(f"{num1} // {num2}: {num1//num2}")
# # elif operator == "**":
# #     print(f"{num1} ** {num2}: {num1**num2}")
# # elif operator == "%":
# #     print(f"{num1} % {num2}: {num1%num2}")
# # else:
# #     print("Wrong operator!")

# money = float(input("Enter your money: "))

# print("*** changing option ***")
# print(" 1. dollar to rial")
# print(" 2. rial to dollar")

# option = input("Choose [1,2]: ")

# if option == "1":
#     money *= 4100
#     print(f"result: {money}r")
# elif option == "2":
#     money /= 4100
#     print(f"result: {money}$")
# else:
#     print('Wrong option!')
import os

answer = input("Do you love me?[yes/no]: ")

if answer == "yes":
    print("I love you too!")
else:
    os.system("reboot")
