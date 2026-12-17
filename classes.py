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