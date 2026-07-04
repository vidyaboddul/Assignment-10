# Class to represent a Person
class Person:

    # FIX 1: Added 'self' as the first parameter in the constructor
    def __init__(self, name, age):

        # FIX 2: Used self.name and self.age to create instance variables
        self.name = name
        self.age = age

    # FIX 3: Added 'self' as the parameter for the instance method
    def introduce(self):

        # FIX 4: Corrected the print statement using commas
        print("My name is", self.name, "and I am", self.age, "years old.")


# Creating an object of the Person class
p1 = Person("Rahul", 25)

# Calling the introduce() method
p1.introduce()