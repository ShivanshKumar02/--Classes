## 🧩 **Lesson 15: Match Case Statements — Python’s Switch!**


🎉 **Welcome to Lesson 15!**
Sometimes, you’ll need your code to make choices **based on a value** — like picking what to do depending on what button was pressed, or which option a user picked.



In many programming languages (like C, C++, or Java), you’d use a **`switch-case`** for this.
**Python** didn’t have a switch-case for a long time…
But now, **Python 3.10+** gives us the **`match-case`** statement! 🐍✨

---

## ✅ **What is `match-case`?**

A `match` statement checks **one variable** against **different possible patterns** — like saying:
*"If it matches this → do this. If it matches that → do that!"*

So it works **like multiple `if-elif-else`**, but is **more readable** when you have many conditions.

---

## 🧱 **Basic Syntax**

```python
match variable:
    case pattern1:
        # do something
    case pattern2:
        # do something else
    case _:
        # default if no other match
```

**`_`** means **“match anything”** → it’s like an **`else`**!

---

## 🧪 **Example 1 — Simple Match**

```python
fruit = "apple"

match fruit:
    case "apple":
        print("It's an apple!")
    case "banana":
        print("It's a banana!")
    case _:
        print("Unknown fruit.")
```

**Output:**

```
It's an apple!
```

---

## 🔍 **Example 2 — With Conditions**

You can even add **`if`** conditions to a case!

```python
number = 8

match number:
    case 0:
        print("Number is zero.")
    case n if n % 2 == 0:
        print("It’s an even number!")
    case _:
        print("It’s an odd number.")
```

**Output:**

```
It’s an even number!
```

👉 Here, **`n`** takes the value of `number`, so `n` is `8`.
Python checks: `8 % 2 == 0` → ✅ True → prints **It’s an even number!**

---

## ⚡ **Example 3 — The Default `case _`**

If none of your other patterns match, the **`case _`** will run — just like `else`.

```python
color = "purple"

match color:
    case "red":
        print("Stop sign!")
    case "green":
        print("Go signal!")
    case _:
        print("Unknown color.")
```

**Output:**

```
Unknown color.
```

---

## ✨ **Why Use `match-case`?**

✔ Cleaner than lots of `if-elif-else`
✔ Easy to read when you have **many options**
✔ Can do smart checks with patterns and conditions!

---

## ⚙️ **Key Takeaways**

✅ `match` checks **one variable**.
✅ `case` lines hold the different options.
✅ Use **`_`** as a “catch all” (default).
✅ You can add `if` to make your cases smarter!

---

## 🚀 **Try It!**

**🎯 Challenge:**
Write a `match-case` that checks the variable `day` for:

* `"Monday"` → print `"Start of the week!"`
* `"Friday"` → print `"Almost weekend!"`
* `"Saturday"` or `"Sunday"` → print `"It’s the weekend!"`
* Anything else → print `"Just another day."`

---

