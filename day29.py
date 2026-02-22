# Ithu Python advanced + interview + real-world concept.
# Decorators purincha apram closures romba easy 😎

# 🔹 Closure na enna?

# 👉 Inner function,
# 👉 Outer function variables-a remember pannum
# 👉 Outer function execution mudincha apram kooda 💥

# def outer():
#     msg = "Hello"

#     def inner():
#         print(msg)

#     inner()

# outer()


# def outer():
#     msg = "Hello"

#     def inner():
#         print(msg)

#     return inner   # 👈 return function

# func = outer()
# func()

# print(func.__closure__)

# def multiplier(x):
#     def multiply(y):
#         return x * y
#     return multiply

# double = multiplier(2)
# triple = multiplier(3)

# print(double(10))
# print(triple(10))

# def counter():
#     count = 0

#     def increment():
#         nonlocal count
#         count += 1
#         return count

#     return increment

# c = counter()
# print(c())
# print(c())
# print(c())

# def outer():
#     x = 10
#     def inner():
#         nonlocal x
#         x += 5
#         print(x)
#     inner()

# outer()
# def decorator(func):
#     def wrapper():
#         print("Before")
#         func()
#         print("After")
#     return wrapper

# 🔹 Real-World Use Cases

# ✔️ Caching
# ✔️ Rate limiting
# ✔️ Authentication
# ✔️ ML model config store
# ✔️ Logger
# ✔️ Factory functions

# Closure create pannu
# input: starting value
# function call pannumbothu
# +10 add pannanum

# 📌 DAY 29 SUMMARY

# ✔️ Closure concept
# ✔️ Memory retention
# ✔️ nonlocal
# ✔️ Closure vs class
# ✔️ Decorator relation

