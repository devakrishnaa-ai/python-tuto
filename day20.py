# DAY 20 – MEMORY MANAGEMENT & OBJECT BEHAVIOR (🔥 AI ENGINEER CORE 🔥)

# 1️⃣ Memory Management na enna?

# 👉 Python objects create pannum
# 👉 Objects-ku memory allocate pannum
# 👉 Use mudinjuduna free pannum

# Idha automatic-aa handle pannurathu = Python memory management

# 2️⃣ Variables actually store pannurathu enna?

# 👉 Variable value-a illa
# # 👉 Object reference (address)-a store pannum
# a = 10
# b = 10
# print(id(a))
# print(id(b))

# 4️⃣ Mutable vs Immutable (🔥 MOST IMPORTANT 🔥)
# 🔹 Immutable Objects

# 👉 Change panna mudiyadhu

# int

# float

# string

# tuple

# bool

# # x = 10
# # x = x + 1
# # print(x)

# 🔹 Mutable Objects

# 👉 Change panna mudiyum

# list

# set

# dict


# lst = [1, 2, 3]
# lst.append(4)
# print(lst)  # 

# a = [1, 2, 3]
# b = a.copy()

# b.append(4)
# print(a)
# print(b)



# a = [[1, 2], [3, 4]]
# b = a.copy()

# b[0].append(99)
# print(a)

import copy

# a = [[1, 2], [3, 4]]
# b = copy.deepcopy(a)

# b[0].append(99)
# print(a)
# print(b)

# AI datasets work panna deepcopy must

# 9️⃣ Why this is IMPORTANT for AI?

# Large datasets 🧠

# Memory leak avoid

# Model training speed

# Bug-free pipeline

# Clean reusable functions

# import copy

# data = [[10, 20], [30, 40]]

# a = [1, 2, 3]
# a = None
# print(a)  # 

# # 1) shallow copy create pannu
# shallow_copy = copy.copy(data)
# # 2) deep copy create pannu
# deep_copy = copy.deepcopy(data)
# # 3) inner list modify panni difference observe pannu
# shallow_copy[0].append(99)
# print("Original Data:", data)  # Original data 


# 📌 Day 20 Summary

# ✔️ Memory management
# ✔️ Reference vs value
# ✔️ Mutable vs Immutable
# ✔️ Shallow copy
# ✔️ Deep copy
# ✔️ Garbage collection

