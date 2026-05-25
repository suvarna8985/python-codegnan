Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
a=5
print(a)
5
b=100
print(b)
100
x=40
print(x)
40
z=30
print(z)
30
name="suvarna"
print(name)
suvarna
city="vja"
print(city)
vja
print("city")
city
country='india'
print(country)
india
colour='''black'''
print(colour)
black
3=20
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
a2=20
print(a2)
20
a0123456789=100
print(a0123456789)
100
#2nd rule
4=500
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
a=4,b=6
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
a=5;b=10
print(a+b)
15
a=3;b=2
print(a+b)
5
print(a-b)
1
#3rd rule
a,b=5,7
print(a+b)
12
a,b,c,d=2,4,6,8
print(a+b+c+d)
20
#don't give space
first name="ramana"
SyntaxError: invalid syntax
firstname="ramana"
print(firstname)
ramana
first_name="bhargav"
print(first_name)
bhargav
 a=10
 
SyntaxError: unexpected indent
_a=10
print(_a)
10
#spcial character
mail="suvarnachepuri@gmail.com"
print(mail)
suvarnachepuri@gmail.com
@a=25
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
$b=13
SyntaxError: invalid syntax
#Multiple values in asingle line
a,b,c=10
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    a,b,c=10
TypeError: cannot unpack non-iterable int object
a=b=c=10
print(a,b,c)
10 10 10
>>> a,b,c=(10,20,30)
>>> print(a,b,c)
10 20 30
>>> #do't start with keywords
>>> if=20
SyntaxError: invalid syntax
>>> else=23
SyntaxError: invalid syntax
>>> #case sensitive
>>> Name="ram"
>>> print(Name)
ram
>>> print(name)
suvarna
>>> NAME="sai"
>>> print(NAME)
sai
>>> name="hari"
>>> print(name)
hari
>>> 
>>> #del keyword
>>> a=20
>>> print(a)
20
>>> del a
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#72>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a2'?
>>> print(name)
hari
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a2'?
>>> print(b)
20
