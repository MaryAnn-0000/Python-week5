class Vehicle:
    def move(self):
        print("The vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("car - Driving ")

class Plane(Vehicle):
    def move(self):
        print("plane - Flying ")

class Boat(Vehicle):
    def move(self):
        print("boat - Sailing ")

# Demonstrating polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # Each class defines move() differently
