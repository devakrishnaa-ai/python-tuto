# DAY 19 – Built-in Functions (len, sum, min, max, any, all, zip, enumerate)

# nums = [10, 20, 30, 40]
# print(len(nums))


# 🧠 AI-la:

# Dataset size

# Batch size

# Sentence length (NLP)

# marks = [60, 70, 80]
# print(sum(marks))
# avg = sum(marks) / len(marks)
# print(avg)


# scores = [45, 88, 72, 90]
# print(min(scores))
# print(max(scores))

# 🧠 Use cases:

# Lowest loss

# Highest accuracy

# Best prediction score

# checks = [False, False, True]
# print(any(checks))

# marks = [30, 40, 80]
# print(any(m >= 50 for m in marks))

# checks = [True, True, False]
# print(all(checks))

# marks = [60, 70, 80]
# print(all(m >= 50 for m in marks))

# names = ["Deva", "Arun", "Karthi"]
# marks = [78, 45, 88]

# result = list(zip(names, marks))
# print(result)

# 🔥 Dataset feature + label combine




# names = ["AI", "ML", "DL"]

# for i, name in enumerate(names, start=1):
#     print(i, name)

# names = ["Deva", "Arun", "Karthi"]
# marks = [78, 45, 88]

# students = list(zip(names, marks))

# passed = list(filter(lambda x: x[1] >= 50, students))

# topper = max(passed, key=lambda x: x[1])

# print(passed)
# print(topper)
# 🔥🔥 THIS IS DATA PIPELINE THINKING 🔥🔥

# names = ["A", "B", "C", "D"]
# marks = [45, 67, 89, 30]

# # 1) zip pannu
# students = list(zip(names, marks))
# # 2) pass students filter pannu
# passed = list(filter(lambda x: x[1] >= 50, students))

# # 3) topper find pannu
# topper = max(passed, key=lambda x: x[1])
# # 4) total marks calculate pannu
# total_marks = sum(marks)
# print("Students:", students)

# 📌 Day 19 Summary

# ✔️ len
# ✔️ sum
# ✔️ min / max
# ✔️ any / all
# ✔️ zip
# ✔️ enumerate
# ✔️ Real AI usage

