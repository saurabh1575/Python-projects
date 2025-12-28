#define the menu of restaurent
menu = {
    "pizza":40,
    "pasta":50,
    "burger":60,
    "salad":70,
    "coffee":80
}
#Greet
print("Welcome to the Nit Restro")
print("Pizza: Rs40\nPasta: Rs50\nBurger: Rs60\nsalad: Rs70\nCoffee: Rs80")

order_total = 0
item_1 = input("enter the name of item you want to order : ").lower()
if item_1 in menu:
    order_total += menu[item_1] #0+40(pizza)
    print(f"your item {item_1} has been added to your order")
else:
    print(f"Ordered item {item_1} is not avilable yet!")

another_order = input(" Do you want to add another item ? (yes/no)")
if another_order == "yes":
    item_2 = input("enter the name of second item =")
    if item_2 in menu:
        order_total += menu[item_2]    
        print(f"your item {item_2} has been added to your order")

    else:
        print(f"your item {item_2} is not avilable yet!") 

print(f"The total amount of item to pay is {order_total}")