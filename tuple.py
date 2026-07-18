Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #tuple
>>> a(4,6.7,"python",4+9j,True,False)
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    a(4,6.7,"python",4+9j,True,False)
NameError: name 'a' is not defined
>>> a=(4,6.7,"python",4+9j,True,False)
>>> a
(4, 6.7, 'python', (4+9j), True, False)
>>> type(a)
<class 'tuple'>
>>> a.index(4+9j)
3
>>> len(a)
6
>>> a.count(True)
1
