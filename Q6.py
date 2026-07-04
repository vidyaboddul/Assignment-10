# Class to represent a Mobile Phone
class MobilePhone:

    # Constructor to initialize brand, model, and battery percentage
    def __init__(self, brand, model, battery_percentage):
        self.brand = brand
        self.model = model
        self.battery_percentage = battery_percentage

    # Method to charge the phone
    def charge(self, percent):
        self.battery_percentage += percent

        # Battery should not exceed 100%
        if self.battery_percentage > 100:
            self.battery_percentage = 100

        print("Phone charged by", percent, "%")

    # Method to use the phone
    def use_phone(self, minutes):
        battery_used = minutes // 10  # 1% battery used for every 10 minutes

        if battery_used <= self.battery_percentage:
            self.battery_percentage -= battery_used
            print("Phone used for", minutes, "minutes.")
        else:
            print("Battery is too low!")

    # Method to display phone status
    def show_status(self):
        print("Brand   :", self.brand)
        print("Model   :", self.model)
        print("Battery :", self.battery_percentage, "%")
        print("--------------------------")


# Creating a MobilePhone object
phone1 = MobilePhone("Samsung", "Galaxy S24", 80)

# Displaying initial status
phone1.show_status()

# Using the phone
phone1.use_phone(30)

# Displaying updated status
phone1.show_status()

# Charging the phone
phone1.charge(15)

# Displaying final status
phone1.show_status()