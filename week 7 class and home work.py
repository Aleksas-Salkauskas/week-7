# =======================class\work=======================
# --------------------task1--------------------------
# text="hello world"
# vowels="aeiou"
# count=0
# for c in text:
#    if c not in vowels:
#        count+=1
# print(f"vowels = {count}")
# print(text.count("l"))
# ----------------------task2-------------------------
# text="hel   lo w o  rl d"
# vowels="aeiou"
# count=0
# result=""
#
# for char in text:
#     if char !=" ":
#         result +=char
# print(result)
# -----------------------task3--------------------------
# text="madam"
# if text==text[::-1]:
#     print ("polindrome")
# else:
#     print ("not polindrome")
# ------------------------task4--------------------------
# text="hello world22345"
# num=0
# alfa=0
# for c in text:
#     if c.isnumeric():
#         num +=1
#     elif c.isalpha():
#         alfa+=1
# print(num)
# print(alfa)
# -------------------------task5---------------------------
# text="hello world i missed you"
# new=""
# for i in range(len(text)):
#     if i %2==0:
#         new+=text[i].upper()
#     else:
#         new += text[i].lower()
#
# print(new)
# --------------------------task6--------------------------
# text = ("hello world i love programming you")
# textList=text.split()
# maxWord=""
# l=0
# for i in range(len(textList)):
#     if len(textList[i]) > l:
#         maxWord=textList[i]
#         l = len(textList[i])
# print(maxWord)
# ----------------------------task7-----------------------
# text = ("hello world i love programming you")
# print(max(text.split(), key=len))
# ------------------------------task8---import libraries-------------------
# import math
# print(math.pi)
# print(math.pow(2,3))
# print(math.factorial(5))
# print(math.fabs(4))
# ------------------------------task9------------------------------------
# from random import randint
# for i in range(3):
#     print("step ",i+1)
#     print(randint(1,5))
#     print(randint(-10,10))
#     print(randint(-10,5))
# -------------------------------task10----------------------------------
# import random
# text = ("Roman Ania Damian Ilja Alex ")
# textSplit=text.split()
# print(textSplit)
# randn=random.randint(0,len(textSplit) -1)
# print(textSplit[randn])
# ------------------------task11------------------------------
# import random
# text = ("Roman Ania Damian Ilja Alex ")
# textSplit=text.split()
# print(random.choice(textSplit))
# # ------------------------task12-------------------------------
# text=[1,1,1,1,1,1,3,4,66,5,3,2,3,5,7,9,9,]
# print(text)
# text2={1,1,1,1,1,1,3,4,66,5,3,2,3,5,7,9,9,}
# print(text2)
# ----------------------task13------------------------------

# ----------------------------------hommework--------------------------------------
import random

users=[]
print("-----------Welcome-----------")
print(f"list of players:{users}")

while True:
    answer = input("Enter command: ")

    if answer == "1":
        while True:
            user = input("Enter new player: ")
            if user.isalpha():
                users.append(user.lower())
                print(f"list of players: {users}")
            else:
                print("Wrong name. User not added, ")
                break

    if answer == "2":
        user = input("Enter player name to delete:")
        if user.isalpha():
            if user.lower() in users:
                users.remove(user.lower())
                print(f"list of players:{users}")
            else:
                print("This user not in list")
        else:
            print("Wrong name. User not removed")

    if answer == "3":
        if users:
            print(f"Winner of game is: {random.choice(users)}. Congrats!")
        else:
            print("No users to choose from")

    if answer == "4":
        print(f"list of players: {users}")

    if answer == "5":
        users = list(set(users))
        print(f"list of players without copies: {users}")

    if answer == "6":
        users.clear()
        print("List is empty now.")

    if answer == "7":
        if users:
            winner = random.choice(users)
            print(f"The winner is: {winner}")
            users.remove(winner)
            print(f"list of players now: {users}")
        else:
            print("No users to choose winner from.")

    if answer == "exit":
        break

    else:
        print("""
Wrong command!
Command list:
1 - Add player
2 - Remove player
3 - Choose random winner
4 - Show all players
5 - Make random fair
6 - Clear all players
7 - Choose winner and remove from list
exit - End the game
""")







