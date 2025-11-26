# Create a dictionary of food items
food = {
    "apple": 50,
    "banana": 10,
    "pizza": 120,

    "burger": 90,
    "idli": 30
}

# Take food item name from user
item = input("Enter the food item name: ").lower()

# Access value based on entered food item
if item in food:
    print("Price of", item, "is", food[item], "rupees")
else:
    print("Item not found in the list")