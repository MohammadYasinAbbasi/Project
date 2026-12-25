name_items = {}
price_items = {}
quantity_items = {}
num = 0
while True:
    print("╔═════╦══════════════╗")
    print(f"║{1:^5}║{'Add item':^14}║")
    print(f"║{2:^5}║{'Remove item':^14}║")
    print(f"║{3:^5}║{'Total Price':^14}║")
    print(f"║{0:^5}║{'Exit Program':^14}║")
    print("╚═════╩══════════════╝")
    menu = int(input("Enter your choice: "))
    if menu == 1:
        num += 1
        name_items[num] = input("Enter the item name: ")
        price_items[num] = int(input("Enter the price of the item: "))
        quantity_items[num] = int(input("Enter the quantity of items: "))
        print(f"Item added (No. {num})")
    elif menu == 2:
        number = int(input("Enter the item number: "))
        if number in name_items:
            del name_items[number]
            del price_items[number]
            del quantity_items[number]
            print("Item removed")
        else:
            print("Item not found")
    elif menu == 3:
        if not name_items:
            print("List is empty")
        else:
            total = 0
            print("╔═════╦══════════════╦══════════════════╦══════════════╦══════════════════╗")
            print(f"║{'No':^5}║{'Name':^14}║{'Price':^18}║{'Quantity':^14}║{'Payable':^18}║")
            print("╠═════╬══════════════╬══════════════════╬══════════════╬══════════════════╣")
            for n in name_items:
                payable = price_items[n] * quantity_items[n]
                price_text = f"{price_items[n]:,} Toman"
                payable_text = f"{payable:,} Toman"
                print(f"║{n:^5}║{name_items[n]:^14}║{price_text:^18}║{quantity_items[n]:^14}║{payable_text:^18}║")
                total += payable
            if total < 500000:
                discount = 0
            elif total < 2000000:
                discount = 5
            else:
                discount = 10
            discount_price = total * discount // 100
            total -= discount_price
            tax = total * 10 // 100
            total += tax
            discount_text = f"{discount}% (-{discount_price:,} Toman)"
            tax_text = f"{tax:,} Toman"
            total_text = f"{total:,} Toman"
            print("╠═════╩═══════╦══════╩══════════════════╩══════════════╩══════════════════╣")
            print(f"║{'Discount':^13}║{discount_text:^59}║")
            print("╠═════════════╬═══════════════════════════════════════════════════════════╣")
            print(f"║{'Tax (10%)':^13}║{tax_text:^59}║")
            print("╠═════════════╬═══════════════════════════════════════════════════════════╣")
            print(f"║{'Total Price':^13}║{total_text:^59}║")
            print("╚═════════════╩═══════════════════════════════════════════════════════════╝")
            break
    elif menu == 0:
        print("Program closed")
        break
    else:
        print("Invalid choice")
