Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict
a={"name":"suvarna","birth of month":6,"year":1994}
print(a)
{'name': 'suvarna', 'birth of month': 6, 'year': 1994}
type(a)
<class 'dict'>

b={"name","birth of month","year"}
type(b)
<class 'set'>

#methods
a={"name":"suvarna","birth of month":6,"year":1994}
print(a)
{'name': 'suvarna', 'birth of month': 6, 'year': 1994}

#keys
a.keys()
dict_keys(['name', 'birth of month', 'year'])
a.values()
dict_values(['suvarna', 6, 1994])
a.items()
dict_items([('name', 'suvarna'), ('birth of month', 6), ('year', 1994)])

#update()
a.update({"mailid":"suvarnachepuri123@gmail.com"})
a
{'name': 'suvarna', 'birth of month': 6, 'year': 1994, 'mailid': 'suvarnachepuri123@gmail.com'}
#i want to update one or more
a.update({"mailid":"suvarnachepuri123@gmail.com"},{"institute":"codegnan"})
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.update({"mailid":"suvarnachepuri123@gmail.com"},{"institute":"codegnan"})
TypeError: update expected at most 1 argument, got 2
so then
SyntaxError: invalid syntax
#so then
a.update({"mailid":"suvarnachepuri123@gmail.com","institute":"codegnan"})
a
{'name': 'suvarna', 'birth of month': 6, 'year': 1994, 'mailid': 'suvarnachepuri123@gmail.com', 'institute': 'codegnan'}

#setdefault
a={"city":"vja","state":"ap"}
a.setdefault("country","india")
'india'
a
{'city': 'vja', 'state': 'ap', 'country': 'india'}

#accessing
a={"name":"suvarna","place":"vja"}
a["name"]
'suvarna'
a["place"]
'vja'

#pop()
a={"date":9,"day":"friday","time":4}
a.pop()
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("time")
4
a
{'date': 9, 'day': 'friday'}
a.popitem()
('day', 'friday')
>>> a
{'date': 9}
>>> a.pop(9)
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    a.pop(9)
KeyError: 9
>>> 
>>> #get
>>> a={"colour":"black","food":"biryani"}
>>> a.get("food")
'biryani'
>>> a
{'colour': 'black', 'food': 'biryani'}
>>> 
>>> #len()
>>> len(a)
2
>>> 
>>> #count()
>>> a.count("colour")
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    a.count("colour")
AttributeError: 'dict' object has no attribute 'count'
>>> 
>>> #it does'n allow any duplicate values
>>> a={"name":"suvarna","year":2026,"name":"sweety"}
>>> a
{'name': 'sweety', 'year': 2026}
>>> a={"name":"suvarna","year":2026,"name1":"suvarna"}
>>> a
{'name': 'suvarna', 'year': 2026, 'name1': 'suvarna'}
>>> 
>>> #copy()
>>> a={"year":2026,"date":9}
>>> a.copy()
{'year': 2026, 'date': 9}
>>> a.clear()
>>> a
{}
>>> b={}
>>> b.update({"name":"pooja"})
>>> b
{'name': 'pooja'}
