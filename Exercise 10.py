def check_even_odd(number):
    # This checks if the number is even or odd
    if number % 2 == 0:
        return f"{number} is even."
    else:
        return f"{number} is odd."
def main():
    # Ask user for a number
    num = int(input("Enter a number:"))
    result = check_even_odd(num)
    print(result)
if __name__ == "__main__":
    main()