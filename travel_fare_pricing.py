n = 3
while n > 0:
    print(f"\n--- Passenger {4 - n} ---")  # Shows Passenger 1, Passenger 2, Passenger 3
    fare_price = 200.0  # Reset price for each passenger!
    is_student = input("Are you a student? YES or NO: ")
    try:
        days_before_departure = int(input("How many days before departure are you booking? "))
    except ValueError:
        print("Please enter a valid number. Defaulting to 0 days.")
        days_before_departure = 0
    try:
        group_size = int(input("How many people are in your group (including you)? "))
    except ValueError:
        print("Please enter a valid number. Defaulting to 1 person.")
        group_size = 1
    # Three independent if blocks
    if is_student == "YES":
        fare_price *= 0.80        # 20% student discount
    if days_before_departure > 45:
        fare_price *= 0.90        # 10% early booking discount
    if group_size >= 6:
        fare_price *= 0.85        # 15% group travel discount
    print("Your final fare price is: $", round(fare_price, 2))
    n = n - 1  # Decrease counter by 1 each iteration