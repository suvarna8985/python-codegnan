'''import random
import time
for i in range(10):
    a=random.randint(1000,9999)
    print(a)
    time.sleep(2)'''

'''import random
import time
for i in range(2):
    a=random.randint(100000,999999)#100000-smallest,999999-largest
    print(a)
    time.sleep(1)'''

#real time otp generator
import random
import time
for i in range(1):
    otp=random.randint(100000,999999)
    print("the otp is",otp)
    user_otp=int(input("enter user otp"))
    if user_otp==otp:
        print("Acess Granted")
    else:
        print("wrong otp")
    


