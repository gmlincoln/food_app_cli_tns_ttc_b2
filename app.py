fav_food = []

while True:
    print("Welcome to the Favorite Food App!")
    print("0.Exit")
    print("1.Add Faourvite Food")
    print("2.Remove Food Item")
    print("3.View All Favorite Foods")
    
    choice = input("Enter your choice: ")
    
    if choice == '0':
        print("Thank for using the app!")
        break
    
    elif choice == '1':
        food_item = input("Enter the name of the food item to add: ")
        fav_food.append(food_item)
        
        print(f"{food_item} has been added to your favorite foods.")
        
    elif choice == '2':
        food_item = input("Enter the name of the food item to remove: ")
        
        if food_item in fav_food:
            fav_food.remove(food_item)
            print(f"{food_item} has been removed from your favorite foods.")
            
        else:
            print(f"{food_item} is not in your favorite foods.")
            
    elif choice == '3':
        
        if fav_food:
            print("Your Favorite Foods:")
            for index, food in enumerate(fav_food, start=1):
                print(f"{index}. {food}")
                
        else:
            print("Your favourite foods list is empty.")
        
    
    