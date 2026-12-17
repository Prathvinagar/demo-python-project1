#Dictionaries are used to store data values in key:value pairs.

#A dictionary is a collection which is ordered*, changeable and do not allow duplicates.

#As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered


var = {"name":"prathvi","age":25, "adress" :"sch no 71"
}
print(var)
print(var["name"])
print(len(var))

#As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.

#When we say that dictionaries are ordered, it means that the items have a defined order, and that order will not change.

#Unordered means that the items do not have a defined order, you cannot refer to an item by using an index.

#Changeable
#Dictionaries are changeable, meaning that we can change, add or remove items after the dictionary has been created.

#Duplicates Not Allowed
#Dictionaries cannot have two items with the same key:

let = {"name":"prathvi","age":25, "adress" :"sch no 71","age":25
}
print(type(let))
print(len(let))
print(let)
#Get Keys
#The keys() method will return a list of all the keys in the dictionary.

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = thisdict.keys()
y = thisdict.values()
print(x)
print(y)

# add new item the Dict 

thisdict["color"] = "blue"

print(thisdict)


#update the value 

thisdict['year'] = 2000
print(thisdict)


#Get Items
#The items() method will return each item in a dictionary, as tuples in a list.
print(thisdict.items())


if "color" in thisdict:
    print("color is present")

    #remove element - The popitem() method removes the last inserted item (in versions before 3.7, a random item is removed instead):

    thisdict.pop("color")
    print(thisdict)

    #The del keyword removes the item with the specified key name:

    del thisdict["model"]
    print(thisdict)

    #The clear() method empties the dictionary:

    thisdict.clear()
    print(thisdict)

#loop dist - You can loop through a dictionary by using a for loop.

# When looping through a dictionary, the return value are the keys of the dictionary, but there are methods to return the values as well.

loopdist = {"name":"prathvi","age":25, "adress" :"sch no 71"}

for x in loopdist:
    print(x)

    #Print all values in the dictionary, one by one:


#    for x in loopdist:
#        print(loopdist[x])

    #Loop through both keys and values, by using the items() method:

for x, y in loopdist.items():
    print(x,y)    