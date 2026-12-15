player_name = input("Enter Your Hero's name: ").upper()
Replays = 6
inventory = ["Healing Potion", "Poison", "Arrows"]

while Replays >=1:
    try:
        player_xp = int(input("Enter Player Xp (e.g., 70 or 120: "))
          
    except ValueError:
        print("Enter Valid Number!")
        continue

    print("\n--- PROCESSING GAME MECHANIC ENGINE ---\n")

    if player_xp >= 100: 
        rank = "Elite Knight"
        weapon_unlocked = "Laser sword"
        inventory.append("Light Armor")   
        print(f"Congratulation {player_name}! You Have Leveled Up.")
        if "Poison" in inventory:
         print("Bonus Achievement: Flawless Victory!")
        break   
        
    else:
        rank = "recruit"
        weapon_unlocked = "Wooden Sword"
        missing_xp = 100 - player_xp
        print(f"Welcome {player_name}! You Need {missing_xp} more to Level Up.")

        if "Poison" in inventory:
            inventory.remove("Poison")
            print("You Used Poison")
        Replays -= 1
          
        if Replays >= 1:
            print(f"{player_name}! You Have {Replays} Replays Remaining. Try Again Carefully.")

        else:
            print("Game Over!")
                    
print("\n--- Current Inventory Status ---\n")
print("Player Character Title", rank)
print("Current Equipped Weapon: ", weapon_unlocked)
print("Unlocked Inventory Items: ")

for items in inventory:
     print("_", items)
