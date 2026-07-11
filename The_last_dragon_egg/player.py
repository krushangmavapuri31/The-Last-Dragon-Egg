name = input("Enter your name: ")

print("1. Starks" 
      "2. Lannisters" 
      "3. Targaryens" 
      "4. GreyJoy" )

house = int(input("Please select your house (1-4): "))

match house:
    case 1:
        house = "Starks"
    case 2:
        house = "Lannisters"
    case 3:
        house = "Targaryens"
    case 4:
        house = "GreyJoy"
    case _:
        print("Invalid choice. Please select a valid house (1-4).")


health = int(input("Please enter your health points (1-100): "))

gold = int(input("Please enter your gold amount: "))

starting_location = {
    "Starks": "Winterfell",
    "Lannisters": "Casterly_Rock",
    "Targaryens": "Dragonstone",
    "GreyJoy": "Iron_islands"
}

inventory_item = {
    "Starks": "Valyrian_Steel_Sword",
    "Lannisters": "Golden_Shield",
    "Targaryens": "Dragon_Key",
    "GreyJoy": "Ancient_Map"
}

location_coordinates = {
    "Winterfell": (0, 0),
    "Dragonstone": (1, 1),
    "Kings_landing": (1, 0),
    "Iron_islands": (2, 0),
    "The_wall": (0, 1)
}

Player = {
    "Name": name,
    "House": house,
    "Health": health,
    "Gold": gold,
    "Starting_Location": starting_location[house],
    "Inventory": {inventory_item[house],},
    "Visited_Locations": {(location_coordinates[starting_location[house]])}

}


print(Player)