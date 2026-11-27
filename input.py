# input(): a input function, return value as string

name = input("What is your name?: ")
age = int(input("How old are you?: "))
age = age + 1
print(f"Hello {name}!")
print(f"You are {age} years old.")

print("Calculate retangle area.")
length = float(input("Enter length: "))
width = float(input("Enter width: "))
area = length * width
print(f"Retangle area : {area}cm")

print("Shopping cart program.")
item = input("Which item would you like?: ")
price = float(input("What is the price?: "))
quantity = int(input("How many would you like?: "))
total = price * quantity

print(f"You have bought {quantity} x {item}/s")
print(f"A {item} cost ${price}")
print(f"Total is ${total}")
