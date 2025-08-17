# 🧠 Lesson 18: Simulating Do-While Loop in Python

## 🌀 What is a `do-while` loop?

A **do-while** loop is a **control flow statement** that runs a block of code **at least once**, **then repeats the loop** as long as the given condition is true.

In languages like **C, C++, or Java**, the syntax looks like this:

```cpp
do {
  // code to execute
} while (condition);
```

✅ **Key Feature**: The body of the loop **executes at least once**, no matter what the condition is.

---

## 🐍 Does Python have a do-while loop?

🚫 Python does **not** have a built-in `do-while` loop.

But don’t worry! We can **simulate** it using a `while True:` loop and a `break` statement inside.

---

## 🔁 Simulating a Do-While Loop in Python

To mimic the behavior of a `do-while`, we:

1. Use `while True:` to start an **infinite loop**.
2. Place our logic inside the loop.
3. Use an `if` statement and `break` to exit based on a condition.

---

## ✅ Basic Example:

Let’s create a loop that accepts **positive numbers** from the user and prints them. It should run **at least once**, and stop if the number is **not positive**.

```python
while True:
    number = int(input("Enter a positive number: "))
    print("You entered:", number)
    if number <= 0:
        break
```

### 🔎 Output Example:

```
Enter a positive number: 3
You entered: 3
Enter a positive number: 6
You entered: 6
Enter a positive number: -1
You entered: -1
```

Even though the last number was invalid (`-1`), it was still **executed before breaking**, which is the beauty of a do-while logic.

---

## 💡 Explanation:

| Code Line         | Purpose                                |
| ----------------- | -------------------------------------- |
| `while True:`     | Starts an infinite loop.               |
| `input()`         | Takes input from the user.             |
| `print()`         | Prints the input.                      |
| `if number <= 0:` | Checks if the input is invalid.        |
| `break`           | Breaks the loop when condition is met. |

---

## 🎯 Real-World Example: Password Validator

```python
correct_password = "python123"

while True:
    user_input = input("Enter the password: ")
    if user_input == correct_password:
        print("Access granted!")
        break
    else:
        print("Wrong password. Try again.")
```

### Sample Output:

```
Enter the password: hello
Wrong password. Try again.
Enter the password: python123
Access granted!
```

---

## 🧪 Another Example: Menu System

```python
while True:
    print("\nMain Menu:")
    print("1. Say Hello")
    print("2. Say Goodbye")
    print("3. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        print("Hello there!")
    elif choice == "2":
        print("Goodbye!")
    elif choice == "3":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Try again.")
```

### Output:

```
Main Menu:
1. Say Hello
2. Say Goodbye
3. Exit
Enter your choice: 1
Hello there!

Main Menu:
1. Say Hello
...
```

This mimics how menus work in many real-world apps!

---

## 🧠 Quick Recap:

| Feature                       | Do-While (Other Languages) | Simulated Do-While (Python) |
| ----------------------------- | -------------------------- | --------------------------- |
| Executes once before checking | ✅                          | ✅                           |
| Uses `do { } while (cond);`   | ✅                          | ❌                           |
| Uses `while True:` + `break`  | ❌                          | ✅                           |
| Exit-controlled loop          | ✅                          | ✅ (with manual control)     |

---

## 🧩 Challenge: Create Your Own Do-While Loop!

> Write a Python program that asks the user to enter a **number between 1 and 10**. Keep asking until the user enters a **valid number**.

---

## ✅ Summary:

* Python doesn’t have a native `do-while` loop.
* You can simulate one using `while True:` and `break`.
* This technique is helpful in **menus**, **input validation**, **games**, and more.
* It ensures that the **code block executes at least once**, no matter what.

---

🔜 **Next Lesson: `break` and `continue` in Loops**
We'll explore how to jump in and out of loops with more power! 💥

