#exception handling
#try-instruction from which we are expecting the exceptions.
#except->exceptions are raised in try block it will be handle by this block.
#else->no exception(optional).
#finally->always it will display

while True:
    try:
        a=int(input("A value:"))
        b=int(input("B value:"))
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends.......")

#file handling
#write()
a=open("prabhas.txt","w")
b=a.write("Python full stack")
a.close()
