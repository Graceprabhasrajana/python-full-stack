'''a=int(input("a value:"))
b=int(input("b value:"))
option=int(input("choose the option 1.add 2.sub 3.mul:"))
print(a+b)
print(a-b)
print(a*b)'''

'''a=int(input("a value:"))
b=int(input("b value:"))
option=int(input("choose the option
                 1.add
                 2.sub
                 3.mul:"))
print(a+b)
print(a-b)
print(a*b)'''

'''a=int(input("a value:"))
b=int(input("b value:"))
option=int(input("choose the option add sub mul:"))
print(a+b)
print(a-b)
print(a*b)'''

#without temp swapping
'''a=int(input("enter input a:"))
b=int(input("enter input b:"))
a,b=b,a
print("a is :",a)
print("b is :",b)'''

#swapping with temp
'''a=int(input("enter input a:"))
b=int(input("enter input b:"))
temp=a
a=b
b=temp
print("a is :",a)
print("b is :",b)'''

#using number
'''a=10
b=20
a=a+b
b=a-b
a=a-b
print("a is :",a)
print("b is :",b)'''

#percentail
'''a=10
b=20
a=a+b
b=a-b
a=a-b
print("after swapping a=%d,b=%d"%(a,b))'''


'''a=["codegnan","python","course"]

b=str(a)
print(b.upper())'''


'''a=[10,20,30,40,50,"code"]
a.extend("code")
print(a)
'''
'''a=[5,7,9,10,11,13]
a.insert(5,12)
print(a)'''

'''a=[9,7,4,0,1,5,10,8,6,3]
a.sort()
print(a)'''

'''a=("apple","bannana","mango")
b=list(a)
b.append("grapes")
c=tuple(b)
print(c)'''

a=input("enter the ID number:")
b=str(input("enter the student name:"))
c=int(input("enter the mobile number:"))
d=input("enter the mail id:")
e=input("enter the college name:")
f=input("enter the branch name:")
print("........STUDENT PROFILE........")
print("Id number:",a)
print("student name:",b)
print("mobile number:",c)
print("mail id:",d)
print("college name:",e)
print("branch name:",f)


