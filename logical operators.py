Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#comparision
a=6
b=7
a<b
True
a>b
False
a==b
False
a!=b
True
a<=b
True
a>=b
False

a=6;b=6
a==b
True

#Logical operator
a=5;b=8
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
#or
a<b or b>a
True
a<=b or b>=a
True
a!=b or b>=a
True

#not

not True
False
not False
True


#Identify
>>> 
>>> 
>>> a=4
>>> if type(a) is int:
...     print("true")
... 
...     
true
>>> if type(a) is not int:
...     print("false")
... 
...     
>>> 
>>> 
>>> #membership
...     
>>> a=2,4,6,9,8,10
>>> if 10 in a:
...     print(10)
... 
...     
10
>>> if 20 in a:
...     print(20)
... 
...     
>>> 
>>> if 20 not in a:
...     print(20)
... 
...     
20
>>> if 6 in a:
...     print(a)
... 
...     
(2, 4, 6, 9, 8, 10)
>>> print(6)
6
