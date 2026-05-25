Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Split & Join
#1)	Split a sentence into a list of words.
a="python full stack course"
>>> a=a.split()
>>> print(a)
['python', 'full', 'stack', 'course']
>>> #22.	Split a string using a comma ( , ).
>>> a="python full stack course"
... a=a.split(',')
SyntaxError: multiple statements found while compiling a single statement
>>> a=a.split()
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a=a.split()
AttributeError: 'list' object has no attribute 'split'
>>> a="i,am,learning,python"
>>> a=a.split(',')
>>> print(a)
['i', 'am', 'learning', 'python']
>>> #3	Join a list of words into a sentence using spaces.
>>> a="apple","mango","banana","orange"
>>> print((" ".join(a))
...       a=" ".join(a)
...       
SyntaxError: '(' was never closed
>>> .join(a)
...       
SyntaxError: invalid syntax
>>> "".join(a)
...       
'applemangobananaorange'
>>> print(" ".join(a))
...       
apple mango banana orange
>>> print("*".join(a))
...       
apple*mango*banana*orange
>>> #25.	Convert a sentence into words separated by underscore (_).
...       
>>> print("_".join(a))
...       
apple_mango_banana_orange
