# 🟢 DAY 23 – DICTIONARY COMPREHENSION (🔥 ADVANCED PYTHON 🔥)


# 🔹 Dictionary Comprehension na enna?

# 👉 Loop use pannama dictionary create pannurathu
# 👉 Clean + fast + readable

# squares = {}
# for i in range(1, 6):
#     squares[i] = i * i

#     print(squares)
# squares = {i: i*i for i in range(1, 6)}
# print(squares)


# {key_expression : value_expression for item in iterable}

# even_squares = {i: i*i for i in range(1, 11) if i % 2 == 0}
# print(even_squares)

# result = {i: "Even" if i % 2 == 0 else "Odd" for i in range(1, 6)}
# print(result)

# names = ["Deva", "Arun", "Karthi"]
# marks = [78, 45, 88]

# # students = {names[i]: marks[i] for i in range(len(names))}
# # print(students)

# students = {name: mark for name, mark in zip(names, marks)}
# print(students)

# marks = {"A": 40, "B": 60, "C": 80}

# updated = {k: v+5 for k, v in marks.items()}
# print(updated)

# passed = {k: v for k, v in marks.items() if v >= 50}
# print(passed)


# scores = {"model1": 0.85, "model2": 0.92, "model3": 0.78}

# # select good models
# good_models = {k: v for k, v in scores.items() if v >= 0.8}
# print(good_models)



# names = ["Deva", "Arun", "Karthi", "Bala"]
# marks = [78, 45, 88, 60]

# # 1) name:marks dictionary create pannu


# # 2) pass students mattum filter pannu (>=50)
# # 3) add 5 bonus marks to passed students


# 📌 Day 23 Summary

# ✔️ Dictionary comprehension syntax
# ✔️ Conditions
# ✔️ zip usage
# ✔️ Modify & filter dict
# ✔️ Real AI usage

