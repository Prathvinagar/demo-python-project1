#1. Variables & Data Types: Create variables of different data types and print their types using type().
x="prathvi"
print(type(x))

y=89
print (type(y))

z=1.78
print(type(z))

p= True
print(type(p))

2#2. Input / Output: Take two numbers from the user and perform addition, subtraction, multiplication, and division.

add = 1
add2 = 2

print (add+add2)

sub = 50
sub2 = 20

print(sub - sub2)

#string conversion
x = 90
y =  str(x)
print (type(y))

x = 20
y = 30
z = str(x+y)
print(z)
print (type(z))

x = "prathvi"
y = "prathvi@gmail.com"
z = "30"

print ("my name is", x , "my email id is" , z , "I am" , z, "year old")

b = 4
d = 10.50 
e =b+d
print(e)
print(type(e))

#relationship operator

a= 20 
b =10

print(a==b)
print(a<=b)
print(a>=b)
print(a!=b)
print(a>b)
print(a<b)


#assignment operator
a=5
b= 10
c = 20

a += 5 
b -= 5
c *= 6

print("The value of a is:", a)
print("The value of b is:", b)
print("The value of c is" ,c)

# Logical Operator

a =50 
b = 70
c = 40

print (a>b and c <a)
print (b >a or c < a)
