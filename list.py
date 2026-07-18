Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list[]
a=[2,4.5,"python",6+9j,True,False]
print(a)
[2, 4.5, 'python', (6+9j), True, False]
type
<class 'type'>

9
type(a)
<class 'list'>
b=8.9
type(b)
<class 'float'>
c=[8.9]
type(c)
<class 'list'>
a=["python","c","c++"]
a.append("java")
a.append(""html","css")
         
SyntaxError: unterminated string literal (detected at line 1)
a.append(["html","css"])
         
a
         
['python', 'c', 'c++', 'java', ['html', 'css']]
#extend()
         
a=["html","css","js"]
         
a.extend(["python","java"])
         
a
         
['html', 'css', 'js', 'python', 'java']
#insert
         
b=["vja","hyd","vzg"]
         
b.insert(1,"chennai")
         
b
         
['vja', 'chennai', 'hyd', 'vzg']
a=["apple","banana","grapes"]
         
a.index("grapes")
         
2
b=a.copy()
         
b
         
['apple', 'banana', 'grapes']
a.count("apple")
         
1
len(a)
         
3
d="apple"
         
len(d)
         
5
e=["apple"]
         
len(e)
         
1
a["mango","kiwi","dragon","berry"]
         
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    a["mango","kiwi","dragon","berry"]
TypeError: list indices must be integers or slices, not tuple
a.sort()
         
a
         
['apple', 'banana', 'grapes']
a=["mango","kiwi","dragon","berry"]
         
a
         
['mango', 'kiwi', 'dragon', 'berry']
a.sort
         
<built-in method sort of list object at 0x000002031E88C500>
a.sort()
         
a
         
['berry', 'dragon', 'kiwi', 'mango']
b=[9,3,7,0,20,40,23,78]
         
b.sort()
         
b
         
[0, 3, 7, 9, 20, 23, 40, 78]
>>> #reverse
...          
>>> a=["ds","si","ml"]
...          
>>> a.reverse()
...          
>>> a
...          
['ml', 'si', 'ds']
>>> b=[5,7,3,8,13,]
...          
>>> b.reverse()
...          
>>> b
...          
[13, 8, 3, 7, 5]
>>> #pop
...          
>>> a=["black","white","red","blue","pink"]
...          
>>> a.pop()
...          
'pink'
>>> a
...          
['black', 'white', 'red', 'blue']
>>> a.pop(2)
...          
'red'
>>> a.pop("black")
...          
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    a.pop("black")
TypeError: 'str' object cannot be interpreted as an integer
>>> #remove
...          
>>> a.remove(1)
...          
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    a.remove(1)
ValueError: list.remove(x): x not in list
>>> a.remove("black")
...          
>>> a
...          
['white', 'blue']
