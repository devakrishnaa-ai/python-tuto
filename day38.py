# 🔹 MODULES & PACKAGES – FULL EXPLANATION (DAY 38)

# 1️⃣ Module na enna?

# 👉 Module = oru Python file (.py)
# Athula:

# functions

# variables

# classes
# irukkum

# 📌 Purpose:

# Code re-use

# Clean structure

# Big projects handle panna

# math_utils.py

# def add(a, b):
#     return a + b

# import math
# print(math.sqrt(16))

# import math as m
# print(m.sqrt(25))

# from math import sqrt, pi
# print(sqrt(36))
# print(pi)

# from math import *

# 👉 Confusion + debugging problem
# ❌ Industry-la avoid pannuvaanga

# | Module     | Use              |
# | ---------- | ---------------- |
# | `math`     | maths operations |
# | `random`   | random values    |
# | `datetime` | date & time      |
# | `os`       | OS operations    |
# | `sys`      | system info      |
# | `json`     | JSON handling    |

# import random

# print(random.randint(1, 10))

# project/
#  ├── main.py
#  └── calc.py


# def multiply(a, b):
#     return a * b

# import calc

# print(calc.multiply(3, 4))

# 📌 Real-world use:

# AI logic separate

# Utility functions separate

# Clean architecture

# ai_project/
#  ├── utils/
#  │    ├── __init__.py
#  │    ├── math_ops.py
#  │    └── file_ops.py
#  └── main.py

# from utils.math_ops import add
# print(add(2, 3))

# import utils.math_ops as mo
# print(mo.add(5, 6))

# 7️⃣ name == "main" (CONFUSION BREAKER 🔥🔥)

# 👉 Idhu Python oda magic concept

# Simple idea:

# File direct-aa run panna → __name__ == "__main__"

# Import panna → __name__ = file name

# def greet():
#     print("Hello Mapla")

# if __name__ == "__main__":
#     greet()

# Use case (IMPORTANT):

# Testing code

# Main logic safe-aa irukka

# Large projects

# # model.py
# def train():
#     print("Training model...")

# def predict():
#     print("Predicting...")

# if __name__ == "__main__":
#     train()

# import model
# model.predict()

# 🧠 Summary (Mind-la fix panniko)

# ✔️ Module = single .py file
# ✔️ Package = folder of modules
# ✔️ Built-in vs User-defined
# ✔️ Different import styles
# ✔️ __init__.py role
# ✔️ __name__ == "__main__" = industry MUST

