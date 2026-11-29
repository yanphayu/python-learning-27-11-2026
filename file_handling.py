# # File Handling គឺជាការប្រើ Python ដើម្បីធ្វើការជាមួយ File នៅក្នុង Computer។
# # ឧទាហរណ៍៖
# # - Create File — បង្កើតឯកសារ
# # - Read File — អានឯកសារ
# # - Write File — សរសេរទិន្នន័យ
# # - Append File — បន្ថែមទិន្នន័យ
# # - Delete File — លុបឯកសារ

# # file = open("filename.txt", "mode")
# # Mode	Meaning
# # "r"	Read (អាន)
# # "w"	Write (សរសេរ)
# # "a"	Append (បន្ថែម)
# # "x"	Create (បង្កើតថ្មី)
# # "r+"	Read + Write
# # "w+"	Write + Read
# # "a+"	Append + Read

# import os

# append = open("file_handling.txt","a")
# append.write("Hello file handling in python\n")
# append.close()

# # read = open("file_handling.txt","r")
# # print(read.readlines())

# with open('file_handling.txt','r') as lines:
#     for line in lines:
#         print(line.strip())

# if os.path.exists("haha.txt"):
#     os.remove("haha")
# else:
#     print("haha not found")

import os
import sys

while True:
    os.system("cls")
    print("*** STUDENT MANAGEMENT ***")
    print("    1. Add Student        ")
    print("    2. View Student       ")
    print("    3. Search Student     ")
    print("    4. Update Student     ")
    print("    5. Delete Student     ")
    print("    6. Exit system        ")
    print("**************************")

    option = input("Choose 1,2,3,4,5,6: ")

    match option:
        case "1":
            print("\n******* Add Student *******")
            student_id = input("Enter student's ID: ")

            is_duplicate = False

            with open("file_handling.txt",'r') as lines:
                for line in lines:
                    id = line.strip().split(",")[0]
                    if id == student_id:
                        print("ID is duplicate!")
                        is_duplicate = True
                        break

            if not is_duplicate: 
                student_name = input("Enter student's Name: ")
                student_dob = input("Enter student's DOB: ")
                
                file = open("file_handling.txt",'a')
                student = student_id+","+student_name+","+student_dob+"\n"
                if file.write(student):
                    print("Student added!")
                file.close()

        case "2":
            print("\n******* View Student *******")
            with open("file_handling.txt","r") as file:
                print(f"{"ID":<8}{"NAME":<15}{"DOB":>10}")
                print("-"*33)
                for line in file:
                    line = line.strip().split(",")
                    print(f"{line[0]:<8}{line[1]:<15}{line[2]:>10}")

        case "3":
            print("\n******* Search Student *******")
            with open("file_handling.txt","r") as file:
                search = input("Enter the student's name, ID, or date of birth to search: ")
                print(f"{"ID":<8}{"NAME":<15}{"DOB":>10}")
                print("-"*33)
                for line in file:
                    line = line.strip().split(",")
                    if search in line:
                        print(f"{line[0]:<8}{line[1]:<15}{line[2]:>10}")

        case "4":
            print("\n******* Update Student *******")
            with open("file_handling.txt","r") as find, \
                 open("back_up.txt","w") as write:
                search = input("Enter the student's ID to update: ")

                is_found = False

                for line in find:
                    line = line.strip().split(",")
                    if search == line[0]:
                        line[1] = input("Enter student's new name: ")
                        line[2] = input("Enter student's new dob: ")
                        is_found = True

                    student = ",".join(line) + "\n"
                    write.write(student)

            if is_found:
                os.replace("back_up.txt","file_handling.txt")
                print("Student updated!")
            else:
                os.remove("back_up.txt")

        case "5":
            print("\n******* Delete Student *******")
            with open("file_handling.txt","r") as find, \
                 open("back_up.txt","w") as write:
                search = input("Enter the student's ID to update: ")

                is_found = False

                for line in find:
                    line = line.strip().split(",")
                    if search == line[0]:
                        is_found = True
                        continue
                    student = ",".join(line) + "\n"
                    write.write(student)

            if is_found:
                os.replace("back_up.txt","file_handling.txt")
                print("Student deleted!")
            else:
                os.remove("back_up.txt")

        case "6":
            sys.exit()
    input("Press c ko va...")