# 🔥 DAY 31 – zip() & enumerate() (Data Handling SUPERPOWER 💥 da mapla)

# Ithu clean code + interview + real-world la romba use aagum.
# for loop-ai professional level-ku kondu pogum 😎


# 🔹 zip() – Multiple data-va combine pannrathu



# 👉 Two (or more) lists-a pair pannum
# 👉 Index-wise combine pannum


# marks = [80, 75, 90]

# result = zip(names, marks)
# print(list(result))

# for name, mark in zip(names, marks):
#     print(name, "->", mark)

# a = [1, 2, 3]
# b = [10, 20]

# print(list(zip(a, b)))

# 🧠 Shortest length varaikum thaan zip() pogum

# students = ["A", "B", "C"]
# results = ["Pass", "Fail", "Pass"]

# report = dict(zip(students, results))
# print(report)


# enumerate() – Index + Value together
# 📌 enumerate() na enna?

# 👉 Loop-la index + value kudukkum
# 👉 Manual counter thevai illa ❌

# names = ["Deva", "Kumar", "Ravi"]
# i = 0
# for name in names:
#     print(i, name)
#     i += 1

# for index, name in enumerate(names):
#     print(index, name)

# for index, name in enumerate(names, start=1):
#     print(index, name)

# menu = ["Idli", "Dosa", "Vada"]

# for i, item in enumerate(menu, start=1):
#     print(f"{i}. {item}")




# names = ["Deva", "Kumar", "Ravi"]
# marks = [80, 75, 90]

# for i, (name, mark) in enumerate(zip(names, marks), start=1):
#     print(i, name, mark)

# pairs = [('a', 1), ('b', 2)]

# letters, numbers = zip(*pairs)

# print(letters)
# print(numbers)

# 1️⃣ zip():
# names + ages → dictionary

# 2️⃣ enumerate():
# Print list items with index from 1

# 3️⃣ zip + enumerate:
# Print roll number, name, mark



# ✔️ zip() usage
# ✔️ enumerate() usage
# ✔️ Real-world patterns
# ✔️ Interview-ready

