#regular expressions are powerfull tools(embeded) in python which mainly used to find a pattern with in agiven string or statements or files and will mainly used for text manipulation.
a="codegnan is in vja"
print(a)

a="codegnan\nis\tin\nvja"
print(a)

#rstring
a=r"codegnan\nis\tin\nvja"
print(a)


#complie(),search(),findall(),split(),subsequence charecters
'''\w->it matches alphanumeric.
\W->it matches non-alphanumeric.
\d->it matches any digits.
\D->it matches non digits.
\s->it represents white spaces.
\S->it represents non-white spaces.'''

#compile()
import re
a="map maths cat code cash money mat cup monkey"
b=re.compile(r"m\w\w\w\w\w+")
print(b)

#search
c=b.search(a)
print(c)

b=re.search(r"m\w+",a)
print(b)

#findall()
c=re.findall(r"m\w+",a)
print(*c)

#split()
d=re.split(r"m",a)
print(d)

e=re.split(r"\S",a)
print(e)

e=re.split(r"\s",a)
print(e)

#sub()
f=re.sub(r"m","a",a)
print(f)


#Error handling
#syntax error -> complie error
for i in range(20)
print(i)
#runtime error -> during execution time it will happens.
a=int(input('a value:'))
b=int(input('b value:'))
print(a//b)
#logical error ->error in logic(it can't be visible)
a=10
b=20
print(a-b)

