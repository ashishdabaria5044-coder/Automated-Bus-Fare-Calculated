def calculate_fare():
    print("--- 🎫 Smart Bus Fare System ---")
    try:
        dist = float(input("Enter distance in km: "))
        print("1. Regular | 2. Student | 3. Senior Citizen")
        cat = input("Select category (1/2/3): ")

        base_rate = 5 # 5 Rs per km
        total = dist * base_rate

        if cat == '2': total *= 0.5  # 50% Student Discount
        elif cat == '3': total *= 0.7 # 30% Senior Discount

        print(f"\nFinal Fare: Rs. {total:.2f}")
    except ValueError:
        print("Invalid input!")

calculate_fare()
