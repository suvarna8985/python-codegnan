#Email Automation
import random
import math
import smtplib#simple mail transfer protocol library

digits="0123456789"
OTP=""

for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
otp=OTP+"This is my otp"
msg=otp

s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls()
s.login("suvarnachepuri123@gmail.com","ticb hgir nvrb qled")
user="suvarnachepuri123@gmail.com"
mail=input("enter the mail which you want to send otp")
s.sendmail(user,mail,msg)

while True:
    a=input("enter the otp")
    if a==OTP:
        print("it is correct")
    else:
        print("It is incorrect")
