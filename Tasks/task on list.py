Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#task
a=[9,1,5,2,8,4,6,3,7,0]
a.sort()
a
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
>>> a.reverse()
>>> a
[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.inser(0,7)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    a.inser(0,7)
AttributeError: 'list' object has no attribute 'inser'. Did you mean: 'insert'?
>>> a.insert(0,7)
>>> a
[7, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.insert(1,6)
>>> a
[7, 6, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.insert(2,4)
>>> a
[7, 6, 4, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.insert(3,3)
>>> a
[7, 6, 4, 3, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.insert(4,0)
>>> a
[7, 6, 4, 3, 0, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.insert(5,9)
>>> a
[7, 6, 4, 3, 0, 9, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.insert(6,8)
>>> a
[7, 6, 4, 3, 0, 9, 8, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.insert(7,5)
>>> a
[7, 6, 4, 3, 0, 9, 8, 5, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.insert(8,2)
>>> a
[7, 6, 4, 3, 0, 9, 8, 5, 2, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> a.insert(9,1)
>>> a
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
