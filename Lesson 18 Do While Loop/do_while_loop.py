# Write a Python program that asks the user to 
# enter a number between 1 and 10. Keep asking until 
# the user enters a valid number.

while True:
    number = int(input("Enter a number between 1 and 10: "))
    if 1 <= number <= 10:
        print(f"You entered a valid number: {number}")
        break
    else:
        print("Invalid number. Please try again.")