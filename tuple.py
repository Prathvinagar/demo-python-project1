#Tuple
#Tuples are used to store multiple items in a single variable.
#Tuple is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Set, and Dictionary, all with different qualities and usage.
#A tuple is a collection which is ordered and unchangeable.
#Tuples are written with round brackets*.
#Tuple items are ordered, unchangeable, and allow duplicate values.
#Tuple items are indexed, the first item has index [0], the second item has index [1] etc.

mytuple = ["cricket", "tennis" , "Football" , "Racing" , "kabbadi" , "Hockey", "tennis"]

print(mytuple)
print(mytuple[1])
print(mytuple[-1])
print(len(mytuple))
#Range
print(mytuple[1:3])
print (mytuple[2:])
print(mytuple[-2:-2])


#check item is existed or not 

thistuple = ["batman" , "spiderman" , "superman", "thanos","hulk"]
if "batman" not in thistuple:
    print("I love 'batmann' ")
else:
    (print("I love 'spiderman' "))

#Update tuple
#tuples1 =  ("apple", "banana", "cherry")
#y = list(tuples1)
#y[1] = "orange"
#x = tuples1(y)
#print(x)

#thisstuple = ("apple", "banana", "cherry")

# Convert tuple into list

#y = list(thistuple)

# Add new item
#y.append("orange")

# Convert list back into tuple
#thisstuple = tuple(y)
#print(thisstuple)

#remove element

thistuple1 = ("apple", "banana", "cherry")
z = list(thistuple1)
z.remove("apple")
thistuple1 = tuple(z)
print(thistuple1)




dataTuple= ["java","Python","c++","React"]
(a,b,c,d) = dataTuple
print(a)
print(b)

#Using Asterisk* If the number of variables is less than the number of values, you can add an * to the variable name and the values will be assigned to the variable as a list:

(e, *f) = dataTuple
print(f)

#loop
dataTuple= ["java","Python","c++","React"]
for i in range (len(dataTuple)):
    print(i,dataTuple[i])

    #join tuples  multiple

    sum =[1,2,3]
    sum1 = [4,5,6]
    mysum = sum*2
    print(sum+sum1)
    print(mysum)