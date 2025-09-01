# Assignment 1: Smartphone class with inheritance

class Smartphone:
    def __init__(self, brand, model, storage_gb, battery_percent):
        self.brand = brand
        self.model = model
        self.storage_gb = storage_gb
        self.battery_percent = battery_percent

    def make_call(self, number):
        if self.battery_percent > 0:
            print(f"Calling {number} from {self.brand} {self.model}...")
            self.battery_percent -= 1
        else:
            print("Battery dead. Please charge your phone.")

    def charge(self, amount):
        self.battery_percent += amount
        if self.battery_percent > 100:
            self.battery_percent = 100
        print(f"Charging... Battery is now {self.battery_percent}%")

# Inherited class with extra functionality
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage_gb, battery_percent, cooling_system):
        super().__init__(brand, model, storage_gb, battery_percent)
        self.cooling_system = cooling_system

    def play_game(self, game_name):
        if self.battery_percent > 10:
            print(f"Playing {game_name} on {self.brand} {self.model} with {self.cooling_system} cooling.")
            self.battery_percent -= 10
        else:
            print("Battery too low to play games!")

# Assignment 2: Polymorphism Challenge

class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

# Function to demonstrate polymorphism
def travel(vehicle):
    vehicle.move()

# Testing Assignment 1
print("=== Smartphone Tests ===")
phone = GamingSmartphone("XPhone", "GamerX", 256, 50, "Liquid Cooling")
phone.make_call("123-456-7890")
phone.play_game("Speed Racer")
phone.charge(30)
print()

# Testing Assignment 2
print("=== Polymorphism Tests ===")
car = Car()
plane = Plane()

travel(car)   # Output: Driving 🚗
travel(plane) # Output: Flying ✈️
