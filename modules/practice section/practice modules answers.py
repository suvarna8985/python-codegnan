#modules practice
#1 a program to find square root, factorial, and power using the math module.
'''import math
a=math.sqrt(25)
print(a)'''

'''import math
a=math.factorial(5)
print(a)

import math
a=math.pow(2,4)
print(a)'''


#2 Generate a random number between 1 and 100 using the random module
'''import random
a=random.randint(1,100)
print(a)'''

#if we want random decimal number between  0 and 1
'''import random
a=random.random()
print(a)'''

#3 Print the current working directory using the os module
'''import os
print(os.getcwd())'''

#4 Print command-line arguments using the sys module.
'''import sys
print(" All command-line arguments:")
print(sys.argv)
#print(sys.argv[0])'''

#5 Print today's date using the datetime module
'''from datetime import date
a=date.today()
print(a)'''

#6 Print the calendar of a given month using the calendar module
'''import calendar
year = 2026
month=3
print(calendar.month(year,month))'''

#7 Find the value of π (pi) using a module
'''import math
a=math.pi
print(a)'''

#8 Generate a random OTP of 6 digits.
import random
a=random.randint(10000,999999)
print(a)






