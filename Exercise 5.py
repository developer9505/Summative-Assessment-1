# Create a dictionary
month_days = {
    1: 31,
    2: 28,
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31
}
# Ask the user for a month number
month = int(input("Enter month number (1-12): "))
# Result
if 1 <= month <= 12:
    print(f"The month {month} has {month_days[month]} days.")
else:
    print("Invalid month number! Please enter a number between 1 and 12.")

    # Leap Year adjustment

month_days = {
    1: 31,
    2: 28,  # if its leap year it will change
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31
}
month = int(input("Enter month number (1-12): "))
if 1 <= month <= 12:
    # Check if the month is February
    if month == 2:
        leap = input("Is it a leap year? (yes/no): ").lower()
        if leap == "yes":
            print("February has 29 days.")
        else:
            print("February has 28 days.")
    else:
        print(f"The month {month} has {month_days[month]} days.")
else:
    print("Invalid month number Please enter a number between 1 and 12.")