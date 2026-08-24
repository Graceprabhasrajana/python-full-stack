#Map
'''a=input("data1:")
b=input("data2:")
print(a+b)


a,b = input("enter the data:").split(",")
print(a+b)

a,b = [x for x in input("enter the names:").split(",")]
print(a+b)

a,b = map(int,input("enter the value:").split(","))
print(a+b)

a=int(input("A value:"))
b=int(input("B value:"))
print(a+b)

a,b = [int(x) for x in input("enter the value:").split(",")]
print(a+b)

a,b=map(int,input("enter the value:").split(","))
print(a+b)

a,b=int(input("enter the value:").split(","))
print(a+b)#error

a = list(map(int,input("Values:").split(",")))
print(a)
print(type(a))

a = tuple(map(int,input("Values:").split(",")))
print(a)
print(type(a))

a = set(map(int,input("Values:").split(",")))
print(a)
print(type(a))

a=input("enter the key and value:")
b=dict(i.split(":") for i in a.split(","))
print(b)

a = list(map(str,input("Values:").split(",")))
print(a)
print(type(a))

a = list(map(eval,input("Values:").split(",")))
print(a)
print(type(a))'''

#differnce between module library and package.
#Module.
#A module in single python file it consist python code.
#Examples of module includes math.py,random.py and mymodule.py.
#It contains functions and classes and variables.
#Package
#one or more modules and an __init__.py in python.
#examples of packages include request,numpy,pandas.
#Library
#it consist both modules and packages.
#examples of libraries such as numpy,pandas and mathplotlib
#Note:evry python file is module and import is a keyword and every python file is saved internally with varaible name as __main__
import mymodule
b=mymodule.details()
print(b)
