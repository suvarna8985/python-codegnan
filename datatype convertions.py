Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #Data type conversions
>>> #int
>>> int(3)
3
>>> int(4.9)
4
>>> int('python')
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int('python')
ValueError: invalid literal for int() with base 10: 'python'
>>> int(3+6j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(3+6j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
>>> int(False)
0


#float

float(2)
2.0
float(3.9)
3.9
float("python")
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    float("python")
ValueError: could not convert string to float: 'python'
float(4+4j)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    float(4+4j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0


#srt

str(4)
'4'
str(5.8)
'5.8'
str('family')
'family'
str(4+5j)
'(4+5j)'
str(True)
'True'
str(False)
'False'


#bool

bool(2)
True
bool(4.3)
True
bool('family')
True
bool(5+4j)
True
bool(True)
True
bool(False)
False


#complex

complex(4)
(4+0j)
complex(4.9)
(4.9+0j)
complex('the')
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    complex('the')
ValueError: complex() arg is a malformed string
complex(5+6j)
(5+6j)
complex(True)
(1+0j)
complex(False)
0j
