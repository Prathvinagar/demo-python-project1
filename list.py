#Lists are used to store multiple items in a single variable.
#Lists are one of 4 built-in data types in Python used to store collections of data, the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.
#Lists are created using square brackets:3
#Allow Duplicates-Since lists are indexed, lists can have items with the same value:


mylist = ["apple", "banana","banana", "cherry","potate","ladyfinger","onion",34,True]

print(mylist)
print(type(mylist))
print(mylist[-4])
#Range of Indexes
print(mylist[2:4]) 
print(mylist[:3])
#change item value
mylist[1] = "orange"
print(mylist)

mylist[2:4] = ["grapes", "pomogranet"]
print (mylist);

#Add item in list
mylist.append("cricket")
print(mylist) 

#insert item at specific index

mylist.insert(1,"bluerberry")
print(mylist)


#extend list 
mydata = ["vollyball","tennis","football"]
mylist.extend(mydata)
print(mylist)

# remove list 
mylist.remove(34)
print(mylist)

#remove list at specific index
mylist.pop(2)
print(mylist)

#loop

for x in mylist:
    print(x)