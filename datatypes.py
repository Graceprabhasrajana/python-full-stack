Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatypes
a=5
>>> type(a)
<class 'int'>
>>> b=7.8
>>> type(b)
<class 'float'>
>>> c='code'
>>> type(c)
<class 'str'>
>>> d="code"
>>> type(d)
<class 'str'>
>>> e='''python'''
>>> type(e)
<class 'str'>
>>> f=5+9j
>>> type(f)
<class 'complex'>
>>> g=j
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    g=j
NameError: name 'j' is not defined
>>> g=j+9
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    g=j+9
NameError: name 'j' is not defined
>>> g=9j+8
>>> type(g)
<class 'complex'>
>>> h=True
>>> type(h)
<class 'bool'>
>>> i=False
>>> type(i)
<class 'bool'>
>>> j=8j
>>> type(j)
<class 'complex'>
