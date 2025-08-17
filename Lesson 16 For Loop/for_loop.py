# # ✏️ Beginner: Print Letters
# # Print each letter of "Pythonista" on a new line.
# for letter in "Pythoninsta":
#     print(letter)

# # ✏️ Intermediate: Print Even Numbers
# # Print all even numbers from 10 to 20.
# for number in range(10, 21, 2):
#     print(number)

# # or 
# for number in range(10, 21):
#     if number % 2 == 0:       
#         print(number)


# 🚀 Advanced: Star Triangle
# Print this pattern:

# for i in range(1, 5):
#     for j in range(i):
#         print("* ", end="")
#     print()  # Move to the next line after each row

# or 
# for i in range(1, 5):
#     print("* " * i)  # Print '*' i times in each row

# Homework
# Print the first 10 square numbers: 1, 4, 9, ..., 100.
# for number in range(1, 11):
#     square = number ** 2
#     print(square)  # Print the square of each number from 1 to 10
# or
# for number in range(1, 11):
#     print(number ** 2)  # Print the square of each number from 1 to 10  

# Print each character of "Programming" with its index.
# word = "Programming"
# for index, char in enumerate(word):
#     print(f"{index}: {char}")  # Print the index and character
# or
# for index in range(len(word)):    
#     print(f"{index}: {word[index]}")  # Print the index and character
# or        
# for index, char in enumerate("Programming"):
#     print(f"{index}: {char}")  # Print the index and character
# or
# for index in range(len("Programming")):   
#     print(f"{index}: {'Programming'[index]}")  # Print the index and character

# Print the multiplication table for 7 (from 1 to 10).
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")  # Print the multiplication of 7 with each number from 1 to 10
# or
# for i in range(1, 11):        
#     print("7 x", i, "=", 7 * i)  # Print the multiplication of 7 with each number from 1 to 10

# Loop through "Python" and print only vowels (o in this case).
for char in "Python":
    if char in "aeiouAEIOU":  # Check if the character is a vowel
        print(char)  # Print the vowel character