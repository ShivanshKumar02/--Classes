# 🎓 Lesson 17: Mastering Python `while` Loops 🔁

## 🎯 Objective

By the end of this lesson, students will:

* Understand how `while` loops work to repeat code based on conditions.
* Use `while` loops with `else`, `break`, and `continue` for flexible control.
* Apply `while` loops to solve interactive and repetitive problems.
* Create engaging programs with real-world applications.

---

## 🧠 What Is a `while` Loop?

A `while` loop repeats a block of code as long as a condition remains `True`.
Unlike `for` loops (which iterate over a fixed sequence), `while` loops are ideal when you **don’t know in advance how many times** you need to loop.

**Analogy:**
*Imagine eating cookies from a jar while there are still cookies left. You stop when the jar is empty (condition becomes False).*


![alt text](while_loop_flowchart.png)

---

## 🔄 Syntax

```python
while condition:
    # Code block to repeat
```

| Component   | Description                                   |
| ----------- | --------------------------------------------- |
| `condition` | A Boolean expression (`True` or `False`).     |
| Code block  | Executes repeatedly until condition is False. |

> ⚠️ **Warning:** Always ensure the condition can become False to avoid infinite loops!

---


## **1. Basic Difference**

| Feature         | **for loop**                                                                | **while loop**                                                                                   |
| --------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Purpose**     | Used when the number of iterations is known beforehand.                     | Used when the number of iterations is not known beforehand and depends on a condition.           |
| **Structure**   | Initialization, condition, and increment/decrement are written in one line. | Initialization is outside, condition is in `while`, increment/decrement is inside the loop body. |
| **Control**     | Best for counter-controlled loops.                                          | Best for condition-controlled loops.                                                             |
| **Readability** | More compact and easier to understand for fixed iteration counts.           | More flexible but can be less compact.                                                           |

---

## **2. Syntax**

**For loop syntax**:

```python
for initialization; condition; increment/decrement:
    # loop body
```

**While loop syntax**:

```python
initialization
while condition:
    # loop body
    increment/decrement
```

---

## **3. Examples**

### **For loop example (Known iterations)**

```python
# Print numbers from 1 to 5
for i in range(1, 6):
    print(i)
```

**Output:**

```
1
2
3
4
5
```

**Why for loop here?** → We know in advance we want exactly 5 iterations.

---

### **While loop example (Unknown iterations)**

```python
# Keep asking until correct password is entered
password = ""
while password != "python123":
    password = input("Enter password: ")
print("Access Granted!")
```

**Why while loop here?** → We don’t know how many attempts will be needed; it depends on user input.

---

## **Task:** Print numbers from **1 to 5**.

---

### **Using a `for` loop**

```python
# FOR LOOP example
print("Using FOR loop:")
for i in range(1, 6):  # range(1, 6) → 1, 2, 3, 4, 5
    print(i)
```

**How it works:**

* The `for` loop automatically updates the variable `i` each time.
* No need to manually increment `i`.

---

### **Using a `while` loop**

```python
# WHILE LOOP example
print("Using WHILE loop:")
i = 1  # initialization
while i <= 5:  # condition
    print(i)
    i += 1  # manual increment to avoid infinite loop
```

**How it works:**

* You **manually** control:

  1. Initialization (`i = 1`)
  2. Condition (`i <= 5`)
  3. Increment (`i += 1`)
* If you forget the increment, the loop will run forever.

---

### **Key Differences**

| Feature               | **For Loop**                         | **While Loop**                       |
| --------------------- | ------------------------------------ | ------------------------------------ |
| Initialization        | Inside loop declaration              | Before loop starts                   |
| Condition check       | Automatically handled                | Must be given explicitly             |
| Increment/Update      | Automatic with `range()` or iterable | Must be done manually                |
| Best for              | When number of iterations is known   | When number of iterations is unknown |
| Risk of infinite loop | Very low                             | Higher (if increment is missed)      |

---

## **4. Key Points**

* **for loop** is **count-based** (good for when you know the limit).
* **while loop** is **condition-based** (good for when you don’t know the limit).
* You can often rewrite one as the other, but choose based on clarity and intent.

---


## 🌟 Examples of `while` Loops

### 🧮 Example 1: Countdown

Print a countdown from 5 to 1.

```python
count = 5
while count > 0:
    print(count)
    count -= 1
```

#### Output:

```
5
4
3
2
1
```

**Explanation:**

* `count` starts at 5
* Each iteration prints `count` and decreases it by 1
* The loop stops when `count > 0` becomes `False` (i.e., `count = 0`)

---

### 🚫 Example 2: Infinite Loop (Avoid This!)

If the condition never becomes `False`, the loop runs forever.

```python
x = 1
while x > 0:
    print("This runs forever!")  # Infinite loop!
```

> ✅ **Fix:** Ensure the condition changes inside the loop, e.g., `x -= 1`.

---

### 🎯 Example 3: `while` with `else`

The `else` block runs **after** the loop ends naturally (i.e., when the condition becomes `False`, not via `break`).

```python
count = 5
while count > 0:
    print(f"Count: {count}")
    count -= 1
else:
    print("Countdown complete!")
```

#### Output:

```
Count: 5
Count: 4
Count: 3
Count: 2
Count: 1
Countdown complete!
```

---

### 🔐 Example 4: User Login Simulation

Simulate a login system with limited attempts.

```python
attempts = 3
while attempts > 0:
    password = input("Enter password: ")
    if password == "secret123":
        print("Access granted!")
        break
    else:
        attempts -= 1
        print(f"Wrong password! {attempts} attempts left.")
else:
    print("Account locked due to too many failed attempts.")
```

#### Sample Run:

```
Enter password: wrong
Wrong password! 2 attempts left.
Enter password: wrong
Wrong password! 1 attempts left.
Enter password: secret123
Access granted!
```

**Explanation:**

* `break` exits the loop early on correct password
* `else` triggers only if the loop ends **without** `break`

---

### 📊 Example 5: Multiplication Table of 5

```python
i = 1
while i <= 10:
    print(f"5 x {i} = {5 * i}")
    i += 1
```

#### Output:

```
5 x 1 = 5
5 x 2 = 10
...
5 x 10 = 50
```

---

### 🎲 Fun Activity: Emoji Timer

Create a shrinking emoji countdown.

```python
seconds = 5
while seconds > 0:
    print("⏳ " * seconds)
    seconds -= 1
else:
    print("🎉 Time's up!")
```

#### Output:

```
⏳ ⏳ ⏳ ⏳ ⏳
⏳ ⏳ ⏳ ⏳
⏳ ⏳ ⏳
⏳ ⏳
⏳
🎉 Time's up!
```

---

## 🔁 Loop Control Statements

| Statement  | Purpose                                               |
| ---------- | ----------------------------------------------------- |
| `break`    | Exits the loop immediately.                           |
| `continue` | Skips the rest of the current iteration.              |
| `pass`     | Does nothing (used as a placeholder for future code). |

---

### 🛑 Example 6: Using `break`

```python
x = 1
while x <= 10:
    if x == 6:
        break
    print(x)
    x += 1
```

#### Output:

```
1
2
3
4
5
```

---

### ⏩ Example 7: Using `continue`

```python
x = 0
while x < 6:
    x += 1
    if x % 2 != 0:
        continue
    print(x)
```

#### Output:

```
2
4
6
```

**Explanation:**
If `x` is odd (`x % 2 != 0`), `continue` skips to the next iteration, so only even numbers are printed.

---

### 🕳️ Example 8: Using `pass`

```python
x = 0
while x < 3:
    x += 1
    if x == 2:
        pass  # Nothing happens here
    else:
        print(x)
```

#### Output:

```
1
3
```

---

## 🧪 Practice Exercises

### ✏️ Beginner

**1. Print Numbers:**
Use a `while` loop to print numbers from 1 to 10.

**Expected Output:**

```
1
2
...
10
```

**2. Print Characters:**
Print each character of the word `"Coding"` on a new line.

**Expected Output:**

```
C
o
d
i
n
g
```

---

### 🔧 Intermediate

**3. Even Numbers:**
Print even numbers from 2 to 20 using a `while` loop.

**Expected Output:**

```
2
4
6
...
20
```

**4. Countdown Timer:**
Create a countdown from 5 to 1, ending with `"🚀 Lift off!"`

**Expected Output:**

```
5
4
3
2
1
🚀 Lift off!
```

---

### 🚀 Advanced

**5. ATM Simulation:**
Simulate an ATM with 3 PIN attempts.

* Correct PIN is `"1234"`
* Print `"Access granted!"` on success
* Print `"Account locked!"` if all attempts fail

**Sample Output:**

```
Enter PIN: 0000
Incorrect PIN! 2 attempts left.
Enter PIN: 0000
Incorrect PIN! 1 attempt left.
Enter PIN: 1234
Access granted!
```

**6. Number Guessing Game:**

* Generate a random number between 1 and 10
* Ask the user to guess until correct or they type `"quit"`
* Provide hints: `"Too high!"` or `"Too low!"`

---

## 🏃‍♂️ Analogy: While Loop as a Game

A `while` loop is like playing a game **while you have lives left**:

* **Condition:** You have lives (`lives > 0`)
* **Loop Body:** Play a round (execute code)
* **Update:** Lose a life or win (`lives -= 1` or `break`)
* **Else:** Game over message if you run out of lives

---

## 🎮 Guess the Output!

What does this code print?

```python
x = 1
while x <= 5:
    if x == 4:
        x += 1
        continue
    print(x)
    x += 1
else:
    print("Done!")
```

**Answer:**

```
1
2
3
5
Done!
```

---

## 📚 Homework

* Write a `while` loop to print the first 5 cube numbers (1, 8, 27, 64, 125).
* Create a program that keeps asking for a username until the user enters `"admin"`.
* Simulate a vending machine:

  * Start with \$5 credit
  * Each item costs \$1
  * Keep dispensing items until credit is 0
  * Print `"Out of credit!"`

---

## 🏆 Extra Challenges

* **Fibonacci Sequence:** Print the first 10 Fibonacci numbers using a `while` loop (1, 1, 2, 3, 5, ...)
* **Reverse a Number:** Ask the user for a number and print its digits in reverse (e.g., 123 → 3, 2, 1)
* **Interactive Menu:** Create a loop that displays a menu (e.g., `"1. Say Hello"`, `"2. Say Goodbye"`, `"3. Exit"`) and responds to user input until they exit

---

## 🎯 Summary

* Use `while` loops when you need to repeat code **based on a condition**
* Always update the loop condition to **avoid infinite loops**
* Use `break` to exit early, `continue` to skip iterations, and `else` for completion logic
* `while` loops are perfect for **interactive programs** (e.g., games, user inputs)

---

**Keep Coding!** `while` loops are your key to dynamic, condition-driven programs! 🚀

---
