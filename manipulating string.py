#manipulating string methods
#split()
>>> a="python java c c++"
>>> a.split()
['python', 'java', 'c', 'c++']
>>> 
>>> b="i love python course"
>>> b.split()
['i', 'love', 'python', 'course']


#strip
>>> #rstrip(),#lstrip()
>>> a="   suvarna   "
>>> a.strip()
'suvarna'
>>> a.rstrip()
'   suvarna'
>>> a.lstrip()
'suvarna   '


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
