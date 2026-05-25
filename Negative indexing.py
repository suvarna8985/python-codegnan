Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #negative indexing
>>> a="time is very precious"
>>> a[-1]+a[-2]+a[-3]+a[-4]+a[-5]+a[-6]+a[-7]+a[-8]
'suoicerp'
>>> a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'precious'
>>> a[-10]+a[-11]+a[-12]+a[-13]
'yrev'
>>> a[-13]+a[-12]+a[-11]+a[-10]
'very'
>>> a[-16]+a[-15]
'is'
>>> a[-21]+a[-22]+a[-23]+a[-24]
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a[-21]+a[-22]+a[-23]+a[-24]
IndexError: string index out of range
>>> a[-21]+a[-20]+a[-19]+a[-18]
'time'
>>> 
>>> b="vijayawada is a royal city"
>>> b[-4]+b[-3]+b[-2]+b[-1]
'city'
>>> b[-10]+b[-9]+b[-8]+b[-7]
'roya'
>>> b[-10]+b[-9]+b[-8]+b[-7]+b[-6]
'royal'
>>> b[-12]
'a'
>>> b[-15]+b[-14]
'is'
>>> b[-26]+b[-25]+b[-24]+b[-23]+b[-22]+b[-23]+b[-22]+b[-21]+b[-20]+b[-19]+b[-18]+b[-17]
'vijayayawada'
