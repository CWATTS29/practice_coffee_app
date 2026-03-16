class Coffee:
    # initializes coffee with name and price
    def __init__(self, name, price):
        # __init__ is a special method called a "constructor"
        # It automatically runs when a new Coffee object is created

        self.name = name 
        # self.name stores the name of the coffee (ex: "Latte", "Espresso")
        # "self" refers to the specific object being created

        self.price = price
        # self.price stores the price of that coffee item
        # This allows each coffee object to have its own price

class Order:
    # initializes order with empty list
    def __init__(self): # initializes empty items list
        self.items = [] # variable for items list for items to be stored

    # add coffee to order
    def add_item(self, coffee): # defines added item
        self.items.append(coffee) # adds item pulled from coffee class
        print(f"Added {coffee.name} to your order.") # prints the item added

    # calculate total price
    def total(self): # defines total for specific object being created
        return sum(item.price for item in self.items) # returns the sum of item price for item in item object

    # show order summary
    def show_order(self): # defines an order for objects
        if not self.items: # if no items
            print("No items in order.") # print statement in quotes
            return # or

        print("\nYour Order:") # print the objects in order
        
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.name} - ${item.price}")
        # Loop through each coffee in the order.
        # enumerate (adding a counter) gives each item a number starting at 1.

        print(f"Total: ${self.total()}\n") # prints the total

    # handle checkout process
    def checkout(self): # defines a checkout process
        if not self.items: # if there's no items
            print("Your cart is empty.") # print statement in quotes
            return # or

        self.show_order() # show the complete cart (items in the order)
        confirm = input("Proceed to checkout? (yes/no): ").strip().lower()
        # ask the user to confirm proceeding to checkout

        if confirm == "yes": # if yes 
            print("Order confirmed. Thank you!") # print statement in quotes
            self.items.clear() # removes all the items from the cart after checkout
        
        else: 
            # if looped through first two options with no result
            print("Checkout cancelled.") # print statement in quotes


# main program (outside the class)
def main(): # defining menu
    menu = [
        Coffee("Espresso", 2.5),
        Coffee("Latte", 3.5),
        Coffee("Cappuccino", 3.0),
        Coffee("Americano", 2.0),
    ]
    # menu creation

    order = Order() # Creates a new Order object to store the customer's selected coffee items

    while True:     # starts an infinite loop through menu until the user exits
        print("\n--- Coffee Menu ---") # prints menu items

        for i, coffee in enumerate(menu, 1):
            # loops through each coffee in menu giving it a # starting at 1
            print(f"{i}. {coffee.name} - ${coffee.price}")
            # prints the menu #, coffee name, and price

        print("5. View Order")
        print("6. Checkout")
        print("7. Exit")
        # prints other options/choices and their statement 

        choice = input("Choose an option: ") # ask user to select and option

        if choice in ['1', '2', '3', '4']: # if option 1-4 is choosen then
            order.add_item(menu[int(choice) - 1]) 
            # Convert the choice to a number and add that coffee to the order

        elif choice == '5': # if option 5 is choosen
            order.show_order() 
            # refers to the show.order() function to show the order

        elif choice == '6': # if option 6 is choosen
            order.checkout()
            # refers to the order.checkout() function to checkout

        elif choice == '7': # if option 7 is choosen
            print("Thanks for visiting. Goodbye!") # print statement in quotes
            break

        else: # if any other # is pushed that's not an option
            print("Invalid choice. Try again.")
            # print statement in quotes

if __name__ == "__main__":  # Checks if this file is being run directly
    main()  # Runs the main program function