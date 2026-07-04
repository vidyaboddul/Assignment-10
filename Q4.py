# Class to represent a Student
class Student:

    # Constructor to initialize name and marks
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Method to calculate grade
    def calculate_grade(self):
        if self.marks >= 40:
            return "Pass"
        else:
            return "Fail"

    # Method to display student details
    def show_details(self):
        print("Student Name :", self.name)
        print("Marks        :", self.marks)
        print("Grade        :", self.calculate_grade())
        print("--------------------------")


# Creating three student objects
student1 = Student("Rahul", 85)
student2 = Student("Priya", 55)
student3 = Student("Amit", 32)

# Displaying details and grades
student1.show_details()
student2.show_details()
student3.show_details()