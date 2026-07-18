Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #dict{}
... a={"name":"pooja","year":2026,"month":7}
... print(a)
... {'name': 'pooja', 'year': 2026, 'month': 7}
... type(a)
... <class 'dict'>
... a.keys()
... dict_keys(['name', 'year', 'month'])
... a.values()
... dict_values(['pooja', 2026, 7])
... a.items()
... dict_items([('name', 'pooja'), ('year', 2026), ('month', 7)])
... b={"name":"year"}
... type(b)
... <class 'dict'>
... #update{}
... a={"year":2026,"month":"july","date":14}
... a.update({"time":2})
... a
... {'year': 2026, 'month': 'july', 'date': 14, 'time': 2}
... a.update({"time":2,"day":"tue"})
... a
... {'year': 2026, 'month': 'july', 'date': 14, 'time': 2, 'day': 'tue'}
... #setdefault()
... a={"name":"pooja","city":"vja"}
... a.setdefault("mail","pooja@codegnan.com")
... 'pooja@codegnan.com'
... a
... {'name': 'pooja', 'city': 'vja', 'mail': 'pooja@codegnan.com'}
... 
... 
... #popitem()
... a={"state":"ap":"country":"india"}
... SyntaxError: invalid syntax
... a={"state":"ap","country":"india"}
... a.pop()
... Traceback (most recent call last):
...   File "<pyshell#24>", line 1, in <module>
...     a.pop()
... TypeError: pop expected at least 1 argument, got 0
... a.pop("country")
... 'india'
... a
... {'state': 'ap'}
... a.popitem()
... ('state', 'ap')
... 
... #copy()
a={"colour":"black","food":"biryani"}
a.copy()
{'colour': 'black', 'food': 'biryani'}
b=a.copy()
b
{'colour': 'black', 'food': 'biryani'}
len(a)
2
SyntaxError: multiple statements found while compiling a single statement
a={"name":"pooja","city":"vja","name":"pooja"}
print(a)
{'name': 'pooja', 'city': 'vja'}
a={"name":"pooja","city":"vja","name":"priya"}
a
{'name': 'priya', 'city': 'vja'}
a={"name1":"pooja","city":"vja","name2":"priya"}
a
{'name1': 'pooja', 'city': 'vja', 'name2': 'priya'}
a.count("name")
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a.count("name")
AttributeError: 'dict' object has no attribute 'count'
a.index("city")
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a.index("city")
AttributeError: 'dict' object has no attribute 'index'
a.clear()
a
{}
b{}
SyntaxError: invalid syntax
b={}
b.update({"name":"prabhas"})
b
{'name': 'prabhas'}
#single key have multiple values
a={"idnos":[10,20,30],"names":["sai","kiran","basha"],"marks":[60,70,80]}
print(a)
{'idnos': [10, 20, 30], 'names': ['sai', 'kiran', 'basha'], 'marks': [60, 70, 80]}
a.keys()
dict_keys(['idnos', 'names', 'marks'])
a.values()
dict_values([[10, 20, 30], ['sai', 'kiran', 'basha'], [60, 70, 80]])
a.items()
dict_items([('idnos', [10, 20, 30]), ('names', ['sai', 'kiran', 'basha']), ('marks', [60, 70, 80])])
a=[9,1,5,2,8,4,6,3,7,0]
#[7,6,4,3,0,9,8,5,2,1]
b=a.sort(a[-1:-6])
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    b=a.sort(a[-1:-6])
TypeError: sort() takes no positional arguments
b=a[5:]
b.sort()
c=a[:5]
c.sort()
d=b+c
d
[0, 3, 4, 6, 7, 1, 2, 5, 8, 9]
b.reverse()
c.reverse()
d=b+c
d
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
