# 🟢 DAY 18 – map(), filter(), sorted() (🔥 CORE PYTHON POWER 🔥)

# 1️⃣ map() – Transform pannurathu
# 🔹 Meaning

# 👉 List-oda ellaa elements-um eduthu
# # 👉 oru function apply pannurathu


# # map(function, iterable)

# nums = [1, 2, 3, 4]

# def square(x):
#     return x * x

# result = list(map(square, nums))
# print(result)



# 👉 map = change / transform
# nums = [1, 2, 3, 4]
# result = list(map(lambda x: x*x, nums))
# print(result)

# prices = [100, 200, 300]

# # add 18% GST
# final_prices = list(map(lambda p: p + p*0.18, prices))
# print(final_prices)


# 2️⃣ filter() – Select pannurathu

# filter(function, iterable)

# nums = [1, 2, 3, 4, 5, 6]

# def is_even(x):
#     return x % 2 == 0

# evens = list(filter(is_even, nums))
# print(evens)


# nums = [1, 2, 3, 4, 5, 6]

# def is_even(x):
#     return x % 2 == 0

# evens = list(filter(is_even, nums))
# print(evens)



# marks = [23, 67, 45, 90, 12, 78]

# passed = list(filter(lambda m: m >= 50, marks))
# print(passed)


# 🔥 Low quality data remove pannurathu

# 3️⃣ sorted() – Order pannurathu
# 🔹 Meaning
# sorted(iterable, key=..., reverse=True/False)

# nums = [5, 2, 9, 1]
# print(sorted(nums))

# print(sorted(nums, reverse=True))

# names = ["ram", "arun", "vijay"]

# # sort by length
# print(sorted(names, key=lambda x: len(x)))

# students = [("A", 80), ("B", 45), ("C", 90)]

# # sort by marks
# result = sorted(students, key=lambda x: x[1], reverse=True)
# print(result)

# 🔥 Recommendation systems, ranking models idhu base

# nums = [1, 2, 3, 4, 5, 6]

# result = sorted(
#     map(lambda x: x*x,
#         filter(lambda x: x % 2 == 0, nums)
#     ),
#     reverse=True
# )

# print(result)

# 🔥🔥 THIS IS REAL DATA PIPELINE THINKING 🔥🔥

# students = [("Deva", 78), ("Arun", 45), ("Karthi", 88), ("Bala", 60)]

# # 1) pass (>=50) students filter pannu
# passed_students = list(filter(lambda s: s[1] >= 50, students))
# # 2) marks descending order sort pannu
# sorted_students = sorted(passed_students, key=lambda s: s[1], reverse=True)
# # 3) names mattum eduthu print pannu
# names = list(map(lambda s: s[0], sorted_students))
# print(names)

# 📌 Day 18 Summary

# ✔️ map → transform
# ✔️ filter → select
# ✔️ sorted → order
# ✔️ Lambda usage
# ✔️ Real AI pipelines

