# a-z
# 0-9
# . _ time 1
# @ time 1
# . 2 , 3
import re

email_condition = r"^[a-z]+[._]?[a-z0-9]+@[a-z]+\.[a-z]{2,3}$"

user_email = input("Enter Your Email: ")

if re.search(email_condition, user_email):
    print("Right Email")
else:
    print("Wrong Email")
