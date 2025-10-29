#activity 1:
import random

print("NUMBER GUESS :)")
num = int(input("Try to guess my number from 1 - 10 : "))
v = random.randint(0, 10)
print(v)

if num == v:
    print("You win :{")
else:
    print("You lost :)")

#activity 2:
rps = input("Rock, Paper, Scissor, Shoot! ")
v = random.randint(1, 3) #1 = Rock, 2 = Scissors, 3 = Paper
wol = 0

while wol == 0:
    if rps == "Rock" or rps == "rock" and v == 1:
        print("Rock V.s. Rock, it is a tie!!!")
        break
    elif rps == "Rock" or rps == "rock" and v == 2:
        print("Rock V.s. Sciccors, you win!!!")
        break
    elif rps == "Rock" or rps == "rock" and v == 3:
        print("Rock V.s. Paper, you lose!!!")
        break
    elif rps == "Scissor" or rps == "scissor" and v == 1:
        print("Scissor V.s. Rock, you lose!!!")
        break
    elif rps == "Scissor" or rps == "scissor" and v == 2:
        print("Scissor V.s. Scissor, it's a tie!!!")
        break
    elif rps == "Scissor" or rps == "scissor" and v == 3:
        print("Scissor V.s. Paper, you win!!!")
        break
    elif rps == "Paper" or rps == "paper" and v == 1:
        print("Paper V.s. Rock, you win!!!")
        break
    elif rps == "Paper" or rps == "paper" and v == 2:
        print("Paper V.s. Scissor, you lose!!!")
        break
    elif rps == "Paper" or rps == "paper" and v == 3:
        print("Paper V.s. Paper, it's a tie!!!")
        break

#activity 3:
import math
print("The Floor and Ceiling value of 23.56 are:", str(math.ceil(23.56)),",", str(math.floor(23.56)))