#if-condition by using comparision operators
#<,>,<=,>=,!=,==
'''a=10
b=15
if a<b:
    print("true")'''

'''a=6
b=9
if a>b:
    print("true")'''

'''a=12
b=14
if a<=b:
    print("true")'''


'''a=10
b=15
if a>=b:
    print("true")'''


'''a=20
b=40
if a!=b:
    print("not equal")'''

'''a=9
if a>3:
    print("greater")'''

'''a="python"
if a=="python":
    print("equal")'''

'''a="python"
if a!="java":
    print("equal")'''

'''a=int(input("a value:"))
b=int(input("b value:"))
if a<b:
    print("less")'''

'''a=int(input("a value:"))
if a>40:
    print("greater")'''

'''a=input("data")
if a=="python":
    print("true")'''

'''a=5
b=7
if a<b and b>a:
    print("true")'''

'''a=9
b=11
if a<=b and b>=a:
    print("true")'''

'''a=4
b=6
if a!=b and a==b:
    print("false")'''
'''a=8
b=12
if a!=b and b==a:
    print("true")'''

'''a=5
b=9
if not a<b:
    print("less")'''

'''a=5
b=9
if not a<b and b>a:
    print("less")'''


'''a=5
b=9
if not a<b or b>a:
    print("less")'''

#if-condition by using identify operators
#is, is not
'''a=7
if type(a) is int:
    print("it is not")'''

'''a=9
if type(a) is not int:
    print("false")'''

'''a=int(input("A value:"))
if type(a) is int:
    print("true")'''

'''a=float(input("A value:"))
if type(a) is float:
    print("true")'''

'''a=input("A value:")
if type(a) is str:
    print("true")'''

#if-condition by using membership operators
#in,in not
'''a=2,3,4,5,6,7,8,9,10
if 10 in a:
    print("true")'''

'''a=2,3,4,5,6,7,8,9,10
if 10 not in a:
    print("true")'''

'''a=2,3,4,5,6,7,8,9,10
if 20 not in a:
    print("true")'''

'''a=int(input("A value:"))
if 30 in a:
    print("true")'''#error

'''a=[4,5,6,7,8,9,10,11]
b=int(input("value:"))
if b in a:
    print("true")'''

#if-else condition by using comparision operators
'''a=3
b=6
if a<b:
    print("less")
else:
    print("true")'''

'''a=3
b=6
if a>b:
    print("less")
else:

    print("true")'''


#if-elif conditions by using comparision
'''a=2
b=4
if a<b:
    print("less")
elif b>a:
    print("greater")'''

'''a=2
b=4
if a==b:
    print("less")
elif b>a:
    print("greater")
elif a!=b:
    print("not equal")'''

'''a=2
b=4
if a==b:
    print("less")
elif b<a:
    print("greater")
elif a!=b:
    print("not equal")'''

#if-elif-else
'''a=5
b=10
if a>b:
    print("greater")
elif a!=b:
    print("not equal")
else:
    print("true")'''

'''a=5
b=10
if a>b:
    print("greater")
elif a>=b:
    print("not equal")
elif a==b:
    print("equal")
else:
    print("true")'''


'''a=int(input("a value:"))
if type(a) is int:
    print("it is int")
else:
    print("not int")'''
#multiple-if
'''a=9
b=11
if a<b:
    print("less")
if b>a:
    print("greater")
if a==b:
    print("equal")
if a!=b:
    print("not eqaul")'''

#nested-if
'''a=2
b=4
if a<b:
    print("less")
    if b>a:
        print("greater")'''

'''a=2
b=4
if a==b:
    print("less")
    if b>a:
        print("greater")'''

'''a=15
b=20
if a<b:
    print("less")
    if b<a:
         print("greater")
    else:
        print("true")'''

'''a=2
b=4
if a==b:
    print("less")
    if b>a:
        print("greater")'''

'''a=int(input("enter the age of candiate:"))
if a>=18:
     print("The candiate is eligible for vote")
else:
    print("The candiate is not eligible for vote")'''

'''a=int(input("enter a number:"))
if a%2==0:
    print("given number is even number")
else:
    print("given number is odd number")'''

'''a=int(input("enter the year:"))
if a%4==0:
    print(a,"is leap year")
else:
    print(a,"is not leap year")'''

'''a="prabhas"
name=input("enter the name:")
if name==a:
    print("welcome ",a)
else:
    print("welcome guest")'''

'''a=["prabhas","ramu","bhanu","hari","teja"]
name=input("enter the name:").lower()
if name in a:
    print("welcome ",name)
else:
    print("welcome guest")'''

'''a=["a","e","i","o","u"]
n=input("enter a letter:").lower()
if n in a:
    print(n,"is vowel")
else:
    print(n,"is consonent")''' 

    
