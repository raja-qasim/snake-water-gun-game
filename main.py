import random

computer = random.choice([-1, 0, 1])

youstr = input("Enter s for Snake, w for Water, g for Gun: ").lower()

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

you = youDict.get(youstr)

if you is None:
    print("Invalid choice!")
    exit()

print(f"You chose {reverseDict[you]}")
print(f"Computer chose {reverseDict[computer]}")

if computer == you:
    print("Draw")

elif (you == 1 and computer == -1) or \
     (you == -1 and computer == 0) or \
     (you == 0 and computer == 1):
    print("You Win!")

else:
    print("You Lose!")
