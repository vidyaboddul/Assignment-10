# Class to represent an Employee
class Employee:

    # Constructor to initialize employee name and salary
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Method to display employee details
    def display_details(self):
        print("Employee Name :", self.name)
        print("Salary        : ₹", self.salary)

    # Method to increase salary
    def give_raise(self, amount):
        self.salary += amount
        print("Salary increased by ₹", amount)
        print("New Salary : ₹", self.salary)

    # Method to calculate yearly bonus (10% of current salary)
    def yearly_bonus(self):
        return self.salary * 0.10


# Creating an Employee object
employee1 = Employee("Rahul Jindam", 50000)

# Displaying employee details
employee1.display_details()

# Giving a salary raise
employee1.give_raise(5000)

# Displaying yearly bonus
print("Yearly Bonus : ₹", employee1.yearly_bonus())