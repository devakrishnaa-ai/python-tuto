# 👉 Interview + Real-world + AI projects level

# text = "  hello AI Engineer  "

# print(text.lower())
# print(text.upper())
# print(text.strip())
# print(text.lstrip())
# print(text.rstrip())
# msg = "I like Java"
# print(msg.replace("Java", "Python"))
# print(msg.replace("Java", "C++"))
# sentence = "AI is the future"
# words = sentence.split(" ")
# print(words)
# words = ["AI", "Engineer"]
# print(" ".join(words))
# text = "hello"
# print(text.find("e"))   # 1
# print(text.find("z"))   # -1
# email = "test@gmail.com"
# print(email.endswith("@gmail.com"))
# print(email.startswith("test"))
# print("AI123".isalnum())
# print("AI".isalpha())
# print("123".isdigit())

# def clean_text(text):
#     return text.lower().strip()

# result=clean_text("  Hello AI Engineer  ")
# print(result)
# nums = [10, 20, 30]
# nums.append(40)
# nums.insert(1, 15)
# nums.extend([50, 60])
# nums.remove(20)
# nums.pop()
# nums.pop(0)
# print(nums.index(30))
# print(nums.count(10))
# nums.sort()
# nums.reverse()

# a = [1, 2, 3]
# b = a.copy()
# print(b)
# print(nums)


# scores = [80, 90, 60]

# passed = []
# for s in scores:
#     if s >= 70:
#         passed.append(s)

# print(passed)

# student = {"name": "Deva", "marks": 85}
# print(student.get("age"))        # None
# print(student.get("age", 0))     # Default
# print(student.keys())
# print(student.values())
# print(student.items())
# student["marks"] = 90
# student["age"] = 21

# student.update({"grade": "A"})
# print(student)
# student.pop("age")
# student.popitem()
# print(student)
# student.clear()
# print(student)

# model_config = {
#     "lr": 0.2,
#     "epochs": 10
# }

# if model_config.get("lr") < 0.1:
#     print("Safe learning rate")
# else:
#     print("High learning rate")

# # Q1
# text = "  Hello AI  "
# # output: "hello ai"
# print(text.lower().strip())

# # Q2
# nums = [1, 2, 3]
# nums.extend([4, 5])
# nums.sort(reverse=True)
# print(nums)

# # Q3
# student = {"name": "AI", "marks":60}
# # if marks >= 75 add key "result": "Pass"
# # else "Fail"
# if student["marks"] >= 75:
#     student["result"] = "Pass"
# else:
#     student["result"] = "Fail"
# print(student)

