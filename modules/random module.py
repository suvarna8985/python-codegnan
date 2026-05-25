#random module:
#sample

'''import random
a=random.sample(range(10,40),5)
print(a)'''

#randint()
'''import random
a=random.randint(10,15)
print(a)'''

#choice()
import random
a=[10,20,30,40,50,60]
b=random.choice(a)
print(b)

'''import random
a=["red","black","white","purple"]
b=random.choice(a)
print(b)'''

#task
'''import random
while True:
    input("enter the roll of dice")
    a=random.randint(1,6)
    print(a)
    option=input("roll again?(y/n)")
    if option=="y":
        continue
    elif option=="n":
        break
    else:
        print("invalid")'''
    
