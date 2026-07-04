class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)


# Creating two objects
car1 = Car("Toyota", "Corolla")
car2 = Car("Honda", "Civic")

# Calling the method for both objects
car1.display_info()
print()  # Blank line for readability
car2.display_info()