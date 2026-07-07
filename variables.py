Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
print(6+8)
14
a=4
b=9
print(a+b)
13
c=30
print(c)
30
Z=40
print(z)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    print(z)
NameError: name 'z' is not defined. Did you mean: 'Z'?
print(Z)
40
x=50
print(x)
50
name="pooja"
print(name)
pooja
print("name")
name
city="vja"
print(city)
vja
country="india"
print(country)
india
2=30
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
a2=30
print(a2)
30
4a=60
SyntaxError: invalid decimal literal
a0123456789=100
print(a0123456789)
100
#special charecters
@=50
SyntaxError: invalid syntax
$=98
SyntaxError: invalid syntax
_=70
print(_)
70
_d=89
print(_d)
89
 f=90
 
SyntaxError: unexpected indent
#keywords it doesnt allow keywords instead it allow underscore
if=60
SyntaxError: invalid syntax
first name="pooja"
SyntaxError: invalid syntax
first_name="pooja"
print(first_name)
pooja
firstname="pooja"
print(firstname)
pooja
#single line two variables should seperated with semi colons
a=4,b=9
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> a=4;b=9
>>> print(a+b)
13
>>> a,b=5,6
>>> print(a+b)
11
>>> #single variable multiple values
>>> a=1,2,3,4,5,6,7,8,9
>>> print(a)
(1, 2, 3, 4, 5, 6, 7, 8, 9)
>>> a,b,c=2,3,4
>>> print(a,b,c)
2 3 4
>>> a,b,c=5,6,7,8,9,10
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    a,b,c=5,6,7,8,9,10
ValueError: too many values to unpack (expected 3, got 6)
>>> #unpacking
>>> a,b,c=(6,7,8)
>>> print(a,b,c)
6 7 8
>>> #delete keyword
>>> a=6
>>> print(a)
6
>>> del a
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a2'?
>>> #usecase
>>> fname="pooja"
>>> lname="ch"
>>> print(fname+lname)
poojach
>>> print(fname+" "+lname)
pooja ch
>>> print(fname,lname)
pooja ch
>>> #case sensitive
>>> name="pooja"
>>> print(name)
pooja
>>> NAME="pooja"
>>> print(NAME)
pooja
