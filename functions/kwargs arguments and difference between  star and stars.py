#kwargs(**) it allows only dict

def Details(**a):
    print(a)
    print(type(a))
Details()

d={"idnos":[10,20,30],
   "names":["sweety","honey","cuty"],
   "cities":["hyd","vja","vzg"]}
Details(**d)


'''def Details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
Details()

d={"idnos":[10,20,30],
   "names":["sweety","honey","cuty"],
   "cities":["hyd","vja","vzg"]}
Details(**d)'''

'''d={"idnos":[10,20,30],
   "names":["sweety","honey","cuty"],
   "cities":["hyd","vja","vzg"]}
e=d["idnos"]
print(e)'''

#both * and ** usage
'''def final(*a,**b):
    d=3#creating a variable
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("keys is ",i)
        print("value is",j)
final()
data=(2,3,4,5,4.2,3.4)
final(*data)
details={"idnos":[10,20,30],
   "names":["sweety","honey","cuty"],
   "cities":["hyd","vja","vzg"]}
final(**details)'''
