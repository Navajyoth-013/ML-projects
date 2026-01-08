indian = ["samosa", "idli", "dosa", "vada", "biryani"]
chinese = ["noodles", "manchurian", "fried rice", "dimsum", "spring roll"]
italian = ["pasta", "pizza", "lasagna", "risotto", "gnocchi"]

dish = input("Enter the dish name: ").lower()

if dish in indian:
    print("indian")
elif dish in chinese:
    print("chinese")
elif dish in italian:
    print("italian")
else:
    print("Dish not found in the database.")
# This program checks which cuisine a given dish belongs to.