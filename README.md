# Ticket & Fare Pricing Calculator

A Python pattern that calculates the final price for multiple people, applying stackable discounts with safe input validation.

## Files
- **ticket_pricing.py** — event ticket pricing with student, early-bird, and group discounts
- **travel_fare_pricing.py** — travel fare pricing with the same discount structure

## How it works
- Base price varies by context (event ticket: $150, travel fare: $200)
- Student discount: 20% off
- Early booking discount: 10% off if booked far enough in advance
- Group discount: 15% off for larger groups
- Discounts stack (applied independently)
- Loops through 3 people, asking for their details each time
- Invalid number input defaults safely instead of crashing

## How to run
```bash
python ticket_pricing.py
python travel_fare_pricing.py
```

## What I learned
- Using `while` loops to repeat input collection for multiple people
- Applying independent, stackable discounts with separate `if` blocks
- Using `try/except` to catch invalid input and fall back to a safe default instead of crashing
