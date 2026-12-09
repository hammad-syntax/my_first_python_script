player_name = input("Enter Your Hero's name: ")
player_xp = int(input("Enter Player Xp (e.g., 70 or 120: "))

print("\n--- PROCESSING GAME MECHANIC ENGINE ---")
if player_xp >= 100:
  rank = "Elite Knight"
  weapon_unloacked = "Laser sword"
  print(f"Congratulation {player_name}! You Have Leveled Up.")
else:
  rank = "recruit"
  weapon_unlocked = "Wooden Sword"
  missing_xp = 100 - player_xp
  print(f"Welcome {player_name}! You Need {missing_xp} more to Level Up.")
print("\n--- Current Inventory Status ---")
print("Player Character Title", rank)
print("Current Equipped Weapon: ", 'weapon_unlocked')
