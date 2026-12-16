text = "prathvi"
print(len(text))

print(text[-1])


for x in text:
  print(x)


for i in range(len(text)):
  print(i,text[i]) 


for x in text:
   if x == "p":
    print("hello")


data = " i love my country"
data1= "india"
print("india"  in data)
#output - false

if "i"  in data:
  print("i love my city")
# output - i love my city 

print(data[2:5])
print(data[:5])
print (data[-5:-4])
print(data.upper())
print(data.lower())
print(data.strip())
print(data+ " " +data1)

#F-Strings was introduced in Python 3.6, and is now the preferred way of formatting strings.

age = 5
age1 = f"my dog age is {age}"
print(age1)