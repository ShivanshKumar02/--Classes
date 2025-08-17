# 🎓 Lesson 16: Introduction to Loops in Python 🔁

**Objective:**  
Learn to use `for` loops to repeat code efficiently, iterate over sequences, and solve practical problems with engaging exercises.

---

## 🚀 Why Loops?

Writing repetitive code manually is like copying a sentence 100 times by hand—**tedious and inefficient!**  
Loops let you automate repetition, making your code smarter and more concise.

> **Analogy:** A loop is like a music playlist on repeat. Instead of manually playing each song, the loop handles it for you!

![alt text](for_loop_flowchart.png)

---

## 🧠 What Are Loops?

Loops allow you to repeat a block of code either:

- ✅ For a specific number of times (using **for loops**).
- 🔄 Until a condition changes (using **while loops**, covered later).

This lesson focuses on **for loops**, ideal for iterating over sequences like strings, lists, or numbers.

---

## 🔄 The `for` Loop

A `for` loop iterates over a sequence (e.g., strings, lists, tuples, dictionaries, or `range()`).

### 🔹 Syntax:

```python
for item in sequence:
    # Code to repeat
````

| **Component** | **Description**                                  |
| ------------- | ------------------------------------------------ |
| `item`        | Variable that takes each element of the sequence |
| `sequence`    | Iterable like a string, list, or `range()`       |

---

## 🌟 Examples of `for` Loops

### 🧵 1. Looping Through a String

```python
name = "Abhishek"
for letter in name:
    print(letter, end=", ")
```

**Output:**
`A, b, h, i, s, h, e, k, `

> Note: The `end=", "` parameter adds commas between letters.

---

### 🎨 2. Looping Through a List

```python
colors = ["Red", "Green", "Blue", "Yellow"]
for color in colors:
    print(color)
```

**Output:**

```
Red
Green
Blue
Yellow
```

---

### 💼 3. Looping Through a Tuple

```python
items = ("Pen", "Pencil", "Eraser")
for item in items:
    print(item)
```

**Output:**

```
Pen
Pencil
Eraser
```

---

### 🗂️ 4. Looping Through a Dictionary

```python
student = {"name": "Ravi", "age": 15, "class": "10th"}
for key in student:
    print(key, "->", student[key])
```

**Output:**

```
name -> Ravi
age -> 15
class -> 10th
```

---

### 🔢 5. Using `range()` to Count

```python
for i in range(5):
    print(i)
```

**Output:**

```
0
1
2
3
4
```

> Tip: `range(5)` generates numbers from 0 to 4 (excludes 5).

---

### 🧮 6. Custom `range(start, stop, step)`

```python
for i in range(4, 9):
    print(i)
```

**Output:**
`4 5 6 7 8`

```python
for i in range(1, 20, 3):
    print(i)
```

**Output:**
`1 4 7 10 13 16 19`

---

### 🔍 7. Counting Backwards

```python
for i in range(10, 0, -2):
    print(i)
```

**Output:**
`10 8 6 4 2`

---

## ⚠️ Common Pitfalls

✅ Correct:

```python
for i in range(3):
    print("Hello")
```

❌ Incorrect:

```python
for i in 3:  # ❌ TypeError
    print("Hello")
```

> Why? `range(3)` creates an iterable (0, 1, 2). The number `3` itself is not iterable.

---

## 🎲 Fun Activity: Emoji Patterns

```python
for i in range(1, 6):
    print("🔥" * i)
```

**Output:**

```
🔥
🔥🔥
🔥🔥🔥
🔥🔥🔥🔥
🔥🔥🔥🔥🔥
```

---

## 🧪 Practice Challenges

### ✏️ Beginner: Print Letters

Print each letter of `"Pythonista"` on a new line.

**Expected Output:**

```
P
y
t
h
o
n
i
s
t
a
```

---

### 🔧 Intermediate: Even Numbers

Print even numbers from 10 to 20.

**Expected Output:**

```
10
12
14
16
18
20
```

> Hint: Use step=2 or an `if` condition to filter.

---

### 🚀 Advanced: Star Triangle

Print this pattern:

```
*
* *
* * *
* * * *
```

> Hint: Use `string` multiplication and nested loops or `"* " * i`.

---

## 🏃‍♂️ Analogy: Loops as a Race Track

* **Start Line:** Where the loop begins (e.g., `range(0)`).
* **Finish Line:** Where it ends (e.g., `range(..., 5)`).
* **Strides:** The step size (e.g., `range(..., ..., 2)`).

> Each “lap” executes your code block.

---

## 🎮 Guess the Output!

```python
for fruit in ["🍎", "🍌", "🍇"]:
    print(fruit * 2)
```

**Answer:**

```
🍎🍎
🍌🍌
🍇🍇
```

---

## 💬 Combining Loops with if

```python
for letter in "Python":
    if letter in "aeiou":
        print(letter, "is a vowel!")
```

**Output:**

```
o is a vowel!
```

---

## 📚 Homework

1. Print the first 10 square numbers: `1, 4, 9, ..., 100`.
2. Print each character of `"Programming"` with its index.

**Example Output for #2:**

```
0: P
1: r
2: o
3: g
...
```

---

## 🏆 Extra Challenges

* Print the multiplication table of 7:
  `7, 14, 21, ..., 70`
* Loop through `"Python"` and print only vowels (`o` in this case).

---

## 🎯 Summary

✅ `for` loops iterate over sequences (strings, lists, tuples, dictionaries, `range()`).

✅ `range(start, stop, step)` provides precise control over counting.

✅ Combine loops with `if` statements for powerful logic.

---

> 🧠 **Loops are the heartbeat of programming—master them to unlock endless possibilities!** 🚀

