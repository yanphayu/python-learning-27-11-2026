# Exception Handling (ការគ្រប់គ្រងកំហុស) 
# គឺជាវិធីសាស្ត្រដែលប្រើសម្រាប់គ្រប់គ្រង Error 
# ដែលកើតឡើងនៅពេល Program 
# កំពុងដំណើរការ (Runtime) 
# ដើម្បីកុំឱ្យ Program បញ្ឈប់ដំណើរការដោយមិនបានគ្រប់គ្រង។

# example
# a = 10
# b = 0
# print(a / b)
# ZeroDivisionError: division by zero

print(dir(Exception))

# syntax
# try:
#   // code
# except:
#   // handle error
print("="*20)
try:
    a = 10
    b = 0
    print(a / b)
except:
    print("error!")

# else ដំណើរការនៅពេលគ្មាន Exception កើតឡើងក្នុង try។

# syntax
# try:
#     # code
# except:
#     # handle error
# else:
#     # no error

print("="*20)
try:
    a = 10
    b = 10
    print(a / b)
except:
    print("error!")
else:
    print("No error!")

# finally Code ដែលត្រូវដំណើរការជានិច្ច ទោះបីមាន Error ឬគ្មាន Error ក៏ដោយ។
# syntax
# try:
#     # code
# except:
#     # handle error
# finally:
#     # work even error or no error
print("="*20)
try:
    a = 10
    b = 0
    print(a / b)
except Exception as e:
    print("error!: ",e)
finally:
    print("Code finished!")

# raise ប្រើសម្រាប់បង្កើត Exception 
# ដោយខ្លួនឯង (Manually Raise an Exception)។
# syntax
# raise ValueError("...")

print("="*20)
try:
    if int(input("Enter age: ")) < 18:
        raise ValueError("You are too kid!")
except ValueError as e:
    print(e)

print("="*20)
if int(input("Enter age: ")) < 18:
    raise ValueError("You are too kid!")
