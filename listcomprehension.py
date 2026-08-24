#list comprehension
#Every list comprehension can be re written as for loop,but every for loop can not be re written in list comprehension.
a=["python","java","dsa"]
#["PYTHON","JAVA","DSA"]
'''b=str(a)
print(b.upper())'''

'''for i in a:
    print(i.upper(),end=" ")'''

#syntax
#a=[expr for var in collection/range]
'''a=[i.upper() for i in a]
print(a)'''

'''a=["codegnan","course","python"]
a=[i.capitalize() for i in a]
print(a)'''

'''a=[1,2,3,4,5,6,8,12,13]
a=[i**2 for i in a]
print(a)'''

#if-usage in list comprehension
'''a=[i for i in range(21) if i%2==0]
print(a)'''

'''a=[i for i in range(21) if i%2!=0]
print(a)'''

'''a=[i*i for i in range(21) if i%2==0]
print(a)'''

'''a=["apple","banana","mango","dragon","kiwi","berry"]
a=[i for i in a if 'a' in i]
print(a)'''

'''a=["apple","banana","mango","dragon","kiwi","berry"]
a=[i for i in a if 'a' not in i]
print(a)'''

'''a=[i*i if i%2==0 else i*5 for i in range(21) ]
print(a)'''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(len(a))]
print(c)'''


n=int(input("Enter the number of students:"))
p=0
a=0
for i in range(1,n+1):
    t=input(f"Student {i}:")
    if t=="P":
        p+=1
    elif t=="A":
        a+=1
print("......Attendence report......")
print("Total number of students:",n)
print("Number of students present:",p)
print("Number of students absent:",a)


