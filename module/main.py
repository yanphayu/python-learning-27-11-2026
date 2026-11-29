# import greeting

# greeting.say_hello()
# greeting.say_goodbye()
# greeting.welcome("Yu")
# greeting.thank_you("Yu")

# from greeting import say_hello,welcome

# say_hello("Yu")
# welcome("Yu")

# say_goodbye() # NameError: name 'say_goodbye' is not defined

# import greeting as g

# g.say_hello()
# g.say_goodbye()

# from greeting import say_hello as hello , say_goodbye as goodbye

# hello()
# goodbye()

# import math as m,random as r

# print('='*40)
# print(f"m.sqrt(144) = {m.sqrt(144)}")
# print(f"m.pi = {m.pi}")

# print('='*40)
# print(f"r.randint(50) = {r.randint(1,50)}")
# print(f"r.choice([\"hong\",\"heng\",\"houng\"]) = {r.choice(["hong","heng","houng"])}")

# Format	Meaning
# %d	    Day
# %m	    Month
# %Y	    Year
# %H	    Hour (24-hour)
# %M	    Minute
# %S	    Second
# %A	    Full weekday name

# import datetime as dt

# now = dt.datetime.now()
# today = dt.date.today()

# print(now)
# print(now.time())
# print(today)
# print(now.strftime("%d-%m-%y"))
# print(now.strftime("%H:%M:%S"))
# print(now.strftime("%A"))

# បង្ហាញថ្ងៃបច្ចុប្បន្នជា DD-MM-YYYY។
# បង្ហាញម៉ោងបច្ចុប្បន្នជា HH:MM:SS។
# បង្ហាញឈ្មោះថ្ងៃ (Monday, Tuesday...)។
# បង្ហាញឆ្នាំបច្ចុប្បន្ន។

# now = dt.datetime.now()

# print('='*25)
# print("1. Current Date")
# print("2. Current Time")
# print("3. Today's Day ")
# print("4. Current year")

# op = input("Choose: ")

# match op:
#     case "1":
#         print(now.strftime("%d-%m-%Y"))
#     case "2":
#         print(now.strftime("%H:%M:%S"))
#     case "3":
#         print(now.strftime("%A"))
#     case "4":
#         print(now.strftime("%Y"))

# import os

# print(os.getcwd())
# print(os.listdir())
# print(os.listdrives())
# # print(os.mkdir("test_os"))
# print(f'os.path.exists("test_os") = {os.path.exists("test_os")}')
# print(f'os.path.join("test_os","test_os.txt") = {os.path.join("test_os","test_os.txt")}')

# print(os.makedirs("student",exist_ok=True))
# print(open(os.path.join("student","student.txt"),'w'))
