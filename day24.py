# DAY 24 – SET COMPREHENSION (ADVANCED PYTHON)
# 🔹 Set na enna? (Quick recap)

# 👉 Unique values mattum store pannum
# 👉 Order illa
# 👉 Duplicates auto remove

# nums = [1, 2, 2, 3, 4, 4]
# print(set(nums))
# squares = set()
# for i in range(1, 6):
#     squares.add(i * i)
# print(squares)



# squares = {i * i for i in range(1, 6)}
# print(squares)

# {expression for item in iterable}

# evens = {i for i in range(1, 11) if i % 2 == 0}
# print(evens)



# emails = ["a@gmail.com", "b@gmail.com", "a@gmail.com"]

# unique_domains = {email.split("@")[1] for email in emails}
# print(unique_domains)


# labels = ["cat", "dog", "cat", "bird", "dog"]

# unique_labels = {label for label in labels}
# print(unique_labels)
# Classification classes extract pannurathu

# Day 24 Summary
# ✔️ Set comprehension syntax
# ✔️ Condition usage
# ✔️ Duplicate removal
# ✔️ Real-world usage

