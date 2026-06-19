from abc import ABC,abstractmethod
class payment(ABC):#Parent class
  @abstractmethod
  def pay(self):#abstration
    pass
class upi(payment):#Child class
  def pay(self):#polymorphism
    print("Paid using UPI")
class creditCard(payment):#Child class
  def pay(self):#polymorphism
    print("Paid using Credit Card")
p1 = upi()
p2 = creditCard()
p1.pay()#object
p2.pay()