import random

data_list = "abcdefghijklmnopqrstuvwxyz0123456789"
charData = list(data_list)

password = str(input("password: "))
myguess = ""

while (myguess != password):
    myguess = random.choices(charData, k=len(password))
    print(myguess)
    myguess = "".join(myguess)

print("Your Password is: " + myguess)