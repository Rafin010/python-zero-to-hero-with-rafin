# Python Syntax Cheatsheet

```python
# variable
name = "Rafin"

# condition
if age >= 18:
    print("adult")

# loop
for item in items:
    print(item)

# function
def add(a: int, b: int) -> int:
    return a + b

# list comprehension
squares = [n * n for n in range(5)]

# dictionary
profile = {"name": "Rafin", "level": 1}

# exception
try:
    number = int(value)
except ValueError:
    print("Please enter a number")
