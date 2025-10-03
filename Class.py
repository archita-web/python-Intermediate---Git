class marks:
    def __init__(self, math, science, english, hindi, SST):
        self.math = math
        self.science = science
        self.english = english
        self.hindi = hindi
        self.SST = SST

    def display(self):
        print("math:", self.math)
        print("science:", self.science)
        print("english:", self.english)
        print("hindi:", self.hindi)
        print("SST:", self.SST)

value = marks(90, 85, 88, 92, 80)
value.display()
print("Total marks:", value.math + value.science + value.english + value.hindi + value.SST)

# Static and Class Methods
class student:
    def __init__(self, name, subject, roll_no):
        self.name = name
        self.subject = subject
        self.roll_no = roll_no

    @staticmethod      
    def display_info(student):
        print("Name:", student.name)
        print("Subject:", student.subject)
        print("Roll No:", student.roll_no)

    @classmethod
    def display(cls):
        print("Name:", cls.name)
        print("Subject:", cls.subject)
        print("Roll No:", cls.roll_no)
student("John", "Math", 10)
student.display_info(student("John", "Math", 10))
student.display()
