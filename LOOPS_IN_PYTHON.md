# 📘 Python Notes – Loops (While Loop, Break, Continue)

This file contains notes based on my practice programs covering:
- While Loop
- Printing numbers
- Multiplication tables
- Searching using loop
- Break and Continue statements

---

# 🔹 1️⃣ While Loop in Python

## 📌 What is a While Loop?

A `while` loop executes a block of code as long as the condition is True.

```python
count = 1
while count <= 5:
    print("Hello")
    count += 1
```

### ✅ Important:
- Initialization
- Condition
- Increment / Decrement

---

# 🔹 2️⃣ Printing Numbers Using While Loop

## Print 1 to 5

```python
i = 1
while i <= 5:
    print(i)
    i += 1
```

## Print 5 to 1

```python
i = 5
while i >= 1:
    print(i)
    i -= 1
```

---

# 🔹 3️⃣ Printing 1 to 100

```python
i = 1
while i <= 100:
    print(i)
    i += 1
```

---

# 🔹 4️⃣ Multiplication Table

```python
i = 1
n = int(input("Enter number: "))

while i <= 10:
    print(n * i)
    i += 1
```

### Reverse Multiplication

```python
i = 10
while i >= 1:
    print(n * i)
    i -= 1
```

---

# 🔹 5️⃣ Loop Through List

```python
nums = [1,4,9,16,25,36,49,64,81,100]
idx = 0

while idx < len(nums):
    print(nums[idx])
    idx += 1
```

---

# 🔹 6️⃣ Search Element in Tuple

```python
num = (1,4,9,16,25,36,49,64,81,100)
x = 36
i = 0

while i < len(num):
    if num[i] == x:
        print("Found at index", i)
        break
    i += 1
```

---

# 🔹 7️⃣ Break Statement

`break` is used to immediately exit the loop.

```python
i = 1
while i <= 5:
    if i == 3:
        break
    print(i)
    i += 1
```

---

# 🔹 8️⃣ Continue Statement

`continue` skips the current iteration and moves to next iteration.

```python
i = 0
while i <= 5:
    i += 1
    if i == 3:
        continue
    print(i)
```

---

# 🔥 Important Learning Points

- Always update the loop variable.
- If not updated → Infinite loop.
- Use `break` to stop loop.
- Use `continue` to skip iteration.
- Use `len()` to loop through lists/tuples.

---

# 🚀 Learning Progress

- Lists ✅
- Strings ✅
- Sets ✅
- Dictionaries ✅
- While Loops ✅

Next Step: For Loop & Nested Loops 💪🔥

---

Santosh Pujari  
Python Learning Journey 🚀