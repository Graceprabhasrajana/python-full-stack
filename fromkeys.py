#print(),input(),max(),min(),sum(),len(),type(),range(),pow()
'''print(dir())
print(dir("__builtins__"))

#fromkeys()
a="codegnan"
print(a)
print(list(a))
print(tuple(a))
print(set(a))

b=dict.fromkeys(a)
print(b)
c=dict.fromkeys(a,"pooja")
print(c)

c["o"]="python"
print(c)
      
#eval()
while True:
    a=int(input("A value:"))
    b=int(input("B value:"))
    print(a+b)

while True:
    a=float(input("A value:"))
    b=float(input("B value:"))
    print(a+b)


while True:
    a=(input("A value:"))
    b=(input("B value:"))
    print(a+b)

while True:
    a=eval(input("A value:"))
    b=eval(input("B value:"))
    print(a+b)


#zip()->we can combine multiple collections into one collection.
a=[10,20,30,40,50]
names=["sowmya","priya","kavya","preethi","harika"]
print(a+names)

b=zip(a+names)
print(b)

c=list(zip(a,names))
print(c)

c=tuple(zip(a,names))
print(c)

c=set(zip(a,names))
print(c)

c=dict(zip(a,names))
print(c)

d=list(zip(a,names))
print(*d)

#enumerator()->we can give counter to the collection
names=["hemanth","vasu","roop","sai","spider"]
for i in range(len(names)):
    print(i,names[i])

b=dict(enumerate(names))
print(b)

b=dict(enumerate(names,100))
print(b)'''




def ticket_price(gender,age):
    ticket=1000
    if gender=="m" and age>60:
        print("Ticket price is:",ticket*70/100)
    elif gender=="m" and age<60:
        print("Ticket price is:",ticket)
    elif gender=="f" and age>60:
        print("Ticket price is:",ticket*1/2)
    elif gender=="f" and age<60:
        print("Ticket price is:",ticket*70/100)


gender=input("Enter the gender:")
age=int(input("Enter the age:"))
ticket_price(gender,age)









