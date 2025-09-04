class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


# Object creation
car1 = Car("Toyota", "Fortuner")
print(car1.details())   # Output: Toyota Fortuner
