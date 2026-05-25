Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list[]
a=[2,4.5,"python",6+5j,True,False]
print(a)
[2, 4.5, 'python', (6+5j), True, False]

b=4.8
print(b)
4.8
type(b)
<class 'float'>
type(a)
<class 'list'>

b=[4.8]
type(b)
<class 'list'>

a=[3,4,5]
#append
a.append(10)
a
[3, 4, 5, 10]

b=["python","c","c++"]
b.append("java")
b
['python', 'c', 'c++', 'java']
b.append("html","css")
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    b.append("html","css")
TypeError: list.append() takes exactly one argument (2 given)
b.append(["html","css"])
b
['python', 'c', 'c++', 'java', ['html', 'css']]

#extend
a=["vja","hyd","vap"]
a.extend("gnt","bng")
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a.extend("gnt","bng")
TypeError: list.extend() takes exactly one argument (2 given)
a.extend(["gnt","bng"])
a
['vja', 'hyd', 'vap', 'gnt', 'bng']

#splitting letter by letter
a=[2,3,4,"python"]
a.extend(["python"])
a
[2, 3, 4, 'python', 'python']
a.extend("python")
a
[2, 3, 4, 'python', 'python', 'p', 'y', 't', 'h', 'o', 'n']

b=['hello',"python"]
b.extend("hello")
b
['hello', 'python', 'h', 'e', 'l', 'l', 'o']

#insert
a=["black","red","yellow"]
a.insert(1,"pink")
a
['black', 'pink', 'red', 'yellow']
#it will add one argument only if you want another to add the list we can do again
a.insert(3,"white")
a
['black', 'pink', 'red', 'white', 'yellow']

#index
a=["ds","ed","fg","ty"]
a.index("ty")
3

#sort(order wise)
a=["biryani","idly","dosa","chapathi"]
a.sort()
a
['biryani', 'chapathi', 'dosa', 'idly']
b=[2,7,89,78,90,23,6,2,1,1,0]
b.sort()
b
[0, 1, 1, 2, 2, 6, 7, 23, 78, 89, 90]

#reverse
a=["java","c","c++","python"]
a.reverse()
a
['python', 'c++', 'c', 'java']
a=[23,45,76,8,0,1,7,5,8,9,13]
#if you want desendind do sort
a.sort()
a
[0, 1, 5, 7, 8, 8, 9, 13, 23, 45, 76]
a.reverse()
a
[76, 45, 23, 13, 9, 8, 8, 7, 5, 1, 0]


#pop(delete)
a=["sweety","cuty","heartly"]
a.pop()
'heartly'
a
['sweety', 'cuty']
a.pop(1)
'cuty'
a
['sweety']
a.pop("sweety")
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    a.pop("sweety")
TypeError: 'str' object cannot be interpreted as an integer
#do'nt give strings in brackets so u give empty brackets,or postion number

#remove

a=["name","mobile no","mail id"]
a.remove()
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    a.remove()
TypeError: list.remove() takes exactly one argument (0 given)
a.remove("mobile no")
a
['name', 'mail id']

#copy()
a=["hello","hi"]
b=a.copy()
b
['hello', 'hi']
>>> a
['hello', 'hi']
>>> print(a.inser(0,"pooja"))
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    print(a.inser(0,"pooja"))
AttributeError: 'list' object has no attribute 'inser'. Did you mean: 'insert'?
>>> print(a.insert(0,"pooja"))
None
>>> print(a+b)
['pooja', 'hello', 'hi', 'hello', 'hi']
>>> 
>>> #len()this one is in list see here difference
>>> a="code"
>>> len(a)
4
>>> #this is in string
>>> a=['list']
>>> len(a)
1
>>> a=["code","gnan"]
>>> len(a)
2
>>> 
>>> #count as it is like string and list
>>> b=["suvarna","code","gnan"]
>>> b.count(n)
Traceback (most recent call last):
  File "<pyshell#109>", line 1, in <module>
    b.count(n)
NameError: name 'n' is not defined
>>> b.count('n')
0
>>> b.count("gnan")
1
>>> 
>>> #clear
>>> a=[5,6]
>>> a.clear()
>>> a
[]
>>> a.append("suvarna")
>>> a
['suvarna']
>>> 
