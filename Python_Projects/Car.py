#car
class car:
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color
    def display(self):
        print("Car name:",self.brand)
        print("Color:",self.color)
c1 = car("BMW","blue")
c1.display()

#Encapsulation
class bank:
    def __init__(self):
     self.__balance = 10000
    def show_balance(self):
     print(self.__balance)
b = bank()
b.show_balance()
#Abatration
from abc import ABC,abstractmethod
class vehicle(ABC):
  @abstractmethod
  def start(self):
    pass
  
class car(vehicle):
 def start(self):
    print("Car started")
c= car()
c.start()