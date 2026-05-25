Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#join()
a="python","java","c"
"".join(a)
'pythonjavac'
" ".join(a)
'python java c'
"k".join(a)
'pythonkjavakc'

b="python "
"k".join(b)
'pkyktkhkoknk '
b="python"
"k".join(b)
'pkyktkhkokn'


#concatenation
a="python"
b="course"
print(a+b)
pythoncourse

a="code"
\b="gnan"
SyntaxError: unexpected character after line continuation character
\
  b="gnan"
SyntaxError: unexpected indent
print(a+b)
codecourse

#real time
fname="suvarna"
lname="ch"
print(fname+lname)
suvarnach
print(fname+" "+lname)
suvarna ch
print(fname.title()+" "+lname.title())
Suvarna Ch
print((fname+" "+lname).title())
Suvarna Ch

#formatting
a=5;b=6
print(a+b)
11
print("The sum is",a+b)
The sum is 11
>>> print("the subtraction is",a-b)
the subtraction is -1
>>> city="vja"
>>> print("the city is",city)
the city is vja
>>> 
>>> #format method
>>> a="motu"
>>> b="patlu"
>>> print("hello {}{}".format(a,b))
hello motupatlu
>>> print("hello {} {}".format(a,b))
hello motu patlu
>>> print("hello {} hello {}".format(a,b))
hello motu hello patlu
>>> print('hello {}hello{}".format(a,b))
...       
SyntaxError: unterminated string literal (detected at line 1)
>>> print("hello {}hello{}".format(a,b))
...       
hello motuhellopatlu
>>> print("hello {}\nhello{}".format(a,b))
...       
hello motu
hellopatlu
>>> 
>>> #f string
...       
>>> a="harry"
...       
>>> b="potter"
...       
>>> print(f"hello {a}{b})
...       
SyntaxError: unterminated f-string literal (detected at line 1)
>>> print(f"hello {a}{b}")
...       
hello harrypotter
>>> print(f"hello {a} {b}")
...       
hello harry potter
>>> print(f"hello {a} hello{b}")
...       
hello harry hellopotter
