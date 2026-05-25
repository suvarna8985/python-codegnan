Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a="code"
>>> a.isupper()
False
>>> a.islower()
True
>>> a.isalpha()
True
>>> a.isdigit()
False
>>> 
>>> b="python course"
>>> b.isalpha()
False
>>> c="pythoncourse"
>>> c.isalpha()
True
>>> c.alnum()
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    c.alnum()
AttributeError: 'str' object has no attribute 'alnum'. Did you mean: 'isalnum'?
>>> c.isalnum()
True
>>> 
>>> d="hello1234"
>>> d.isalnum()
True
>>> 
>>> a.startswith("p")
False
>>> a.startswith("c")
True
>>> 
>>> e=123456e.isdigit
SyntaxError: invalid decimal literal
>>> e=123456
>>> e.isdigit()
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    e.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
>>> e="12345"
>>> e.isdigit()
True
