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
print(len(let))
print(let)