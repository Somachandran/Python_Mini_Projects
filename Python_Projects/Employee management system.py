#Employee management system
class employee:
  def emp_details(self,name,age):
    self.name = name
    self.age = age
    print("Employee Name:","Ram")
    print("Employee Age:",self.age)
from abc import ABC, abstractmethod
class payment(ABC):
  @abstractmethod
  def pay(self):
    pass
class gpay(payment):
  def pay(self):
    print("Payment was made in Gpay..")
class salary(employee,gpay):
  def sal(self):
    self.amt = 50000
    print("Salary:",self.amt)
emp = salary()
emp.sal()
emp.emp_details("edgf",45)
emp.pay()