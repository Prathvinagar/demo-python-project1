# Create a Class
# To create a class, use the keyword class:

class myClass:
 x=5
print(myClass) 


# Create Object
# Now we can use the class named MyClass to create objects:


p1 = myClass()
print(p1.x)



# The pass Statement
# class definitions cannot be empty, but if you for some reason have a class definition with no content, put in the pass statement to avoid getting an error.

class person:
 pass


# in_it method

class person:

 def __init__(self ,name,age):
     self.name = name
     self.age = age


p2 = person("prathvi" , 25)

print(p2.name)
print(p2.age)


# modify properties of objects

class person1:
 
 
 def __init__(self,name, age):
     
      self.name= name
      self.age = age

per = person1("chandan", 30)     
per.name = "shubham"
del per.age
print(per.name)


# Class Properties vs Object Properties
# Properties defined inside __init__() belong to each object (instance properties).

# Properties defined outside methods belong to the class itself (class properties) and are shared by all objects:


class person2:
  
#   class properties
  email = "p@gmail.com"

  def __init__(self,name):
    # object properties
    self.name = name

p3 = person2("ajay")
# modifying class properties
person2.email = "prathvi@gmail.com"
print(p3.name)
print(person2.email)


# method of class


class calculator:
   def add(self,a,b):
     return a+b

   def multiple(self,a,b):
     return 5*5
  
cal= calculator()
print(cal.add(5, 5))

print(cal.multiple(5, 5))


# method of acessing object


class Obj:

  def __init__(self,name,age):
    self.name = name
    self.age = age

  def obj2(self):
    # modifying age
    # self.age = 25 
    return f"{self.name} is {self.age} years old"



data= Obj("prathvi" , 28)
print(data.obj2())

# Magic methods are special methods whose names start and end with double underscores, l
# ike __init__() and __str__(). Because of the double underscores, they are also called dunder methods (short for "double underscore").
 

class PersonData:
  def __init__(self, name):
    self.name = name

  def __str__(self):
    return f"PersonData: {self.name}"

p5 = PersonData("Emil")
print(p5)

# INHERITANCE METHOD

class parent:
   def house(self):
     print("this is my house")

class child(parent):
    def car(self):
      print("this is my car")     

obj = child()      
obj.house()
obj.car()




# Add __init__ method in class
# 

class Parent:

    def __init__(self, name):
        self.name = name
        print("Parent constructor called")


class Child(Parent):

    def __init__(self, name, age):
        self.age = age
        super().__init__(name)
        print("Child constructor called")


obj = Child("Prathvi", 28)

print(obj.name)
print(obj.age)

# What is super()?
# super() allows the Child class to access methods of its Parent class.
# if we no use super ;- Because we did not call the Parent's __init__() method. So self.name was never initialized.

# - Parent has an __init__() method.
# - It stores the name.
# - Child inherits from Parent.
# - Child has its own __init__().
# - self.age = age stores the child's age.
# - super().__init__(name) calls the Parent class constructor.


# Polymorphism in Python

# In simple words, the same method name can perform different tasks depending on the object.

# Let's understand with simple examples.

class a:
   def start(self):
      print("car is start")


class b:
   def start(self):
      print("bike is start")



car = a() 
bike =b()

car.start()
bike.start()




# Encapsulation method 

class person:
   def __init__(self,name,age):
      self.name = name
      self.__age = age 

#    for using the age in when it is Private Property value 
   
   def get__age(self):
      return self.__age

p= person("prathvi",25)      
print(p.name) 
print(p.get__age())




class personData:
   def __init__(self,name,address):
      self.name = name
      self.__address = address

   def get__address(self):
      return self.__address


   def set__address(self,adress):
      if adress != "sch no 71":
       self.__address = adress

      else:
         print("Adress is not change")



p2=personData("parth" ,"sch no 71")
print(p2.name)
print(p2.get__address())

p2.set__address("sch no 54")
print(p2.get__address())

 

# INNER CLASSES 
# 
# 
class Company:

    def __init__(self, company_name):
        self.company_name = company_name

    class Employee:

        def __init__(self, employee_name, salary):
            self.employee_name = employee_name
            self.salary = salary

        def show_details(self):
            print("Employee:", self.employee_name)
            print("Salary:", self.salary)


company = Company("Google")

emp = Company.Employee("Prathvi", 50000)

print(company.company_name)
emp.show_details()


# Accessing outer class from inner class


class outer:
    def __init__(self,name):
      self.name = name

    class inner:
   
     def __init__(self,outer):
      self.outer = outer

     def display (self):
      print(self.outer.name)


obj = outer("aarav")
obj1 = outer.inner(obj)
obj1.display()

