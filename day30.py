# 🔥 DAY 30 – map(), filter(), reduce() (Functional Programming POWER 💣 da mapla)

# Ithu AI / ML / Data processing la daily use aagum.
# Nee already confuse nu sonna — ippa crystal clear pannrom 😎
# Slow-aa padikalam, aana deep-aa pogalam 💪
# | Function   | Purpose                                     |
# | ---------- | ------------------------------------------- |
# | `map()`    | Every item-ku function apply                |
# | `filter()` | Condition true irundha mattum keep          |
# | `reduce()` | Ella values-um combine panni **one result
# 
# 
# ** |

# map(function, iterable)

# nums = [1, 2, 3]

# def square(x):
#     return x * x

# result = list(map(square, nums))
# print(result)


# nums = [1, 2, 3]
# squares = list(map(lambda x: x*x, nums))
# print(squares)

# Celsius to Fahrenheit
# temps = [30, 35, 40]

# f = list(map(lambda c: (c*9/5)+32, temps))
# print(f)


# nums = [1, 2, 3, 4]

# def is_even(x):
#     return x % 2 == 0

# evens = list(filter(is_even, nums))
# print(evens)

# nums = [1, 2, 3, 4]
# evens = list(filter(lambda x: x % 2 == 0, nums))
# print(evens)

# Pass mark filter
# marks = [35, 60, 80, 20]

# passed = list(filter(lambda m: m >= 50, marks))
# print(passed)

# from functools import reduce


# reduce(function, iterable)


from functools import reduce

# # nums = [1, 2, 3, 4]

# # total = reduce(lambda a, b: a + b, nums)
# # print(total)

# # (((1+2)+3)+4) = 10

# nums = [1, 2, 3, 4]

# product = reduce(lambda a, b: a * b, nums)
# print(product)


# # Max value
# nums = [10, 45, 23, 90]

# max_val = reduce(lambda a, b: a if a > b else b, nums)
# print(max_val)

# | Function | Input | Output    |
# | -------- | ----- | --------- |
# | map      | many  | many      |
# | filter   | many  | less/many |
# | reduce   | many  | **one**   |


# from functools import reduce

# nums = [1, 2, 3, 4, 5, 6]

# result = reduce(
#     lambda a, b: a + b,
#     filter(lambda x: x % 2 == 0,
#            map(lambda x: x*x, nums))
# )

# print(result)


# 1️⃣ map():
# Given names → uppercase

# 2️⃣ filter():
# Numbers > 50

# 3️⃣ reduce():
# Find product of list

# 📌 DAY 30 SUMMARY

# ✔️ map() – transform
# ✔️ filter() – select
# ✔️ reduce() – combine
# ✔️ Lambda usage
# ✔️ Real-world logic

