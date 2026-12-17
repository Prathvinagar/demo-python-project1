def myfun ():
    print("i love my country")
myfun()


def myFun1(name):
    print("i love " + name)

myFun1("india")    



# multiargument

def myFun2(fname, lname):
    print("my first name is ", fname ,"my last name is " ,lname )



myFun2("prathvi" , "nagar")


# Arbitrary Arguments - *args
# If you do not know how many arguments will be passed into your function, add a * before the parameter name.

# This way, the function will receive a tuple of arguments and can access the items accordingly:


def multiArg(*num):
    print(num)


multiArg(1,2,3,4,5,6,7,8,9,10)

def multiArg(num,*no):
    print(num,no)


multiArg(1,2,3,4,5,6,7,8,9,10)


# function inside function

def myfunout():
    x=50
    def innerfun():
     
     print(x)    
    innerfun()

myfunout()  

# global scop

x = 300

def myfunc():
  print(x)

myfunc()

print(x)

# If you operate with the same variable name inside and outside of a function, Python will treat them as two separate variables, one available in the global scope (outside the function) and one available in the local scope (inside the function):

x = 300

def myfunc():
  x = 2
  print(x)

myfunc()

print(x)

# global keyword 
x=200
def myfunc():
  global x
  x = 300

myfunc()

print(x)


# DECORATER. - Decorators let you add extra behavior to a function, without changing the function's code.

# A decorator is a function that takes another function as input and returns a new function.

def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Hello Sally"

print(myfunction())



# Lambda Functions
# A lambda function is a small anonymous function.

# A lambda function can take any number of arguments, but can only have one expression.


x = lambda a : a + 10
print(x(5))


x = lambda a, b : a * b
print(x(5, 6))


# Recursion is when a function calls itself.

# Recursion is a common mathematical and programming concept. It means that a function calls itself. This has the benefit of meaning that you can loop through data to reach a result.

# The developer should be very careful with recursion as it can be quite easy to slip into writing a function which never terminates, or one that uses excess amounts of memory or processor power. However, when written correctly recursion can be a very efficient and mathematically-elegant approach to programming.


def countdown (n):
   if n ==10:
      print("Done")
   else:
      print(n)
      countdown(n+1)

countdown(0)