# print()
# len()
# type()
# sum()
# max()
# min()
# sorted()
# range()
# abs()
# round()
# 0

# nums = [10, 20, 30]
# print(len(nums))
# print(sum(nums))
# print(max(nums))


# def greet():
#     print("Hello Mapla")

# greet()

# def add(a, b):
#     return a + b

# print(add(5, 3))   # a=5, b=3

# # print(add(b=3, a=5))
# def greet(name="User"):
#     print("Hello", name)

# greet()
# greet("Deva")


# def total(*nums):
#     s = 0
#     for n in nums:
#         s += n
#     return s

# print(total(1, 2, 3, 4))

# def profile(**data):
#     for k, v in data.items():
#         print(k, v)

# profile(name="Deva", role="AI", exp=1)

# def square(x):
#     return x * x
# squares = square(2)
# print(squares)

# def stats(nums):
#     return min(nums), max(nums), sum(nums)

# low, high, total = stats([1, 2, 3, 4])
# print("Low:", low)
# print("High:", high)
# print("Total:", total)

# def factorial(n):
#     if n == 0:
#         return 1
#     return n * factorial(n - 1)

# print(factorial(5))  # 5! = 5 * 4 * 3 * 2 * 1 = 120

# square = lambda x: x * x
# print(square(5))

# # add = lambda a, b: a + b
# # print(add(10, 20))

# nums = [1, 2, 3]
# squares = list(map(lambda x: x*x, nums))
# print(squares)




# def clean_scores(scores):
#     return list(filter(lambda x: x is not None, scores))


# def calculate_stats(scores):
#     return {
#         "min": min(scores),
#         "max": max(scores),
#         "avg": sum(scores) / len(scores)
#     }

# def result(score, pass_mark=50):
#     return "Pass" if score >= pass_mark else "Fail"

# scores = [80, 45, None, 90, 60]

# cleaned = clean_scores(scores)
# stats = calculate_stats(cleaned)

# print("Stats:", stats)

# for s in cleaned:
#     print(s, result(s))
# Q1
# # function to check prime number
# def is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True


# is_prime(11)  
# # Q2
# # lambda to find max of two numbers
# max_lambda = lambda a, b: a if a > b else b



# Q3
# recursive function to find sum of n numbers

# def recursive_sum(n):
#     if n <= 0:
#         return 0
#     return n + recursive_sum(n - 1)
# print(recursive_sum(5))  # 5 + 4 + 3 + 2 + 1 = 15

