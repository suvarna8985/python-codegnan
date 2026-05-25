Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets{}
a={2,5.6,"python",8+4j,True,False}
print(a)
{False, True, 2, 'python', 5.6, (8+4j)}
type(a)
<class 'set'>

b={2,5,6,4,9,6,10}
print(b)
{2, 4, 5, 6, 9, 10}


A={2,3,4,5,6}
#add
A.add(20)
A
{2, 3, 4, 5, 6, 20}

#issubset()
a={1,2,3,4,5,6}
b={4,5,6}
b.issubset(a)
True
b.
SyntaxError: invalid syntax

a.issubset(b)
False
#issuperset
a={2,3,4,5,6,7}
b={5,6,7}
a.issuperset(b)
True
b.issuperset(a)
False

#union
a={1,2,3,4,5}
b={6,7,8,9}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}

#intersection
a=(1,2,3,4,5,6,7}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
a={1,2,3,4,5,6,7}
b={6,7,8,9,10}
a.intersection(b)
{6, 7}

#update
a={8,9,6,7,5,4,3,2}
b={1,2,3,5,4}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 8, 9}
a
{1, 2, 3, 4, 5, 6, 7, 8, 9}
b.update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9}
b
{1, 2, 3, 4, 5, 6, 7, 8, 9}

#difference
a={2,3,4,5,6}
b={1,2,4,5,6,7,8,9}
a.difference(b)
{3}
b.difference(a)
{8, 1, 9, 7}

#symmetric_differnce
a={1,2,3,4,5,6,7}
b={6,7,8,9,10}
a.symmetric_difference(b)
{1, 2, 3, 4, 5, 8, 9, 10}
b.symmetric_difference(a)
{1, 2, 3, 4, 5, 8, 9, 10}

#difference_update
a={20,30,40,50,60}
b={10,20,40,50,70,80,90}
a.difference_update(b)
a
{60, 30}
a
{60, 30}
b.difference_update(a)

b
{80, 50, 20, 90, 70, 40, 10}

#symmetric_difference_update()
a={1,2,3,4,5}
b={3,2,4,5,6}
a.symmetric_difference_update(b)
a
{1, 6}
b.symmetric_difference_update(a)
b
{1, 2, 3, 4, 5}
#intersection_update
a={1,2,3,4,5}
b={3,4,5,6,7}
a.intersection_update(b)
a
{3, 4, 5}
b.intersection_update(a)
b
{3, 4, 5}

#pop()
a={2,3,4,5}
b={4,5,6,7}
a.pop()
2
b.pop()
4

b.pop(3)
Traceback (most recent call last):
  File "<pyshell#92>", line 1, in <module>
    b.pop(3)
TypeError: set.pop() takes no arguments (1 given)

#remove()
a={2,3,4,5}
a.remove(2)
a
{3, 4, 5}
b={6,7,8,9}
b.remove(7)
b
{8, 9, 6}

#copy
a={1,2,3,4,5}
a.copy()
{1, 2, 3, 4, 5}
a
{1, 2, 3, 4, 5}

#clear()
a={1,2,3,4,5,6}
a.clear()
a
set()
a.add{2,3,4}
SyntaxError: invalid syntax
>>> a.add(2,3,4)
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    a.add(2,3,4)
TypeError: set.add() takes exactly one argument (3 given)
>>> a.add(20)
>>> a
{20}
>>> 
>>> #diccard
>>> a={2,3,4,5,6}
>>> a.discard(5)
>>> a
{2, 3, 4, 6}
>>> a.discard()
Traceback (most recent call last):
  File "<pyshell#120>", line 1, in <module>
    a.discard()
TypeError: set.discard() takes exactly one argument (0 given)
>>> 
>>> #len()
>>> a={1,2,3,4,5,6,7,8}
>>> len(a)
8
>>> a.count(8)
Traceback (most recent call last):
  File "<pyshell#125>", line 1, in <module>
    a.count(8)
AttributeError: 'set' object has no attribute 'count'
>>> a.index(5)
Traceback (most recent call last):
  File "<pyshell#126>", line 1, in <module>
    a.index(5)
AttributeError: 'set' object has no attribute 'index'
>>> 
>>> #isdidjoint()
>>> a={1,2,3,4}
>>> b={3,4,5,6}
>>> a.isdisjoint(b)
False
>>> 
>>> a={1,2,3,4}
>>> b={5,6,7,8}
>>> a.isdisjoint(b)
True
