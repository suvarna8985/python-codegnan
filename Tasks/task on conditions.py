#task-1 voting
'''age=int(input("enter your age is"))
if age>=18:
    print("your eligible to vote")
else:
    print("your not eligible to vote")'''

#2 even or odd
'''num=int(input("enter a number"))
if num%2==0:
    print("it is even")
else:
    print("it is odd") '''

#3 name print
'''name=input("enter your name")
if name=="suvarna":
    print("welcome suvarna")
else:
    print("welcome Guest") '''
    
#4 multiple names
'''names=["suvarna","Ramana","bhargav","sai","roopa"]
a=input("enter your name").lower()
if a in names:
   print("welcome",a)
else:
    print("welcome guest") '''
#5 leap year
'''year=int(input("enter year"))
if year%4==0:
    print("it is a leap year")
else:
    print("it is not leap year")'''

#6 vowels,consonants
'''vowels=["a","e","i","O","u"]
a=input("enter a letter")
if a in vowels:
    print("it is vowel")
else:
    print("it is a consonant")'''

#7 social media nested if
'''username=input("enter your name")
password=int(input("enter your password"))
if username=="suvarnachepuri":
    if password==12345:
        print("login successfully")
else:
    print("invalid")'''
#8 if
'''username=input("enter your name").lower()
password=int(input("enter your password"))
if username=="suvarna chepuri" and password==12345:
     print("login successfully")
else:
    print("invalid")'''

#password string
'''username=input("enter your name").lower()
password=input("enter your password")
if username=="suvarna chepuri" and password=="suvarna@1234":
     print("login successfully")
else:
    print("invalid")'''

#cake names
'''cake_names=input("enter cake name")
if cake_names=="Red volvet cake":
     print("the cost is 1200")
elif cake_names=="choco almond":
     print("the cost is 1000")
elif cake_names=="Butter scotch":
     print("the cost is 800")
elif cake_names=="choclate":
     print("the cost is 600")
else:
     print("sorry cake is not available")'''

#pizzas
cost=int(input("enter the cost"))
if cost==1000:
     print("BBQ Pizza")
elif cost==800:
     print("Crispy chicken pizza")
elif cost==600:
     print("Panner pizza")
elif cost==400:
     print("corn pizza")
elif cost==200:
     print("French Fries& Coke")
else:
     print("sorry pizza not available")
