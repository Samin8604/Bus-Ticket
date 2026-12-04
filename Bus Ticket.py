total_seats = 40
ticket_price = 800
tickets_sold = 0
total_money = 0

while True:

    print("1. Buy Tickets")
    print("2. Check Available Seats")
    print("3. Today's Sales Report")
    print("4. Close Counter")

    choice = input("Enter your choice: ")

    # Option 1: Buy Tickets
    if choice == "1":

        quantity = input("How many tickets do you want? ")

        if not quantity.isdigit():
            print("Invalid quantity! Please enter a number.")

        elif int(quantity) <= 0:
            print("Ticket quantity must be greater than zero.")

        else:
            quantity = int(quantity)

            if quantity > total_seats:
                print(f"Sorry, only {total_seats} seats are available.")

            else:
                passenger_type = input("Enter passenger type (General/Student/Child): ").lower()

                if passenger_type == "general":
                    price = ticket_price

                elif passenger_type == "student":
                    price = ticket_price * 0.80

                elif passenger_type == "child":
                    price = ticket_price * 0.50

                else:
                    print("Invalid passenger type!")
                    continue

                subtotal = price * quantity

                discount = 0

                if quantity >= 5:
                    discount = 100

                final_price = subtotal - discount

                total_seats -= quantity
                tickets_sold += quantity
                total_money += final_price

                print("Passenger Type:", passenger_type.capitalize())
                print("Number of Tickets:", quantity)
                print("Price per Ticket: ৳", price)
                print("Subtotal: ৳", subtotal)
                print("Group Discount: ৳", discount)
                print("Total Amount: ৳", final_price)
                print("Remaining Seats:", total_seats)
            

                if total_seats == 0:
                    print("Sorry No seat Left! ")

    # Option 2: Available Seats
    elif choice == "2":
        print("Available Seats:", total_seats)

    # Option 3: Sales Report
    elif choice == "3":
        print("\n===== TODAY'S SALES REPORT =====")
        print("Total Tickets Sold:", tickets_sold)
        print("Total Money Collected: ৳", total_money)
        print("Available Seats:", total_seats)

    # Option 4: Close Counter
    elif choice == "4":

        print("Total Tickets Sold:", tickets_sold)
        print("Total Money Collected: ৳", total_money)
        print("Available Seats:", total_seats)
        print("Counter Closed. Goodbye!")
        break

    else:
        print("Please enter a valid option.")