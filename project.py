#Display program title
print("""==========================
PASSWORD STRENGTH ANALYZER
==========================""")
#Ask the user to enter a password
password = input("Enter Password: ")
#Initialize score variable
score = 0

#Check if password length is at least 8 characters
def check_password_length(password):
 if len(password) >= 8:
    return 2
 else:
    return 0
 
#Check whether the password contains at least one uppercase letter
def check_password_uppercase(password):
  for char in password:
   if char.isupper():
    return 2
  return 0

#Check whether the password contains at least one lowercase letter
def  check_password_lowercase(password):
  for char1 in password:
   if char1.islower():
    return 2
  return 0
   
#Check whether the password contains at least one number   
def check_password_num(password):
  for num in password:
   if num.isdigit():
    return 2
  return 0

#Check whether the password contains at least one special character
def check_password_special(password):
  for special in password:
    if not special.isalnum():
     return 2
  return 0  



#Calculate the total password score
score = check_password_length(password) + check_password_uppercase(password) + check_password_lowercase(password) + check_password_num(password) + check_password_special(password)

#Display the password score out of 10
print(f"Score: {score}/10")

#Determine password strength
if score <= 4:
  print("Password Strength: Weak")
elif score <= 8 :
  print("Password Strength: Medium")
else:
  print("Password Strength: Strong")



#Show suggestions if the password is not strong
if score < 10:
  print("""
Suggestions:For Stronger Password""")


if check_password_uppercase(password) == 0:
  print("-Add uppercase letters")

if check_password_lowercase(password) == 0:
  print("-Add lowercase letters")
 
if check_password_num(password) == 0:
  print("-Add numbers")

if check_password_special(password) == 0:
  print("-Add special charcters")

