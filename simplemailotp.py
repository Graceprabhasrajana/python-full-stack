#Email Automation
#OTP generation
import random
import math
import smtplib #simple mail transfer protocol library

digits="0123456789"
OTP=""

for i in range(6):
    OTP+=digits[math.floor(random.random()*7)]
otp=OTP+" is your OTP"
msg=otp

s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls()
s.login("graceprabhasrajana@gmail.com","nxrs zqzg lszh ndiu")
user="graceprabhasrajana@gmail.com"
email=input("Enter the mail which you want to send OTP:")
s.sendmail(user,email,msg)

while True:
    a=input("Enter the OTP:")
    if a==OTP:
        print("OTP is correct")
        break
    else:
        print("Wrong OTP")
