
#Sets are used to store multiple items in a single variable.
#Set is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Tuple, and Dictionary, all with different qualities and usage.
#A set is a collection which is unordered, unchangeable*, and unindexed.


myset ={"iphone" , "samsung" , "nokia" , "karbon", "micromax" , "karbon ", True, 1, 2}
#Duplicate is not allowed
print(myset)
print(len(myset))
print(type(myset))

#Add item in set
myset.add("lenovo")
print(myset)

# ADD SETS - To add items from another set into the current set, use the update() method.

ownnset = {"ipad" , "laptop"}
myset.update(ownnset)

print (myset)

#Add Any Iterable.  - Add set and list

ownset1 = ["tv" , "fridge" , "cooler"]
ownnset.update(ownset1)
print(ownnset)
ownnset.remove("cooler")
print(ownnset)

#Note: If the item to remove does not exist, discard() will NOT raise an error.
ownnset.discard("tv")
print(ownnset)
#Note: Sets are unordered, so when using the pop() method, you do not know which item that gets removed.
x = ownnset.pop()
print(x)

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {4,5,6,78,8}
set4 = set1.union(set2)
set5 = set1.union(set2 , set3)
print(set4)
print(set5)

#Join a Set and a Tuple

x= {"a","bb","c"}
y=(1,2,3)
z = x.union(y)
print(z)
