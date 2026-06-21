import random
import string

def generate_password():
    while True:
        try:
            length = int(input("Enter the desired length of the password: "))
            if length <= 0:
                print("Please enter a number greater than 0.")
                continue
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue

        all_characters = string.ascii_letters + string.digits + string.punctuation
        
        # Generate Password
        password_list = []
        for i in range(length):
            password_list.append(random.choice(all_characters))
            
        # Combine the list into a single string
        password = "".join(password_list)
        
        print("Generated Password:", password)
        
        again = input("Do you want to generate another password? (yes/no): ").lower().strip()
        if again != 'yes' and again != 'y':
            print("Thank you for using the Password Generator!")
            break
        
generate_password()