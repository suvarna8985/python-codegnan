#variable length arguments
#defination:variable length arguments are automatically stored in tuple by using * arguments

def check(*a):
    print(a)
    print(type(a))
check()

b=[2,3,4,5,6,7]
check(*b)

c={2,3,4,5,6,7,8}
check(*c)

d={"year":2026,"month":2}
check(*d)


'''def check1(*a):
    d=2#creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float,complex):
            d=d+i
            print(d)
check1()
check1(2,3,4,5,6)
check1(1,2,3.5,6.2,6,7)
check1(1,2,3,4,5,6.2,7.5,5+6j,"python")'''
#up to string add d value to the i,when the string it through a error


