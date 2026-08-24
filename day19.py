#Global variable and local variable.
#A variable is defined above the function and is accesible to entire global space is known as global variable.
#A variable is defined inside the function is called local variable.
a=2
def check1():
    print("The inside value is:",a)
check1()
print("Outside value is:",a)


a=4
def check2():
    a=5
    a=a**2
    print("Inside value is:",a)
check2()
print("Outside value is:",a)


a=3
b=8
def check3():
    a=6
    print("Inside value is:",a)
    a=10
    print("Updated value is:",a+5)
    b=12#local variable
    b=b+a
    print("Value of b is:",b)
check3()
print("A value is:",a)
print("B value is:",b)

#Usage of global keyword.
#when user wants to create a variable inside the function directly and carry forward the updated value and then we need to use global keyword.
#usage of global keyword
a=4
def final():
    global a,b
    print("Inside calue is:",a)
    a=15
    print("Updated value is:",a)
    b=20
    b=b+a
    print("Value of b is",b)
final()
print("A value is:",a)
print("b value is:",b)

#Generators
#No tuple comprehension in above cases if we remove those braces when the outcome is generator.
#a=[expr for var in collection/range]
a=[i for i in range(16)]
print(a)
print(type(a))

a=(i for i in range(16))
print(*a)
print(type(a))

a=(i for i in range(16))
#print(list(a))
#print(tuple(a))
print(set(a))

#A generator is also a function which can be used as iterator(loops) by producing group values where we can use yield keyword.
#Yield vs return
#return will terminate the function where as yield can pass the function and gone with every succesive iteration.
a,b=(int(x) for x in input("values").split(","))
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b))

a,b=(int(x) for x in input("values").split(","))
def check(a,b):
    while a<b:
        a=a+1
        return a
    return a
print(check(a,b))

#yield vs return
def mygen():
    #return "vja"
    #return "hyd"
    #return "vzg"
    return "vja","hyd","vzg"
print(*mygen())

def mygen():
    yield "python"
    yield "java"
    yield "c"
print(*mygen())

#next()
d=mygen()
print(next(d))
print(next(d))
print(next(d))








