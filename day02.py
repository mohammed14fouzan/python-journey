#Function
import math
print(math.sqrt(60))
print(max(1, 2, 3, 4, 5))
#list
num=[1, 2, 3, 4, 5]
num.append(6)
print(num)
print(num[2:6])
stg=['fouzan','zafeer','samreen','muzaffar']
print(stg)
print(stg[-4:-1])
print(stg[::1])
#Accessing list elements
mix=[1, 2, 3, 'fouzan', 'zafeer', 'samreen', 'muzaffar']
print(mix)
#If you want to print the first 4 elements of the list
print(mix[:4])
#If you to print even index elements
print(mix[::2])
#If you want to print odd index elements
print(mix[1::2])
#If you want to print the last 3 elements of the list
print(mix[-3:6])
#If you want to print a element from the reverse order
print(mix[::-1])

print(mix[-1:-4:-1])
#Operations in list

#If you to print a number 100 times in a list
num=[19]*100
print(num)
print(num)
print(stg)
#If you want to concatenate two lists
conc=num+stg
print(conc)
two,*other=num
print(two)
print(other)
one,*middle,last=stg
print(one)
print(middle)
print(last)
#Append element in a list
stg.append('Salik')
print(stg)
#Insert element using index
stg.insert(2, 'Ghousiya')
print(stg)
#Remove element from a list
stg.remove('fouzan')
print(stg)
#Pop element from a list
stg.pop(2)
print(stg)
#Update element in a list
num[0]=100
print(num)
#Sort a list
num.sort()
print(num)
#Reverse a list

num.reverse()  
print(num)
print(len(num))
num.clear()
print(num)
num=[1, 2, 3, 4, 5]
print(num.index(3))
print(sum(num))

#Tuple

tup=(1, 2, 3, 4, 5)
print(tup)
#Tuple is a immutable data type, which means you cannot change the elements of a tuple after it is created. You can access elements of a tuple using indexing and slicing, but you cannot add, remove, or modify elements in a tuple.
tup.append(6) # This will raise an AttributeError since tuples do not have an append method.
print(tup)
len(tup)
tup=("Fouzan",)*5
print(tup)
tup[::-1]
tup.clear()
tup1=("Fouzan", "Zafeer", "Samreen", "Muzaffar")
a,b,c,d=tup1
print(a)
tuple("fouzan")
finds=[1, 2, 3, 4, 5]
print(finds)

max(finds)
min(finds)
sum(finds)