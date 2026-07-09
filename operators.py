Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
a=2
b=4
print
<built-in function print>
print(a+b)
6
print(a-b)
-2
print(a*b)
8
print(a**b)
16
print(a/b)
0.5
print(a//b)
0
print(a%b)
2
#assignment operator
a=3
b=5

a+=b
a
8
a-=3
a
5
a
5





8
a*=4
a
20
a/=6
a
3.3333333333333335
a//=6
a
0.0
a**=8
a
0.0
a%=6
a
0.0
b+=1
b
6
b-=4
b
2
b*=5
b
10
b/=8
b
1.25
b**=4
b
2.44140625
b//=3
b
0.0
b%=4
b
0.0
#comparision operator
a=a=6
a=6
b=8
a<b
True
a>b
False
b<a
False
b>a
True
a<=b
True
a>=b
False
b<=a
False
b>=a
True
a!=b
True
a==b
False
a==6
True
b==6
False
a=6
b=6
a==b
True
#logical operators
a=4
b=8
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a!=b or a==b
True
not True
False
not False
True
#identify operators
a=6
type(a)
<class 'int'>
type(a) is int
True
type(a) is not int
False
b=6.7
type(b) is float
True
type(b) is not float
False
c='harry'
type(c) is str
True
type(c) is not str
False
d=9+7j
type(d) is complex
True
type(d) is not complex
False
e=True
type(e) is bool
True
type(e) is not bool
False
>>> #membership
>>> a=1,2,3,4,5,6,7,8
>>> 5 in a
True
>>> 76 in a
False
>>> 79 not in a
True
>>> 4 not in a
False
>>> b='harry'
>>> harry in b
Traceback (most recent call last):
  File "<pyshell#98>", line 1, in <module>
    harry in b
NameError: name 'harry' is not defined
>>> 'harry' in b
True
>>> #bitwise
>>> a=4
>>> b=6
>>> a&b
4
>>> bin(4)
'0b100'
>>> bin(6)
'0b110'
>>> a=7
>>> b=6
>>> a&b
6
>>> a|b
7
>>> ~a
-8
>>> ~b
-7
>>> n='larry'
>>> ~n
Traceback (most recent call last):
  File "<pyshell#113>", line 1, in <module>
    ~n
TypeError: bad operand type for unary ~: 'str'
>>> a^b
1
>>> a<<5
224
>>> a>>3
0
