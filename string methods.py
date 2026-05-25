Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#String methods
#len()
a="codegnan"
len(a)
8
a="python full stack course"
len(a)
24

b=""
len(b)
0
c=" "
len(c)
1


#count()
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("twinkle")
2
a.count("t")
5
a.count(" ")
3
a.count("k")
2


#find a string
a="code"
a[2]
'd'
a.find("e")
3
a.find("c')
       
SyntaxError: unterminated string literal (detected at line 1)
a.find("c")
       
0

b="pooja"
       
b.find("o")
       
1
b[1:3]
       
'oo'
b.find("s")
       
-1

#escape sequences
       
#\n->new line
       
#\t->tab space=4spaces
       
a="name\nmailid\tmobile no\naddress"
       
print(a)
       
name
mailid	mobile no
address
a="name:Y.V.Suvarna\nmail id:suvarnachepuri123@gmail.com\tmobile No:7995324888\nAddress:Rayanapadu,Vijayawada Rural"
       
print(a)
       
name:Y.V.Suvarna
mail id:suvarnachepuri123@gmail.com	mobile No:7995324888
Address:Rayanapadu,Vijayawada Rural
>>> 
>>> #replace
...        
>>> a="wait until you succeed"
...        
>>> a.replace("wait","work")
...        
'work until you succeed'
>>> 
>>> #upper
...        
>>> a="python"
...        
>>> a.upper(0
... 
... 
...  a.upper()       a
...         
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> a.upper()
...         
'PYTHON'
>>> #lower()
...         
>>> b="PYTHON"
...         
>>> b.lower()
...         
'python'
>>> c="python course"
...         
>>> c.capitalize()
...         
'Python course'
>>> c.title()
...         
'Python Course'
>>> d="i am in the class"
...         
>>> d.title()
...         
'I Am In The Class'
