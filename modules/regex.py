#regular expressions(regex)
'''a="codegnan is in vijayawada"
print(a)'''

'''a="codegnan\nis\tin\nvijayawada"
print(a)'''

#rstring (unmodified)it's like f" string
'''a=r"codegnan\nis\tin\nvijayawada"
print(a)'''

#compile(),search(),findall(),split(),sub()
#sequence characters
'''\w-> it matches alphanumeric
\W-> it matches non-alphanumeric
\d-> it matches any digits
\D-> it matches non digits
\s-> it represents white spaces
\S-> it represents non-white spaces'''

#compile()
import re
a="map cap cat dog donkey monkey maths money cash mat"
'''b=re.compile(r"m\w\w\w")
print(b)
#in compile print as it is in b so we go to search

#search()
c=b.search(a)
print(c)'''

d=re.search(r"m\w+",a)#we want \w 3 letters so we can use +
print(d)

#findall()
e=re.findall(r"m\w+",a)
print(e)
#like that i want all d letters
f=re.findall(r"d\w+",a)
print(f)

f=re.findall(r"c\w+",a)
print(f)

#split()
'''x=re.split(r"d",a)#in this one letter missed
print(x)

y=re.split(r"d\w",a)#in this two letter missed.so how many letters  u want to miss add \w
print(y)

z=re.split(r"\s",a)
print(z)

z=re.split(r"\S",a)
print(z)

#sub() it means replace
z=re.sub(r"maths","science",a)
print(z)

z=re.sub(r"m","k",a)
print(z)'''
#
import re
p="1 45 67 cap dog 90 fan 26 100 donkey"
q=re.search(r"\d+",p)
print(q)

r=re.findall(r"\d+",p)
print(r)

r=re.findall(r"\D",p)
print(r)

r=re.findall(r"\D+",p)
print(r)

#madam said this task
import re
a="year 2026 month 2 date 16"
b=re.search(r"\d+",a)
print(b)

b=re.search(r"\D+",a)
print(b)

b=re.findall(r"\D+",a)
print(b)



