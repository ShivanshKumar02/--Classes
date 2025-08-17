
# **Lesson 20: Continue Statement in Python**

---

## **What is the `continue` statement?**

The `continue` statement is like saying to your loop:

> *"Skip the rest of what you’re doing in this iteration, and jump straight to the next one!"*

Instead of ending the loop (like `break`), `continue` just **ignores the remaining code in the current iteration** and moves directly to the next iteration of the loop.

---

## **Where is `continue` used?**

* When you want to **skip specific cases** in a loop without stopping the entire loop.
* When you only want to execute part of a loop’s body **under certain conditions**.
* When you want to **filter out unwanted values** before doing some work.

---

## **How it works — Step by Step**

1. Loop starts.
2. A condition is checked for each element.
3. If the condition matches, `continue` is triggered:

   * The loop **ignores** the remaining code **after** the `continue`.
   * Goes **directly** to the next iteration.
4. If the condition does not match, the loop continues normally.

---

## **Basic Example**

```python
for i in [2, 3, 4, 6, 8, 0]:
    if i % 2 != 0:  # If number is odd
        continue    # Skip the rest of the code for this number
    print(i)
```

### **Output**

```
2
4
6
8
0
```

**Explanation:**

* `3` is skipped because it’s odd.
* All even numbers are printed.

---

## **Flow Diagram**

```
Start Loop
   |
   v
Check Condition → Yes → continue → Next Iteration
        |
        No
        |
  Execute Remaining Code
        |
  Next Iteration
```
![alt text](image.png)

---

## **Example 2: Skipping a Specific Word**

```python
words = ["apple", "banana", "cherry", "date"]

for fruit in words:
    if fruit == "banana":
        continue
    print(fruit)
```

### Output:

```
apple
cherry
date
```

**Why?**
When `fruit` is `"banana"`, `continue` skips the `print` statement for that iteration.

---

## **Example 3: Skipping Zero to Avoid Division Error**

```python
numbers = [5, 3, 0, 8, 0, 2]

for num in numbers:
    if num == 0:
        print("Skipping zero to avoid division error!")
        continue
    print("100 /", num, "=", 100 / num)
```

### Output:

```
100 / 5 = 20.0
100 / 3 = 33.333333333333336
Skipping zero to avoid division error!
100 / 8 = 12.5
Skipping zero to avoid division error!
100 / 2 = 50.0
```

---

## **Using `continue` in `while` loops**

The `continue` statement works the same way in a `while` loop.

### Example:

```python
n = 0
while n < 6:
    n += 1
    if n == 3:
        continue
    print(n)
```

### Output:

```
1
2
4
5
6
```

**Why?**
When `n` is 3, the `continue` skips printing and moves to the next iteration.

---

## **Common Mistakes with `continue`**

❌ **Infinite loops by mistake**
If you forget to update your loop variable before `continue` in a `while` loop, you can get stuck forever.

Example of wrong usage:

```python
n = 0
while n < 5:
    if n == 2:
        continue  # Problem: n never increments here!
    n += 1
```

This will **hang** because when `n` is 2, the loop jumps back without incrementing `n`.

✅ **Fix**:

```python
n = 0
while n < 5:
    n += 1
    if n == 2:
        continue
```

---

## **Key Points to Remember**

1. `continue` **does not stop** the loop entirely — only skips the current iteration.
2. It’s useful for **filtering values** or **skipping unnecessary work**.
3. Works with both `for` and `while` loops.
4. Be careful in `while` loops to avoid infinite loops by updating your loop variable before `continue`.

---

## **Challenge Time 🎯**

**Question:**
Write a program that:

* Loops numbers from 1 to 15
* Skips all numbers divisible by 3
* Prints the rest

**Expected Output:**

```
1
2
4
5
7
8
10
11
13
14
```

---
