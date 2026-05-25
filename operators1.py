#operators

#Arthematic Operator
a=2
b=4
print(a+b)
6
print(a-b)
-2
print(a*b)
8
>>> print(a//b)
0
>>> print(a/b)
0.5
>>> print(a%b)
2
>>> print(a**b)
16
>>> 
>>> 
>>> 
>>> 
>>> #Assignment Operator
>>> 
>>> a=5
>>> b=7
>>> print(a+=b)
SyntaxError: invalid syntax
>>> b+=a
>>> b
12
>>> b-=3
>>> b
9
>>> b*=2
>>> b
18
>>> b//=2
>>> b
9
>>> b/=3
>>> b
3.0
>>> b%=3
>>> b
0.0
>>> b+=5
>>> b
5.0

#Comparision Operator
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


#Identify Operator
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
>>> #Membership Operator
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




