Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a="codegnan"
a[0]+a[1]+a[2]+a[3]
'code'
#slicing
a[0:4]
'code'
a[4:8]
'gnan'
a[:4]
'code'
a[4:]
'gnan'
#Task
b="simple is better than complex"
b[10:16]
'better'
b[22:29]
'complex'
b[0:5]
'simpl'
b[0:6]
'simple'
#Task
c="vizag is a city of Destiny"
c[0:5]
'vizag'
c[11:15]
'city'
c[19:26]
'Destiny'
#Negative slicing
d="work hard until you succeed"
d[-1:-8]
''
d[-28:-24]
'wor'

d[-28:-23]
'work'
d[-23:-19]
' har'
d[-23:-18]
' hard'
d[-18-13]
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    d[-18-13]
IndexError: string index out of range
d[-18:-13]
' unti'
d[-18-12]
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    d[-18-12]
IndexError: string index out of range
d[-18:-12]
' until'
d[-12:d[-6]
  d[-6]
  
SyntaxError: '[' was never closed
d
  
'work hard until you succeed'
d[-6:-1]
  
'uccee'
d[-5:0]
  
''
d[-5:-1]
  
'ccee'
>>> 
>>> d[-7:-1]
...   
'succee'
>>> d[-7:-0]
...   
''
>>> d[-7]
...   
's'
>>> d[-7:]
...   
'succeed'
>>> 
>>> e="Beautiful is better than ugly"
...   
>>> e[-16;-10]
...   
SyntaxError: invalid syntax
>>> e[-16:-10]
...   
'better'
>>> e[-29:-22]
...   
'Beautif'
>>> e[-29:-19]
...   
'Beautiful '
>>> e[-29:-20]
...   
'Beautiful'
>>> e[-4:]
...   
'ugly'
>>> 
>>> e[-29:]
...   
'Beautiful is better than ugly'
