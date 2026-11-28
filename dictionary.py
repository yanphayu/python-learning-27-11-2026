# dictionary is variable that store data with key and value.

student = {
    "id": 101,
    "name": "Yan Phayu",
    "dob": "10-10-2005"
}
print('-'*20)
for key in student:
    print(f"key: {key}")

print('-'*20)
for value in student.values():
    print(f"value: {value}")

print('-'*20)
for key,value in student.items():
    print(f"{key}->{value}")

print('-'*20)
print(student)
print(student.values())
print(student.items())
print(student.get("name"))
print(student['name'])
