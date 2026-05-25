#calendar
'''import calendar
year=2025
month=3
print(calendar.month(year,month))'''
#whole year
'''import calendar
year=2027

print(calendar.calendar(year))'''

#run time
'''import calendar
a=int(input("enter the year"))
b=int(input("enter the month"))
print(calendar.month(a,b))'''

#date and datetime
'''from datetime import date
a=date.today()
print(a)'''

#if we want time
'''import datetime
a=datetime.datetime.now()
print(a)'''

#epoch time
'''import time
a=time.time()
print(a)

b=time.localtime(a)
print(b)

print(f"today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"today time is {b.tm_hour}-{b.tm_min}-{b.tm_sec}")
print(f"today day is {b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")'''




