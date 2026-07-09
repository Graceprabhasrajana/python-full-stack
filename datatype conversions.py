Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatype conversions
#int
int(7)
7
int(6.99)
6
int("hi")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("hi")
ValueError: invalid literal for int() with base 10: 'hi'
int(6+8j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(6+8j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
#float
float(8)
8.0
float(8.76)
8.76
float("hello")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("hello")
ValueError: could not convert string to float: 'hello'
>>> float(6+8j)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float(6+8j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
>>> #str
>>> str(8)
'8'
>>> str(8.0)
'8.0'
>>> str("hi")
'hi'
>>> str(True)
'True'
>>> str(9+8j)
'(9+8j)'
>>> #complex
>>> complex(8)
(8+0j)
>>> complex(8.96)
(8.96+0j)
>>> complex("pooja")
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    complex("pooja")
ValueError: complex() arg is a malformed string
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> #boolean
>>> bool(8)
True
>>> bool(6.4)
True
>>> bool("hello")
True
>>> bool(9+7j)
True
>>> bool(True)
True
>>> bool(False)
False
