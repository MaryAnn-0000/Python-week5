# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"Device: {self.brand} {self.model}"

# Child class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)   # Call parent constructor
        self.os = os
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... ")
    
    def install_app(self, app):
        print(f"Installing {app} on {self.os} device ")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S24", "Android", "256GB")
phone2 = Smartphone("Apple", "iPhone 15", "iOS", "128GB")

print(phone1.device_info())   # Inherited from Device
phone1.call("0712345678")     # Unique method
phone2.install_app("WhatsApp")
