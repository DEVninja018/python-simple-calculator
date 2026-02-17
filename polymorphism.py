class Car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

def move(self):
    print("Drive")

class Bike:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

def move(self):
    print("Ride")

class Plane:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

def move(self):
    print("Fly")

car1=Car("Ford","Mustang")
bike1=Bike("Yamaha","R15V4")
plane1=Plane("Boeing","747")

for x in (car1,bike1,plane1):
    x.move()