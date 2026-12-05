import threading 
import time 
import datetime

class timing:
    def __init__(self,name):
        self.name =name
        self.cookingtime=datetime.datetime.now()
    def boiling_water(self):
        print(f"{self.name} is boiling water")
        time.sleep(3)
        print(f"{self.name} has boiled water")
        time.sleep(3)
        print(f"{self.cookingtime.strftime('%d-%m-%y')}")
t1 = timing("April")

time1= threading.Thread(target=t1.boiling_water)
time1.start()
time1.join()

class Person:
    def __init__(self,age):
        self.setAge(age)
    def getAge(self):
        return self.age
    def setAge(self,value):
        if value<0:
            raise ValueError("age cannot be negetive")
        self.age=value

p = Person(35)
p.setAge(24)
print(p.getAge())

class Product:
    def __init__(self,price):
        self.price=price
    def getPrice(self):
        return self.price
    def setPrice(self,value):
        if value<0:
            raise ValueError("cant be negetive")
        self.price=value
P1= Product(75)
P1.setPrice(101)
print(P1.getPrice())

try:
    result = 10 / 0
    print(result)
except Exception as  e:
    print(f"some thing went wrong : {e}")

try:
    age = int(input("enter your age"))
    print(f"your age next year will be {age + 1}")
except Exception as e:
    print(f"something went wrong: {e}")
