# 🔥 DAY 27 – GENERATORS (Python-oda MAGIC yield 💥 da mapla)

# 🔹 Generator na enna?

# 👉 Value-a one by one generate pannum
# 👉 Memory save pannum
# 👉 Iterator-oda easy version

# 🧠 Iterator = class + next()
# 🧠 Generator = function + yield 😎
# def demo():
#     return 1
#     return 2

# demo()

# def demo():
#     yield 1
#     yield 2

# demo=demo()
# print(demo)

# demo

# def numbers():
#     yield 1
#     yield 2
#     yield 3

# gen = numbers()

# # print(next(gen))
# # print(next(gen))
# # print(next(gen))

# gen = numbers()

# print(iter(gen))
# # print(next(gen))

# def count(n):
#     i = 1
#     while i <= n:
#         yield i
#         i += 1

# for x in count(5):
#     print(x)

# nums = [x for x in range(1000000)]
# print(nums)

# def evens(n):
#     for i in range(n):
#         if i % 2 == 0:
#             yield i

# for e in evens(10):
#     print(e)

# 🔹 Real-World Usage

# ✔️ Big file read
# ✔️ Logs processing
# ✔️ ML data pipeline
# ✔️ Infinite data streams

# 📌 DAY 27 SUMMARY

# ✔️ Generator function
# ✔️ yield working
# ✔️ Generator vs List
# ✔️ Generator expression
# # ✔️ Memory efficiency

