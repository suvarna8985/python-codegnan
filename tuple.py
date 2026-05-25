Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #tuple
>>> a=(4,5,6,7,8,9)
>>> type(a)
<class 'tuple'>
>>> b=(6,7.8,"python",5+8j,True,False)
>>> type(b)
<class 'tuple'>
>>> len(b)
6
>>> b.count("python")
1
>>> b.count(7.8)
1
>>> b.index(True)
4
