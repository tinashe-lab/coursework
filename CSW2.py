name=input("Hello, what is your name?")
print("Hello," ,name, "welcome to Isaac's Stationary shop")

products = {
    "Pen":3,
    "Ruler":5,
    "Pencil Sharpener":2,
    "Pencil":2,
    "Mathematical Set":25,    
    "Calculator":40,
}    
 
basket={}


print("Items availbale:")
for item, price in products.items():
    print(item, "AED", price)

while True:
    choice = input(
        "\nWhat would you like to do? "
        "(type 'done' to finish, 'remove' to remove an item, 'view' to see your basket): "
    ).strip().lower()

    if choice == "done":
        break

    elif choice == "view":
        if not basket:
            print("Your basket is empty.")
        else:
            print("\nYour basket:")
            for item, quantity in basket.items():
                print(item, "x", quantity)

    elif choice == "remove":
        if not basket:
            print("Your basket is empty, nothing to remove.")
            continue

        print("Your basket contains:")
        for item, quantity in basket.items():
            print(item, "x", quantity)

        remove_item = input("What item would you like to remove? ").title()
        if remove_item in basket:
            basket[remove_item] -= 1
            if basket[remove_item] == 0:
                del basket[remove_item]
            print(remove_item, "removed from basket.")
        else:
            print("Item not in basket.")

    else:
        
        product = choice.title()
        if product in products:
            basket[product] = basket.get(product, 0) + 1
            print(product, "added to basket.")
        else:
            print("Item not available")


print("\nYour basket:")
total=0
for item, quantity in basket.items():
    price = products[item]
    total+=price*quantity
    print(item, "x",quantity,"-AED",price*quantity)

discount= total*0.20
final_price=total-discount

print("Total price: $", total)
print("You have earned a 20% discount!!!")
print("Final Total",final_price)

        

                  
