# 🔥 DAY 28 – DECORATORS (🔥 Engineer-Level Concept da mapla)

# Ithu Python-oda MOST IMPORTANT advanced concept
# AI / Backend / System design ellathukkum use aagum 💯
# Konjam slow-aa padikalam, but deep-aa puriyanum.

# 🔹 Decorator na enna?

# 👉 Oru function-a modify panna use pannra oru function
# 👉 Original function-a touch pannama
# 👉 Extra behavior add pannalam

# def outer():
#     print("Outer function")

#     def inner():
#         print("Inner function")

#     inner()

# outer()

# def shout():
#     print("HELLO")

# def call(func):
#     func()

# call(shout)

# def outer():
#     def inner():
#         print("Inner function")
#     return inner

# x = outer()
# x()

# def decorator(func):
#     def wrapper():
#         print("Before function")
#         func()
#         print("After function")
#     return wrapper

# # def say_hello():
# #     print("Hello")

# # say_hello = decorator(say_hello)
# # say_hello()
# @decorator
# def say_hello():
#     print("Hello")

# say_hello()



# def logger(func):
#     def wrapper():
#         print("Function started")
#         func()
#         print("Function ended")
#     return wrapper

# @logger
# def process():
#     print("Processing data...")


# process()

# def smart_divide(func):
#     def wrapper(a, b):
#         if b == 0:
#             print("Cannot divide by zero")
#         else:
#             func(a, b)
#     return wrapper

# @smart_divide
# def divide(a, b):
#     print(a / b)

# divide(10, 2)
# divide(10, 0)

# def my_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Before")
#         result = func(*args, **kwargs)
#         print("After")
#         return result
#     return wrapper

# import time

# def timer(func):
#     def wrapper():
#         start = time.time()
#         func()
#         end = time.time()
#         print("Time:", end - start)
#     return wrapper

# @timer
# def big_task():
#     for i in range(1000000):
#         pass

# big_task()

# 👉 Model training time measure panna use pannuva 🔥

# def upper(func):
#     def wrapper():
#         return func().upper()
#     return wrapper

# def stars(func):
#     def wrapper():
#         return "***" + func() + "***"
#     return wrapper

# @stars
# @upper
# def text():
#     return "hello"

# print(text())

# Create decorator
# Print "Access granted"
# Call function
# Print "Done"
# 📌 DAY 28 SUMMARY

# ✔️ Decorator concept
# ✔️ @ syntax
# ✔️ With arguments
# ✔️ *args, **kwargs
# # ✔️ Real-world use

