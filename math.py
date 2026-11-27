import math

print(math.e)
print(math.pi)
print(math.sqrt(9))
print(math.ceil(1.5))  # round up
print(math.floor(1.9))  # round down

print("***** Area of circle *****")
radius = float(input("Enter radius of circle: "))
area = math.pi * pow(radius, 2)
print(f"The area of the circle is: {round(area, 2)}cm^2")
