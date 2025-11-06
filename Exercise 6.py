# Keep asking until user enters the correct password.
correct_password = "10101"
while True:
    attempt = input("Enter the password: ")
    if attempt == correct_password:
        print("Password Accepted.")
        break
    else:
        print("Incorrect password try again.")

    # Optional requirement
    # limit attempts to 5
correct_password = "10101"
max_attempts = 5
attempts = 0
while attempts < max_attempts:
    attempt = input("Enter password: ")
    attempts += 1
    if attempt == correct_password:
        print("Password Accepted")
        break
    else:
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"Incorrect password {remaining} attempts remaining.")
        else:
            print("Incorrect password 0 attempts left.")
            print("Maximum attempts reached")