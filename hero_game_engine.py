player_name = input("Enter Your Hero's name: ")
Replays = 6

while Replays >=1:
     player_xp = int(input("Enter Player Xp (e.g., 70 or 120: "))
     
     print("\n--- PROCESSING GAME MECHANIC ENGINE ---\n")

     if player_xp >= 100:
       rank = "Elite Knight"
       weapon_unlocked = "Laser sword"
       print(f"Congratulation {player_name}! You Have Leveled Up.")
       Replays = 0  
     else:
        rank = "recruit"
        weapon_unlocked = "Wooden Sword"
        missing_xp = 100 - player_xp
        print(f"Welcome {player_name}! You Need {missing_xp} more to Level Up.")
        Replays -= 1
          
        if Replays >= 1:
           print(f"{player_name}! You Have {Replays} Replays Remaining. Try Again Carefully.")

        else:
            print("Game Over!")
print("\n--- Current Inventory Status ---\n")
print("Player Character Title", rank)
print("Current Equipped Weapon: ", weapon_unlocked)


