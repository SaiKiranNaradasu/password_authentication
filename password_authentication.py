correct_password = "Vikram@9951"
max_attempts = 3
print("Welcome! Please authenticate by entering your password.")
for attempt in range(1, max_attempts + 1):
    print(f"\nAttempt {attempt} of {max_attempts}")
    password = input("Enter your password: ").strip()
    if password == correct_password:
        print("\n Authentication successful!")
        print("Welcome back! You are now logged in.")
        break
    else:
        remaining = max_attempts - attempt
        if remaining > 0:
            print("\n Incorrect password.")
            print(f"You have {remaining} attempt(s) remaining.")
            if attempt == 2:
                print(" Hint: Your password contains your name and numbers.")
        else:
            print("\n You are logged out after 3 unsuccessful attempts.")
            print(" Please try again after 24 hours.")
            print("Or click 'Forgot Password' to reset your password.")