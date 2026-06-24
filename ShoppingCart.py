# I included a fuction to award random gifts and also take it back when user no longer qualifies
# I also included a function to replace existing items with new items and 10% discount for users whose items cost $100 and above

import random

print("Welcome to the Shopping Cart Promotion Program!")
print()
print("A free gift is awarded to any individual with items exceeding 10 in their shopping cart")
print("And a 10$ discount is awarded to individuals with total price exceeding $100")
print()
print("Now let's go shopping!")

print("Please choose from the shopping menu below(pick by their numbers): ")

shopping_cart = []
prices = []
bonus_items = ["hand cream", "comb", "power bank", "face cream", "diary", "rice cooker", "blender"]

bonus_item = None
menu_option = 0


while menu_option != 6:
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Replace item")
    print("6. Quit")

    print()

    menu_option = int(input("Please enter an action: "))

    print()

    if menu_option == 1:
        item = input("What item would you like to add? ").title()
        price = float(input(f"What is the price of '{item}'? "))
        shopping_cart.append(item)
        prices.append(price)
        print(f"'{item}' has been added to your shopping cart")

        # Awards the user a bonus item when the number of items in shopping cart reaches or exceeds 10

        if len(shopping_cart) >= 10 and bonus_item is None:
            bonus_item = random.choice(bonus_items)

            shopping_cart.append(bonus_item)
            prices.append(0.0)
            print(f"Congratulations! You earned a Free Gift!: {bonus_item}")

        print() 

    elif menu_option == 2:
        human_count = 0
        print(f"The contents of your shopping cart are: ")
        
        for i in range(len(shopping_cart)):
            item = shopping_cart[i] 
            price = prices[i]
            human_count +=  1 
            print(f"{human_count}. {item} - ${price:.2f}") 
        print()           
        
    elif menu_option == 3:

        initial_items = len(shopping_cart)

        if initial_items == 0:
           print("Your shopping cart is empty. There is nothing more to remove.")
        else:
           
            item_number = 0

            while item_number < 1 or item_number > initial_items:
                item_number = int(input("Which item would you like to remove? "))

                if item_number < 1 or item_number > initial_items:
                    print("Invalid choice. Item is out of range")
                
            removed_item = shopping_cart.pop(item_number - 1)
            prices.pop(item_number - 1)
            print(f"'{removed_item.title()}' has been removed")

            initial_items = len(shopping_cart)

        # Removes the bonus item when the number of items in the shopping cart is no longer >= 10
            if bonus_item in shopping_cart:
               initial_items -= 1

            if initial_items < 10 and bonus_item in shopping_cart:
               bonus_index = shopping_cart.index(bonus_item)

               shopping_cart.pop(bonus_index)
               prices.pop(bonus_index)


               print(f"Bonus item '{bonus_item.title()}' removed because you no longer qualify for it.")
               bonus_item = None

            print("The new content of your shopping cart is: ")

            human_count = 0
            for i in range(len(shopping_cart)):
                item = shopping_cart[i]
                price = prices[i]
                human_count += 1
                print(f"{human_count}. {item} - ${price:.2f}")

        print()    
            
    elif menu_option == 4:
        total = 0
        for price in (prices):
            total += price

            # User is awarded a 10% discount when total price of is >= $100

        if  total >= 100:
            discount = total * (10 /100)
            total_price = total - discount
            print("Congratulations! You earned a discount!")
            print(f"Discount: 10%")
            print(f"The new total price is: ${total_price:.2f}") 
            
        else:
            total_price = total
            print(f"The total price of the items in your shopping_cart is: ${total_price:.2f}")
            print("Add more items for a discount next time!")
        

        print()    

   # The user is allowed to replace an existing item with a new item
    elif menu_option == 5:
        replace = 0
        while replace < 1 or replace > len(shopping_cart):
            replace = int(input("Which item do you want to replace? "))
            if replace < 1 or replace > len(shopping_cart):
                print("Invalid! Item is out of range")

        index = replace - 1

        old_item = shopping_cart[index]  
        old_price = prices[index]     

        new_item = input("What item do you want to replace this item with? ").title()
        new_price = float(input(f"What is the price of '{new_item}'"))

        shopping_cart[index] = new_item
        prices[index] = new_price

        print(f"'{old_item.title()}' replaced with '{new_item}'")  

        print("The new content of your shopping cart is: ")

        human_count = 0
        
        for i in range(len(shopping_cart)):
            human_count += 1
            item = shopping_cart[i]
            price = prices[i]
            
            print(f"{human_count}. {item} - ${price:.2f}")
           
    elif menu_option == 6:
        print("Thanks for your time. Enjoy the rest of your day!")  
          
    else:
        print("Invalid response, pick from the menu options")        
      