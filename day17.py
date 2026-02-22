# 🟢 DAY 17 – LAMBDA FUNCTIONS (🔥 AI / DATA PIPELINE FAVORITE 🔥)

# 🔹 Lambda function na enna?

# 👉 Small, one-line function
# 👉 Name illa (anonymous function)
# 👉 Quick operations-ku use pannuvaanga

# lambda arguments : expression

# square = lambda x: x * x
# print(square(5))

# ✅ Small logic
# ✅ One-time use
# ✅ map / filter / sorted

# add = lambda a, b: a + b
# print(add(10, 20))

# nums = [1, 2, 3, 4]

# squares = list(map(lambda x: x*x, nums))
# # print(squares)
# nums = [1, 2, 3, 4, 5, 6]

# evens = list(filter(lambda x: x % 2 == 0, nums))
# print(evens)

# nums = [5, 2, 9, 1]

# sorted_nums = sorted(nums, key=lambda x: x)
# print(sorted_nums)

# marks = [35, 78, 90, 45, 66]

# passed = list(filter(lambda m: m >= 50, marks))
# print(passed)

# 👉 Dataset clean pannurathu idhu thaan 🔥

# check = lambda x: "Even" if x % 2 == 0 else "Odd"
# print(check(7))

# nums = [1, 2, 3, 4, 5]

# # 1) odd numbers mattum eduthu
# odd= list(filter(lambda x: x % 2 != 0, nums))
# print(odd)
# # 2) cube pannunga
# cubed=list(map(lambda x: x**3, odd))
# print(cubed)

# 📌 Day 17 Summary

# ✔️ Lambda meaning
# ✔️ Syntax
# ✔️ map / filter / sorted
# ✔️ Real AI usage
# ✔️ When NOT to use lambda


