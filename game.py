# Snake , Water, Gun

import random

Computer = random.choice([0, 1, -1])
your_num = input("Enter Your Choice: ")
your_dict = {"s":1,"w":0,"g":-1}
reverse_dict = {1:"snake",0:"water",-1:"gun"}
you = your_dict[your_num]
print(f"You Choose: {reverse_dict[you]}\nComputer Choose: {reverse_dict[Computer]}")

if(you==Computer):
    print("Match is tie")
else:
    if(Computer==1 and your_num==0):
        print("Computer Win")   
    elif(Computer==1 and your_num==-1):
        print("You Win")   
    elif(Computer==0 and your_num==-1):
        print("No effect")
    elif(Computer==0 and your_num==1):
        print("You Win")    
    elif(Computer==-1 and your_num==1):
        print("Computer Win")
    else:
        print("No effect")


