# DAY 26 – ITERATORS (HOW PYTHON LOOPS REALLY WORK)
# ✅ Iterable

# list, tuple, string, set, dict

# iter() use panna iterator create pannalaam

# nums = [1, 2, 3]
# it = iter(nums)
# print(it)
# print(next(it))
# print(next(it))
# print(next(it))

# nums = [10, 20, 30]
# it = iter(nums)

# while True:
#     try:
#         print(next(it))
#     except StopIteration:
#         break
# name = "DEVA"
# it = iter(name)

# print(next(it))
# print(next(it))

# data = {"a": 1, "b": 2}

# it = iter(data)
# print(next(it))  # key

# class Count:
#     def __init__(self, max):
#         self.num = 1
#         self.max = max

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.num <= self.max:
#             val = self.num
#             self.num += 1
#             return val
#         else:
#             raise StopIteration
        
# c = Count(5)

# for i in c:
#     print(i)


# 🔹 Real usage

# ✔️ Big files read
# ✔️ Streaming data
# ✔️ ML datasets
# ✔️ Logs processing

# Create custom iterator

# 1 to 10
# even numbers mattum print pannu

# 📌 Day 26 Summary

# ✔️ Iterable vs Iterator
# ✔️ iter(), next()
# ✔️ StopIteration
# ✔️ for loop secret
# ✔️ Custom iterator

