GoldCoins = 12
SilverCoins = 15
BronzeCoins = 8
HasKey = True
HasMagicRing = False

GoldWorth = 10
SilverWorth = 5
BronzeWorth = 1

points = GoldCoins * GoldWorth + SilverCoins * SilverWorth + BronzeCoins * BronzeWorth

if points >= 200 or (HasMagicRing and points >= 150) and HasKey:
    print("you have unlocked the vault!")
else:
    print("you cant unlock the vault")


# loops

for i in range(1, 5):
    print(i)

for i in range(0, 5):
    print("P")

#1 
for number in range(1, 21):
    print(number, end=" ")

print()

for number in range(1, 21, 2):
    print(number, end=" ")    

print()

for number in range(1, 21, 3):
    print(number, end=" ")

print()

for number in range(1, 21, 4):
    print(number, end=" ")

print()
    
        


