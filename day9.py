# 🟢 DAY 9 – PYTHON DATA STRUCTURES

# List | Tuple | Set | Dictionary
# 👉 AI engineer ku idhu heart & blood da 💉🧠


# Properties

# Ordered ✅

# Mutable (change pannalaam) ✅

# Duplicates allowed ✅
# nums = [10, 20, 30]


# nums.append(40)
# nums.insert(1, 15)
# nums.remove(20)
# nums.pop()
# nums[0] = 100

# for n in nums:
#     print(n)


# AI Use Case

# Dataset values

# Model outputs

# Feature lists

# Properties

# Ordered ✅

# Immutable ❌ (change panna mudiyathu)

# Faster than list ⚡

# point = (10, 20)
# print(point[0])

# point[0] = 5   # Error

# AI Use Case

# Coordinates

# Fixed configs

# Model parameters (read-only)

# ids = {1, 2, 3, 3}
# print(ids)   # {1, 2, 3}

# A = {1, 2, 3}
# B = {3, 4, 5}

# print(A | B)   # Union
# print(A & B)   # Intersection
# print(A - B)  
# print(B - A)   # Difference
# print(A ^ B)   

# AI Use Case

# Unique labels

# Vocabulary

# Duplicate removal
# student = {
#     "name": "Deva",
#     "marks": 85,
#     "pass": True
# }

# print(student)

# print(student["name"])
# print(student.get("age"))   # Safe access

# student["marks"] = 90
# student["age"] = 21



# print(student)


# for key, value in student.items():
#     print(key, value)

# AI Use Case

# JSON data

# Model configs

# Feature-value mapping

# list(set([1, 2, 2, 3]))   # Remove duplicates
# tuple([1, 2, 3])

# dataset = [
#     {"name": "A", "score": 90},
#     {"name": "B", "score": 70},
#     {"name": "C", "score": 85}
# ]

# for data in dataset:
#     if data["score"] >= 80:
#         print(data["name"], "Selected")

# nums = [1, 2, 2, 3]
# unique_nums = list(set(nums))
# print(unique_nums)



# student = {"name": "AI", "marks": 60}
# # increase marks by 10
# student["marks"] += 10
# print(student)

# s = {1, 2, 3}
# t = {3, 4}
# # find common elements
# common = s & t
# print(common)



