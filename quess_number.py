import random

random.seed()

number = random.randint(1, 10)
quess = -1

while number != quess:
    quess = int(input("quess number[1-10]: "))

    if quess > number:
        print("too high")
    if quess < number:
        print("too low")
else:
    print("you win")

# for n in range(1,6):
#     quess = int(input("quess number[1-10]: "))

#     if quess > number:
#         print("too high")
#     elif quess < number:
#         print("too low")
#     else:
#         print("you win")
#         break


# if quess != number:
#     print("you lose")
