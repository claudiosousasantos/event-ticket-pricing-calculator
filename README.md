# Event Ticket Pricing Calculator

A Python script that calculates the final ticket price for multiple attendees, applying discounts based on student status, how early the ticket is purchased, and group size.

## How it works
- Base ticket price: $150
- Student discount: 20% off
- Early-bird discount: 10% off if purchased more than 30 days before the event
- Group discount: 15% off for groups of 5 or more
- Discounts stack (applied independently)
- Loops through 3 attendees, asking for their details each time
- Invalid number input defaults safely instead of crashing

## How to run
```bash
python ticket_pricing.py
```
You'll be prompted for student status, days before the event, and group size, for each of 3 attendees.

## What I learned
- Using `while` loops to repeat input collection for multiple people
- Applying independent, stackable discounts with separate `if` blocks
- Using `try/except` to catch invalid input (like text where a number is expected) and fall back to a safe default instead of crashing
