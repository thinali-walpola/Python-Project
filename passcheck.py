# Mini ATM / Password System

# Predefined password and balance
correct_password = "1234"
balance = 1000

# Function to check password
def check_password(max_attempts=3):
    attempts = 0
    while attempts < max_attempts:
        pwd = input("Enter your 4-digit password: ")
        if pwd == "":
            print("You entered nothing! Try again.")
            continue  # skip empty input

        if pwd == correct_password:
            print("Access granted!")
            return True  # password correct
        else:
            attempts += 1
            print(f"Wrong password! Attempts left: {max_attempts - attempts}")
    else:
        print("Access denied! Too many attempts.")
        return False

# Function to perform ATM operations
def atm_operations():
    global balance
    while True:
        print("\nATM Menu:")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            print(f"Your balance is: ${balance}")
        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            balance += amount
            print(f"Deposited ${amount}. New balance: ${balance}")
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if amount > balance:
                print("Insufficient funds!")
            else:
                balance -= amount
                print(f"Withdrew ${amount}. New balance: ${balance}")
        elif choice == "4":
            print("Thank you! Exiting ATM.")
            break  # exit the loop
        else:
            print("Invalid choice! Try again.")
            continue  # skip invalid input

# Main Program
if check_password():
    atm_operations()
