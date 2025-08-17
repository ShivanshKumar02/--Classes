# 🎉 Lesson 13: Function Arguments & Return Statement

✨ *“Superpowers for Your Functions!”* ✨

Imagine your function is like a **robot chef 🍳** in your kitchen.

* You (the programmer) give it **ingredients** (arguments).
* Sometimes you tell it exactly what ingredients to use.
* Sometimes the robot already knows what to use if you forget (default).
* Sometimes you dump in a random bunch of ingredients (variable-length).
* And in the end, the chef can **serve you a dish back** (return statement).

Let’s learn about the four magical ways you can feed your robot chef! 🤖👩‍🍳

---

## 🥇 1. Default Arguments – *Chef’s Secret Recipe*

If you forget an ingredient, don’t worry! The chef uses his **default recipe**.

```python
def make_sandwich(bread="Brown", filling="Cheese"):
    print("Here’s your", bread, "bread sandwich with", filling)

make_sandwich("White")  
```

📢 Output:

```
Here’s your White bread sandwich with Cheese
```

👉 The chef used **Cheese by default** because you didn’t tell him the filling!

---

## 🥈 2. Keyword Arguments – *Mix & Match Magic*

Here, you tell the chef exactly which ingredient goes where. No confusion, no matter the order!

```python
def introduce(fname, lname):
    print("Hello,", fname, lname)

introduce(lname="Potter", fname="Harry")
```

📢 Output:

```
Hello, Harry Potter
```

👉 Order doesn’t matter because you gave **labels** (keywords)!

---

## 🥉 3. Required Arguments – *The Chef Gets Confused!*

If you don’t give the **right number of ingredients**, the robot chef panics! 🚨

```python
def greet(fname, lname):
    print("Hi,", fname, lname)

greet("Tony")  
```

📢 Output:

```
TypeError: greet() missing 1 required positional argument: 'lname'
```

👉 Always give the **right number** of ingredients unless defaults exist.

---

## 🏅 4. Variable-Length Arguments – *Chef’s Buffet Mode* 🍕🍔🍟

Sometimes you bring extra snacks! The robot chef says: “No problem, I’ll handle them all!”

### ⭐ Arbitrary Arguments (\*args) – A basket of snacks

```python
def eat_snacks(*snacks):
    print("Yum! I ate", snacks)

eat_snacks("Chips", "Cookies", "Juice")
```

📢 Output:

```
Yum! I ate ('Chips', 'Cookies', 'Juice')
```

👉 All snacks are packed in a **tuple**.

---

### ⭐ Keyword Arbitrary Arguments (\*\*kwargs) – Named snacks 🍬

```python
def describe_pet(**pet):
    print("I have a", pet["color"], pet["animal"])

describe_pet(animal="Dog", color="Brown")
```

📢 Output:

```
I have a Brown Dog
```

👉 All snacks (arguments) are packed in a **dictionary** with names!

---

## 🎁 The return Statement – *Chef Serves You a Dish Back!*

Sometimes, instead of just printing, the chef **gives you the dish** so you can keep it.

```python
def make_drink(fruit):
    return fruit + " Juice"

my_drink = make_drink("Mango")
print("I got", my_drink)
```

📢 Output:

```
I got Mango Juice
```

👉 `return` is like the chef putting the food on your plate so you can take it away. 🍹

---

![alt text](image.png)

---

# 🎯 Quick Recap (Fun Way)

* **Default Arguments** → Chef uses his secret recipe if you forget 🌟
* **Keyword Arguments** → You label ingredients, order doesn’t matter 🏷️
* **Required Arguments** → Don’t mess up the count! ⚠️
* **Variable-Length Arguments** → Bring as many snacks as you want 🍕
* **Return Statement** → Chef gives you the dish back 🍽️

---

# 🎉 Lesson 13: Function Arguments & Return Statement (Continued)

You've stocked up on ingredients and learned how to supercharge your robot chef functions! 🍳🤖 Now it's time to **put on your chef hat** and whip up some tasty code. These challenges are like **kitchen adventures**—start with simple recipes (practice questions) and build up to fancy feasts (challenges). Each one reinforces arguments and returns in a fun way!

---

## 🧩 Practice Questions: Quick Recipe Drills 🥄

These are bite-sized tasks to test your argument and return skills. Write the code, run it, and see if it tastes right!

### Question 1: Default Arguments (Easy) 🌟
**Story:** Your robot chef is making smoothies, but if no fruit is specified, it defaults to "Banana" for a classic treat!

**What to Do:** 
- Define `make_smoothie(fruit="Banana")` that prints: "Blending a [fruit] smoothie! 🍌"
- Call it once with "Strawberry" and once without any argument.

**Hint:** Use a default value in the parameter— the function will use it if nothing's passed!

**Spoiler Solution (Peek if Stuck):**
```python
def make_smoothie(fruit="Banana"):
    print("Blending a", fruit, "smoothie! 🍌")

make_smoothie("Strawberry")
make_smoothie()
```
**Expected Output:**
```
Blending a Strawberry smoothie! 🍌
Blending a Banana smoothie! 🍌
```

### Question 2: Keyword Arguments (Easy) 🏷️
**Story:** The chef is baking a cake, and you want to specify the flavor and topping in any order—no mix-ups!

**What to Do:** 
- Define `bake_cake(flavor, topping)` that prints: "Baking a [flavor] cake with [topping] on top! 🎂"
- Call it using keywords: topping="Sprinkles", flavor="Chocolate".

**Hint:** When calling, use parameter names like `flavor=` to ignore order.

**Spoiler Solution:**
```python
def bake_cake(flavor, topping):
    print("Baking a", flavor, "cake with", topping, "on top! 🎂")

bake_cake(topping="Sprinkles", flavor="Chocolate")
```
**Expected Output:**
```
Baking a Chocolate cake with Sprinkles on top! 🎂
```

### Question 3: Required Arguments & Return (Medium) 🔄
**Story:** The chef needs exactly two veggies for a salad. It mixes them and returns the dish name.

**What to Do:** 
- Define `make_salad(veggie1, veggie2)` that returns veggie1 + " and " + veggie2 + " Salad".
- Call it with "Tomato" and "Cucumber", then print: "Serving: [result] 🥗"
- Bonus: What happens if you call it with only one veggie? (Expect an error!)

**Hint:** No defaults here—required means you must pass both! Use `return` to send back the string.

**Spoiler Solution:**
```python
def make_salad(veggie1, veggie2):
    return veggie1 + " and " + veggie2 + " Salad"

result = make_salad("Tomato", "Cucumber")
print("Serving:", result, "🥗")
```
**Expected Output:**
```
Serving: Tomato and Cucumber Salad 🥗
```

### Question 4: Variable-Length Arguments (*args) (Medium) 🍕
**Story:** It's pizza night! The chef can handle any number of toppings you throw at it.

**What to Do:** 
- Define `make_pizza(*toppings)` that prints: "Pizza with: " and lists all toppings separated by ", ".
- Call it with 3 toppings: "Cheese", "Pepperoni", "Mushrooms".
- Call it again with just 1: "Olives".

**Hint:** Use `*toppings` to accept any number—it's a tuple inside. Loop through it with a for loop!

**Spoiler Solution:**
```python
def make_pizza(*toppings):
    print("Pizza with:", ", ".join(toppings))

make_pizza("Cheese", "Pepperoni", "Mushrooms")
make_pizza("Olives")
```
**Expected Output:**
```
Pizza with: Cheese, Pepperoni, Mushrooms
Pizza with: Olives
```

### Question 5: Keyword Arbitrary Arguments (**kwargs) & Return (Hard) ⚡
**Story:** Describe your dream meal with any details (like "main"="Burger", "side"="Fries"). The chef returns a summary!

**What to Do:** 
- Define `dream_meal(**details)` that returns a string like "Your meal: [main] with [side] and [drink] 🍔" (handle any keys).
- Assume keys like "main", "side", "drink"—use .get() to avoid errors.
- Call it with main="Burger", side="Fries", drink="Soda" and print the result.

**Hint:** `**details` makes a dictionary. Access with details["key"] or details.get("key", "None").

**Spoiler Solution:**
```python
def dream_meal(**details):
    main = details.get("main", "Unknown")
    side = details.get("side", "Unknown")
    drink = details.get("drink", "Unknown")
    return f"Your meal: {main} with {side} and {drink} 🍔"

result = dream_meal(main="Burger", side="Fries", drink="Soda")
print(result)
```
**Expected Output:**
```
Your meal: Burger with Fries and Soda 🍔
```

---

## 🏆 Challenges: Epic Kitchen Quests! 🍲

These are bigger recipes—like running your own restaurant! Use arguments and returns to create reusable code. Experiment and add your twists!

### Challenge 1: Breakfast Bot (Easy) 🥞
**Story:** Build a breakfast chef that defaults to "Eggs" but lets you customize with keywords.

**What to Do:** 
- Define `cook_breakfast(main="Eggs", side="Toast")` that returns "Breakfast: [main] and [side] ready! ☕"
- Call it three ways: default, with main="Pancakes", and with keywords in reverse order.
- Print each result.
- Bonus: Add a third default parameter for "drink".

**Hint:** Mix defaults and keywords for flexibility.

**Example Output (for one call):**
```
Breakfast: Pancakes and Toast ready! ☕
```

### Challenge 2: Grocery Calculator (Medium) 🛒
**Story:** The chef calculates the total cost of groceries. It requires a base item and handles extra items with *args.

**What to Do:** 
- Define `grocery_bill(base_item, base_cost, *extras)` where extras are (item, cost) pairs.
- Return the total cost (sum base + extras costs).
- Call it with base_item="Milk", base_cost=2, and extras like ("Bread", 1), ("Apples", 3).
- Print: "Total bill: $[total] 💸"
- Handle no extras too!

**Hint:** Loop through *extras (a tuple) and add the costs (every second element).

**Example Output:**
```
Total bill: $6 💸
```

### Challenge 3: Recipe Book (Hard) 📖
**Story:** Create a recipe function that uses **kwargs for ingredients and returns a formatted recipe string.

**What to Do:** 
- Define `create_recipe(name, **ingredients)` that returns a string: "[name] Recipe: Mix [qty1] [ing1], [qty2] [ing2], etc."
- Assume kwargs like flour=2, sugar=1 (keys=ingredients, values=quantities).
- Call it for "Cookie" with flour=2, sugar=1, chocolate=0.5.
- Print the result.
- Bonus: Handle if no ingredients (return "No ingredients? Just eat air! 🌬️").

**Hint:** Loop through kwargs.items() to get key-value pairs.

**Example Output:**
```
Cookie Recipe: Mix 2 flour, 1 sugar, 0.5 chocolate
```

### Challenge 4: Master Chef Game (Epic) 🎮
**Story:** A game where the chef guesses your favorite dish based on clues (arguments) and returns a score.

**What to Do:** 
- Define `guess_dish(*clues, **details)` where *clues are words like "spicy", "sweet", and **details like color="red".
- Return a "guessed" dish based on logic (e.g., if "spicy" in clues, guess "Curry"; use if-else).
- Call it a few times and print: "Chef guesses: [dish]! Score: [len(clues) + len(details)] points 🏅"

**Hint:** Combine *args and **kwargs. Use conditions to decide the return value.

**Example Output:**
```
Chef guesses: Curry! Score: 3 points 🏅
```

---

🔥 **Chef's Secret Tip:** Arguments make your functions flexible like stretchy dough, and returns let you "serve" results to other parts of your code! If you nail these, try combining with loops or lists for mega-recipes.
