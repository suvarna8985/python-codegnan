Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Startswith / Endswith
#26.	Check whether a string starts with a given word.
a="python","course"
a=a.startswith("python")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    a=a.startswith("python")
AttributeError: 'tuple' object has no attribute 'startswith'
a="stack"
a=a.startswith("s")
print(a)
True
#Another method
a = ("python", "course")
print(a[0].startswith("python"))

SyntaxError: multiple statements found while compiling a single statement
a = ("python", "course")
... 
>>> print(a[0].startswith("python"))
True
>>> #27.	Check whether a string ends with a specific character
>>> a="python"
>>> a=a.endswith(n)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a=a.endswith(n)
NameError: name 'n' is not defined
>>> a=a.endswith('n')
>>> print(a)
True
>>> print(a.endswith('p'))
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    print(a.endswith('p'))
AttributeError: 'bool' object has no attribute 'endswith'
>>> b="python cpurse"
>>> print(b.endswith("course"))
False
>>> #28.	Check whether a filename ends with “.txt”.
>>> a="string methods"
>>> a="string methods.txt"
>>> print(a.endswith(".txt"))
True
>>> True
True
>>> #29.	Check whether a string starts with a capital letter.
>>> a="python"
>>> print(a.startswith('P'))
False
>>> #30.	Check whether a string ends with a digit
>>> a="py4"
>>> print(a.endswith("digit"))
False
>>> a="python5"
>>> print(a[-1].isdigit())
True
