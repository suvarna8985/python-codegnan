Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict{}
1.	Create a dictionary with 3 key-value pairs
SyntaxError: invalid syntax
a={"name":"suvarna","place":"vja","mobile no":7995324888}
print(a)
{'name': 'suvarna', 'place': 'vja', 'mobile no': 7995324888}
#2.	Access a value using a key
a["name"]
'suvarna'
#3.	Add a new key-value pair to a dictionary
a.update({"mail id":"suvarnachepuri123@gmail.com"})
a
{'name': 'suvarna', 'place': 'vja', 'mobile no': 7995324888, 'mail id': 'suvarnachepuri123@gmail.com'}
#4.	Update the value of an existing key.
a.update({"village":"mandepudi"})
a
{'name': 'suvarna', 'place': 'vja', 'mobile no': 7995324888, 'mail id': 'suvarnachepuri123@gmail.com', 'village': 'mandepudi'}
#5.	Delete a key from a dictionary
a.pop({"name":"suvarna"})
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a.pop({"name":"suvarna"})
TypeError: cannot use 'dict' as a dict key (unhashable type: 'dict')
a.pop("name":"suvarna")
SyntaxError: invalid syntax
a.pop("name")
'suvarna'
a
{'place': 'vja', 'mobile no': 7995324888, 'mail id': 'suvarnachepuri123@gmail.com', 'village': 'mandepudi'}
a.keys()
dict_keys(['place', 'mobile no', 'mail id', 'village'])
a.values()
dict_values(['vja', 7995324888, 'suvarnachepuri123@gmail.com', 'mandepudi'])
#8.	Loop through a dictionary and print keys and values.
a = {
    'name': 'suvarna',
    'place': 'vja',
    'mobile no': 7995324888,
    'mail id': 'suvarnachepuri123@gmail.com'
}

keys = list(a.keys())
values = list(a.values())

print(list(zip(keys, values)))
SyntaxError: multiple statements found while compiling a single statement
list=(a.keys())
print(zip(list(a.keys(),(a.values)))
      a
      
SyntaxError: '(' was never closed
print(zip(list(a.keys(),(a.values())))

    list=(a.keys())
print(zip(list(a.keys(),(a.values)))
      a
      
SyntaxError: '(' was never closed
print(zip(list(a.keys(),(a.values())))


SyntaxError: invalid syntax. Perhaps you forgot a comma?

print(zip(list(a.keys(),a.values())))
      
Traceback (most recent call last):
  File "<pyshell#27>", line 2, in <module>
    print(zip(list(a.keys(),a.values())))
TypeError: 'dict_keys' object is not callable
print(list(zip(a.keys(),a.values())))
      
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    print(list(zip(a.keys(),a.values())))
TypeError: 'dict_keys' object is not callable
a={"name1":"sai","name2":"bhargavd"}
      
a
      
{'name1': 'sai', 'name2': 'bhargavd'}
print("the exists is",in a)
      
SyntaxError: invalid syntax
print("name1",in a)
      
SyntaxError: invalid syntax
print("name1" in a)
      
True
len(a)
      
2
#11.	Find the key with the maximum value.
      
a={"maths":85,"science":95,"tel":45}
      
print(max(a,key=a.get))
      
science
key=a.get
      
print(max(a,key))
      
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    print(max(a,key))
TypeError: '>' not supported between instances of 'builtin_function_or_method' and 'dict'
#12.	Merge two dictionaries.
      
a={"name":"suvarna","place":"vja"}
      
b={"name1":"sai","name2":"bhargavd"}
      
c={**a,**b}
      
print(c)
      
{'name': 'suvarna', 'place': 'vja', 'name1': 'sai', 'name2': 'bhargavd'}
#13.	Create a dictionary from two lists.
      
a={"name","place","mobile no"}
      
b={"suvarna","vja",7995324888}
      
c=dict(zip(a, b))
      
print(c)
      
{'name': 7995324888, 'place': 'suvarna', 'mobile no': 'vja'}
#14.	Count the frequency of characters in a string using a dictionary.
      
a="suvarna"
      
print(dict(counter('a')))
      
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    print(dict(counter('a')))
NameError: name 'counter' is not defined
print(dict(Counter(a)))
      
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    print(dict(Counter(a)))
NameError: name 'Counter' is not defined
from collections import Counter
a="suvarna"
      
print(dict(Counter(a)))
      
SyntaxError: multiple statements found while compiling a single statement
print(__import__('collections').Counter("suvarna"))

Counter({'a': 2, 's': 1, 'u': 1, 'v': 1, 'r': 1, 'n': 1})
print(dict(__import__('collections').Counter("suvarna")))

{'s': 1, 'u': 1, 'v': 1, 'a': 2, 'r': 1, 'n': 1}

print(_import_('collections').Counter("banana"))
      
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    print(_import_('collections').Counter("banana"))
NameError: name '_import_' is not defined. Did you mean: '__import__'?
print(__import__('collections').Counter("banana"))
...       
Counter({'a': 3, 'n': 2, 'b': 1})
>>> print(dict(__import__('collections').Counter("banana")))
...       
{'b': 1, 'a': 3, 'n': 2}
>>> a={2,4,5,8,1}
...       
>>> a.sort()
...       
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    a.sort()
AttributeError: 'set' object has no attribute 'sort'
>>> #15.	Sort a dictionary by values
...       
>>> a = {'maths': 85, 'science': 92, 'english': 88}
... #Method 1: Sort by values (ascending)
...       
>>> KeyboardInterrupt
>>> sorted_dict = dict(sorted(a.items(), key=lambda item: item[1]))
... print(sorted_dict)
... 
SyntaxError: multiple statements found while compiling a single statement
>>> a = {'maths': 85, 'science': 92, 'english': 88}
...       
>>> #Method 1: Sort by values (ascending)
...       
>>> sorted_dict = dict(sorted(a.items(), key=lambda item: item[1]))
...       
>>> print(sorted_dict)
...       
{'maths': 85, 'english': 88, 'science': 92}
>>> #Method 2: Sort by values (descending)
...       
>>> sorted_dict = dict(sorted(a.items(), key=lambda item: item[1], reverse=True))
...       
>>> print(sorted_dict)
...       
{'science': 92, 'english': 88, 'maths': 85}
