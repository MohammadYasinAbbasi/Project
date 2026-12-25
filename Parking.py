import time
price = 200000
next_price = 150000
max_price = 1500000
cars = {}
while True:
    print("╔═════╦═════════════════════╗")
    print(f"║{1:^5}║{'Car Entry':^21}║")
    print(f"║{2:^5}║{'Car Exit':^21}║")
    print(f"║{0:^5}║{'Exit Program':^21}║")
    print("╚═════╩═════════════════════╝")
    menu = int(input("Enter your choice: "))
    if menu == 1:
        car = input("Enter the car code: ")
        if car in cars:
            print("Car already exists!")
        else:
            cars[car] = time.time()
            print("Car added!")
    elif menu == 2:
        car = input("Enter the car code: ")
        if car in cars:
            parking_time = int((time.time() - cars[car]) // 60)
            if parking_time <= 15:
                total_price = 0
            else:
                total_price = price
                extra_minutes = parking_time - 60
                while extra_minutes > 0:
                    total_price += next_price
                    extra_minutes -= 60
                if total_price > max_price:
                    total_price = max_price
            print(f"Parking Time: {parking_time} minutes")
            print(f"Final Price: {total_price:,.0f} Toman")
            del cars[car]
            print("Car removed!")
        else:
            print("Car not found!")
    elif menu == 0:
        print("Program closed.")
        break
    else:
        print("Invalid choice!")