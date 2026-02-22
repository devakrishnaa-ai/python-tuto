# 🟢 DAY 25 – GENERATOR EXPRESSION (🔥 MEMORY SAVER 🔥)


# 🔹 Generator Expression na enna?

# 👉 List Comprehension mathiri thaan
# 👉 But full data memory-la store pannadhu
# 👉 One-by-one value produce pannum

# 🔥 Large data-ku BEST
# nums = [i*i for i in range(1, 6)]
# print(nums)

# gen = (i*i for i in range(1, 6))

# for val in gen:
#     print(val)



# gen = (i*i for i in range(1, 6))

# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))

# (expression for item in iterable)


# evens = (i for i in range(1, 11) if i % 2 == 0)

# for e in evens:
#     print(e)


# nums = [i for i in range(10_000_000)]   # heavy
# nums = (i for i in range(10_000_000))   # light



# gen = (i for i in range(3))

# for i in gen:
#     print(i)

# for i in gen:
# #     print(i)

# gen = (i*i for i in range(5))
# lst = list(gen)
# print(lst)

# # streaming large dataset
# def read_data():
#     for i in range(1, 1000000):
#         yield i

# for record in read_data():
#     pass

# print(i)

# nums = range(1, 21)

# # 1) odd numbers mattum generator create pannu
# # 2) square pannunga
# # 3) for loop-la print pannu


# 📌 Day 25 Summary

# ✔️ Generator expression meaning
# ✔️ Lazy evaluation
# ✔️ Memory advantage
# ✔️ next() usage
# ✔️ Real AI usage

