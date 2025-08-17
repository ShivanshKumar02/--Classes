# 🎉 Lesson 13: Python Functions – Your Code’s Superpowers!

👋 Imagine you’re a **wizard** 🧙 with a spellbook.
Each spell is like a **function** – you say the spell’s name (call the function), and *poof!* it does something magical.

Functions in Python are just like that:
👉 They are **mini-programs inside your big program**, ready to be used whenever you call them.

---

## 🧩 Why Functions?

* Without functions: writing a long essay without paragraphs 😩
* With functions: writing in small, neat sections ✨

Functions help you:
✅ Avoid repeating the same code again and again
✅ Organize your program into neat blocks
✅ Make your code easier to read, fix, and share

---

## 🥇 Two Types of Functions

### 1. **Built-in Functions** 🏗️

These are Python’s **ready-made spells** ✨.
Examples:

* `min( )` → finds the smallest value
* `max( )` → finds the largest value
* `len( )` → tells how many items are in a list/string
* `sum( )` → adds everything up
* `print( )` → shows output on the screen

👉 Example:

```python
numbers = [3, 7, 1, 9]
print("Smallest:", min(numbers))
print("Biggest:", max(numbers))
print("Total:", sum(numbers))
```

🖥️ Output:

```
Smallest: 1
Biggest: 9
Total: 20
```

---

### 2. **User-defined Functions** 👩‍💻

Now it’s *your turn* to become the wizard! 🧙‍♀️
You can create your own functions to do anything you like.

#### Syntax:

```python
def function_name(parameters):
    # your code here
```

💡 Rules:

* Use the keyword `def` to start
* Give your function a **name** (like naming your spell 🪄)
* Put any inputs (parameters) inside `()`
* Always add a `:` at the end of the line
* Write your code indented inside the function

---

## 📞 Calling a Function

Just say the spell’s name (call the function), and it runs!

👉 Example:

```python
def greet(fname, lname):
    print("Hello,", fname, lname)

greet("Sam", "Wilson")
```

🖥️ Output:

```
Hello, Sam Wilson
```

---

## 🎮 Fun Examples

### Example 1: A Greeting Machine 🤖

```python
def say_hello(name):
    print("Hi", name, "! Welcome to Python World 🚀")

say_hello("Alex")
say_hello("Maya")
```

🖥️ Output:

```
Hi Alex ! Welcome to Python World 🚀
Hi Maya ! Welcome to Python World 🚀
```

---

### Example 2: A Math Magician 🔢✨

```python
def square(num):
    return num * num

print("The square of 5 is:", square(5))
print("The square of 12 is:", square(12))
```

🖥️ Output:

```
The square of 5 is: 25
The square of 12 is: 144
```

---

![alt text](image.png)

---

## 🎨 Quick Recap (like flashcards 🃏)

* Functions = reusable blocks of code
* **Built-in** → already made by Python (min, max, len, print…)
* **User-defined** → created by YOU with `def`
* **Call a function** → just write its name with `()`

---

🔥 Pro Tip for Kids:
Think of **functions like LEGO blocks** 🧱 –
you build once, and then you can reuse them anytime to make amazing creations.

---

# 🎉 Lesson 13: Python Functions – Your Code’s Superpowers! (Continued)

You've mastered the basics of functions—now it's time to **level up your wizard skills**! 🧙‍♂️ Think of these challenges as **quests in a magical adventure**. Each one builds on what you've learned, starting easy and getting trickier. Complete them to unlock your full coding powers! 🚀

Grab your spellbook (code editor) and let's go! 📜

---

## 🧩 Practice Questions: Quick Spell Drills 🔍

These are short exercises to test your function knowledge. Answer them like flashcards—write the code and run it!

### Question 1: Built-in Function Basics (Easy) 🌟
**Story:** You're a wizard checking your treasure chest of numbers: [4, 2, 8, 1]. Use Python's built-in spells to find the smallest gem, the largest, and the total value!

**What to Do:** 
- Use `min()`, `max()`, and `sum()` on the list.
- Print the results with fun messages, like "The tiniest gem is: ".

**Hint:** Remember, built-in functions are ready-made—no `def` needed!

**Spoiler Solution (Peek if Stuck):**
```python
treasure = [4, 2, 8, 1]
print("The tiniest gem is:", min(treasure))
print("The largest gem is:", max(treasure))
print("Total treasure value:", sum(treasure))
```
**Expected Output:**
```
The tiniest gem is: 1
The largest gem is: 8
Total treasure value: 15
```

### Question 2: Calling Functions (Easy) 📞
**Story:** Your greeting spell is ready, but you need to cast it on three friends: "Gandalf", "Hermione", and "Harry".

**What to Do:** 
- Define a function called `wizard_greet` that takes a `name` and prints: "Greetings, [name]! May your spells be strong! ✨"
- Call it three times with different names.

**Hint:** Use `def` to define, then just write the function name with parentheses to call it.

**Spoiler Solution:**
```python
def wizard_greet(name):
    print("Greetings,", name, "! May your spells be strong! ✨")

wizard_greet("Gandalf")
wizard_greet("Hermione")
wizard_greet("Harry")
```
**Expected Output:**
```
Greetings, Gandalf ! May your spells be strong! ✨
Greetings, Hermione ! May your spells be strong! ✨
Greetings, Harry ! May your spells be strong! ✨
```

### Question 3: Functions with Return (Medium) 🔄
**Story:** As a math magician, create a spell to double any number (like turning 3 apples into 6!).

**What to Do:** 
- Define `double_magic(num)` that returns `num * 2`.
- Call it with 3, 7, and 10, printing: "Double of [num] is: [result]".

**Hint:** Use `return` to send back a value—don't just print inside the function!

**Spoiler Solution:**
```python
def double_magic(num):
    return num * 2

print("Double of 3 is:", double_magic(3))
print("Double of 7 is:", double_magic(7))
print("Double of 10 is:", double_magic(10))
```
**Expected Output:**
```
Double of 3 is: 6
Double of 7 is: 14
Double of 10 is: 20
```

### Question 4: Parameters and Logic (Medium) 🧠
**Story:** You're guarding a magic door. Create a function to check if someone is tall enough (over 5 feet) to enter.

**What to Do:** 
- Define `door_check(height)` that prints "Enter!" if height > 5, else "Too short! Grow a bit more. 🌱"
- Call it with heights: 4, 6, 5.5.

**Hint:** Add an `if-else` inside the function. No return needed—just print!

**Spoiler Solution:**
```python
def door_check(height):
    if height > 5:
        print("Enter!")
    else:
        print("Too short! Grow a bit more. 🌱")

door_check(4)
door_check(6)
door_check(5.5)
```
**Expected Output:**
```
Too short! Grow a bit more. 🌱
Enter!
Enter!
```

### Question 5: Mixing Built-in and User-defined (Hard) ⚡
**Story:** In your wizard academy, find the length of spell names and pick the longest one.

**What to Do:** 
- Define `longest_spell(spells)` where `spells` is a list of strings.
- Inside, use `len()` on each and `max()` to find/return the longest.
- Test with: ["Abracadabra", "Expelliarmus", "Wingardium Leviosa"].

**Hint:** Loop through the list to get lengths, then use `max()` on that.

**Spoiler Solution:**
```python
def longest_spell(spells):
    lengths = [len(spell) for spell in spells]  # Bonus: list comprehension!
    return max(lengths)

spells_list = ["Abracadabra", "Expelliarmus", "Wingardium Leviosa"]
print("Longest spell length:", longest_spell(spells_list))
```
**Expected Output:**
```
Longest spell length: 18
```

---

## 🏆 Challenges: Epic Wizard Quests! ⚔️

These are bigger tasks—like building your own LEGO castle 🏰. Use functions to solve real problems. Share your code with friends for bonus points!

### Challenge 1: Potion Mixer (Easy) 🍵
**Story:** Brew potions! Create a function to mix two ingredients and print the result.

**What to Do:** 
- Define `mix_potion(ing1, ing2)` that prints: "[ing1] + [ing2] = Magical [ing1][ing2] Potion! 🧪"
- Call it with pairs like ("Frog", "Eye"), ("Dragon", "Scale").
- Bonus: Add a third parameter for color!

**Hint:** Concatenate strings with `+` inside the print.

**Example Output (for one call):**
```
Frog + Eye = Magical FrogEye Potion! 🧪
```

### Challenge 2: Adventure Calculator (Medium) 🗺️
**Story:** You're on a quest! Make a function to calculate travel time (distance / speed).

**What to Do:** 
- Define `travel_time(distance, speed)` that returns the time (as float).
- Call it for: 100 miles at 20 mph, 50 miles at 10 mph.
- Print: "Time to destination: [time] hours. Safe travels! 🐎"
- Handle if speed is 0 (print "Can't divide by zero—walk instead! 🚶").

**Hint:** Use `return distance / speed` and an `if` for speed == 0.

**Example Output:**
```
Time to destination: 5.0 hours. Safe travels! 🐎
```

### Challenge 3: Spellbook Organizer (Hard) 📚
**Story:** Organize your spellbook! Use functions to add spells and find the strongest.

**What to Do:** 
- Define `add_spell(spellbook, new_spell)` to append to a list.
- Define `strongest_spell(spellbook)` using `max()` on spell powers (assume spells are lists like ["Fireball", 10]).
- Start with empty list, add 3 spells, print the strongest.

**Hint:** Make spellbook a list of lists: [["Spell", power], ...]. Pass it as parameter.

**Example Output:**
```
Strongest spell power: 15
```

### Challenge 4: Game Master Function (Epic) 🎲
**Story:** Build a simple game! Create a function for a guessing game.

**What to Do:** 
- Define `guess_number(secret)` where secret is a number 1-10.
- Inside, ask user for guess (use `input()`), check if match, return "You win!" or "Try again!".
- Call it multiple times for a full game.

**Hint:** Use a loop inside the function for multiple guesses.

**Example Output:**
```
Guess: 5
Try again!
Guess: 7
You win!
```

---

🔥 **Wizard's Wisdom:** Functions are your superpowers—reuse them to make code shorter and smarter! 