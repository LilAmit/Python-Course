health = 25
mana = 50
weapon_enchanted = True

# can make an ultimate magic if i have enough mana and health
# or if my weapon is enchanted

if (health > 50 and mana >= 50) or weapon_enchanted:
    print("Cast an Ultimate Spell!")
else:
    print("Cannot cast an Ultimate Spell")

if health > 50 and (mana >= 50 or weapon_enchanted):
       print("Cast an Ultimate Spell xxxx")


mana1 = 80
cooldown = False

if mana1 >= 75:
     if not cooldown:
         print("Cast a Fireball!")
    else:
        print("Fireball is on cooldown")
else:
    print("Not enough mana")

IsPlayerAlive = True
InCombat = True

if IsPlayerAlive:
     if InCombat:
         if mana1 >= 75:
              if not cooldown:
                  print("Cast a Fireball!")
              else:
                   print("Spell not ready")
        else:
          print("Not enough mana")
    else:
     print("not in combat")   
else:
    print("Player is dead")                   

# 1
#num1 = -2
#num2 = 10
#num3 = 99

#if num1 >= 0 nad num2 >= 0 and num3 >= 0:
#    print("All positive")
#else:
#     print("at least one is not positive")

# 2
#num1 = 84
#num2 = 4     

#if num1 % 10 == num2:
#     print("Same")
#else:
#    print("Not same")

# 3 
#Line1 = 7  
#Line2 = 7
#Line3 = 7

#if Line1 == Line2 == Line3:
#    print("All lines are equal")
#elif Line1 == Line2 or Line2 == Line3 or Line1 == Line3:
#    print("only 2 lines are equal")

