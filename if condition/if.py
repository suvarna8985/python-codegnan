#if-conditions by using comparision operator
#<,>,<=,>=,!=,==
'''a=3
b=8
if a<b:
    print("true")'''

'''a=4
b=8
if a>b:
    print("greater")'''

'''a=10
b=20
if a<=b:
    print("less")'''

'''a=6
b=8
if b>=a:
    print("greater")'''

'''a=3
b=5
if a!=b:
    print("not equal")'''

'''a=10
b=10
if a==b:
    print("equal")'''

#real time
'''a=int(input("a value"))
b=int(input("b value"))
if a<b:
    print("less")'''


'''a=int(input("a value"))
if a>30:
    print("greater")'''


'''a="python"
if a=="python":
    print("true")'''

#if-conditions by using logical operator
#and,or,not
'''a=4
b=8
if a<b and b>a:
    print("true")'''


'''a=4
b=8
if a<=b and b>=a:
    print("true")'''

'''a=4
b=8
if a!=b and b==a:
    print("true")'''


'''a=10
b=20
if a<b or b>a:
    print("true")'''

'''a=12
b=14
if a<=b or b>=a:
    print("true")'''

'''a=5
b=6
if a!=b or a==b:
    print("true")'''

'''a=3
b=5
if not a<b:
    print("less")'''
    

'''a=3
b=5
if not a>b:
    print("less")'''

#real  time

'''a=int(input("a value"))
b=int(input("b value"))
if a<b and b>a:
            print("less")'''

'''a=int(input("a value"))
if a<9 and 15>a:
      print("less") '''

'''a="pooja"
if a=="pooja"or a!="pooja":
    print("true")'''
            

#if conditions by using identify operator
#is is not
'''a=3
if type(a) is int:
    print("it is int")'''

'''a=6
if type(a) is not int:
    print("true") '''

'''a=float(input("a value"))
if type(a) is float:
    print("it is float")'''

'''a="suvarna"
if type(a) is str:
    print("it is string")'''

'''a=10
if type(a) is not str:
    print("it is not string")'''

a=4+5j
if type(a) is complex:
    print("it is a complex")

a=4
if type(a) is not complex:
    print("it is not a complex")

a=True
if type(a) is bool:
    print("it is a boolean")

a="True"
if type(a) is bool:
    print("it is not a boolean")
    


#if conditions by using membership operator
#in,not in

'''a=[1,2,3,4,5,6,7,8,9,10]
if 10 in a:
    print("true")'''

'''a=[1,2,3,4,5,6,7,8,9,10]
if 10 not in a:
    print("true")'''


'''a=[1,2,3,4,5,6,7,8,9,10]
if 30 not in a:
    print("true")'''

'''a=[10,20,30,40,50]
b=int(input("a value"))
if b in a:
    print('true')'''

a=input("data")
if a=="python":
    print("true")
