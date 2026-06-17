import random 
target=random.randint(1,100)
while True:
    user=(input("guess no or quit(q):"))
    if(user=="q"):
       break
    user=int(user)
    if(user==target):
        print("success: correct!")
        break
    elif(user<target):
        print("your number is less")
    else:
        print("your number is too big")
    

print("___game over___")
