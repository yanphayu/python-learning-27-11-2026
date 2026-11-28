# Class Members in Python
# 
# 1. Attributes (Variables / Data Members)
#    - Class Attribute
#    - Instance Attribute (self)
# 
# 2. Methods (Functions / Member Functions)
#    - Instance Method (self)
#    - Class Method (@classmethod, cls)
#    - Static Method (@staticmethod)

class Student:

    student_course = "unknown"

    def __init__(self):
        self.student_id = "unknown"
        self.student_name = "unknown"

    def input_student(self):
        self.student_id = input("Enter student's id: ")
        self.student_name = input("Enter student's name: ")
    
    def output_student(self):
        print(f"Student's id: {self.student_id}")
        print(f"Student's name: {self.student_name}")
        print(f"Student's course: {Student.student_course}")

    @classmethod
    def chnage_course(cls,course):
        if course not in ["C++","C","C#"]:
            cls.student_course = course
        else: 
            print("Invalid course!")

    @staticmethod
    def greet():
        print("Welcome to our class!")

    @classmethod
    def greeting(cls):
        print(f"Welcome to class {cls.student_course}!")

s1 = Student()
s2 = Student()

# print(s1.__dict__)
# print(s2.__dict__)
# print(Student.__dict__["student_course"])

# Student.chnage_course("C")
# Student.student_course = "Javascript"
# s1.student_course = "Javascript"
Student.chnage_course("Python")

Student.greet()
Student.greeting()

# print(s1.__dict__)
# print(s2.__dict__)
# print(Student.__dict__["student_course"])

print('='*30)
s1.input_student()
s2.input_student()

print('='*30)
s1.output_student()
s2.output_student()