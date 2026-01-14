'''
Password verification program.

The program first checks whether the entered password
meets the minimum length requirement. If valid, it then
asks the user to confirm three randomly selected characters
from specific positions in the password.
'''

import random

def main():
    password = input("Enter your password: ")

    # Check minimum length requirement
    if len(password) < 9:
        print("Password too short.")
        return
    # Perform three random character checks
    for _ in range(3):
        position = random.randint(1, len(password))
        guess = input(f"Enter letter at position {position}: ")

        if guess == password[position - 1]:
            print("Correct")
        else:
            print("\nSecurity check failed.")
            return

    print("Security check passed.")

if __name__ == "__main__":
    main()
