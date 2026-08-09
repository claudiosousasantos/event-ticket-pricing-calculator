n = 3
while n > 0:
    print(f"\n--- Attendee {4 - n} ---")  # Shows Attendee 1, Attendee 2, Attendee 3

    ticket_price = 150.0  # Reset price for each attendee!
    is_student = input("Are you a student? YES or NO: ")

    try:
        days_before_event = int(input("How many days before the event are you buying your ticket? "))
    except ValueError:
        print("Please enter a valid number. Defaulting to 0 days.")
        days_before_event = 0

    try:
        group_size = int(input("How many people are in your group (including you)? "))
    except ValueError:
        print("Please enter a valid number. Defaulting to 1 person.")
        group_size = 1

    # Three independent if blocks
    if is_student == "YES":
        ticket_price *= 0.80        # 20% student discount
    if days_before_event > 30:
        ticket_price *= 0.90        # 10% early-bird discount
    if group_size >= 5:
        ticket_price *= 0.85        # 15% group discount

    print("Your final ticket price is: $", round(ticket_price, 2))

    n = n - 1  # Decrease counter by 1 each iteration