# 🗂️ FILE HANDLING in Python

# 👉 File handling na file-la data store pannradhu, read pannradhu, update pannradhu



# Text file (.txt)

# CSV file (.csv)

# JSON file (.json)

# Log files

# Dataset files (AI/ML)

# | Mode | Meaning                       |
# | ---- | ----------------------------- |
# | `r`  | Read (file irukkanum)         |
# | `w`  | Write (old data delete aagum) |
# | `a`  | Append (data add aagum)       |
# | `x`  | Create new file               |
# | `rb` | Read binary                   |
# | `wb` | Write binary                  |


# file = open("data.txt", "r")
# print(file)

# file = open("data.txt", "r")
# content = file.read()
# print(content)
# file.close()

# file = open("data.txt", "r")
# print(file.readline())
# file.close()

# file = open("data.txt", "r")
# lines = file.readlines()
# print(lines)
# file.close()


# file = open("data.txt", "w")
# file.write("Hello Mapla\n")
# file.write("Python File Handling")
# file.close()

# # 🔹 4️⃣ Appending Files

# # 👉 Old data irukkum, new data add aagum

# file = open("data.txt", "a")
# file.write("\nNew line added")
# file.close()

# with open("data.txt", "r") as file:
#     print(file.read())


# import csv

# with open("data.csv", "r") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)



# import csv

# with open("data.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["name", "age", "city"])
#     writer.writerow(["Deva", 22, "Chennai"])




# {
#   "name": "Deva",
#   "age": 22,
#   "skills": ["Python", "AI"]
# }
# import json

# with open("data.json", "r") as file:
#     data = json.load(file)
#     print(data)
#     print(data["name"])

# import json

# data = {
#     "name": "Deva",
#     "age": 22,
#     "skills": ["Python", "AI"]
# }

# with open("data.json", "w") as file:
#     json.dump(data, file, indent=4)

#     🧠 Real-Time Use Cases

# ✔️ User data store
# ✔️ Logs writing
# ✔️ Dataset handling
# ✔️ API response save
# ✔️ AI training data


# Day 36 Summary

# ✔️ File modes
# ✔️ Read / Write / Append
# ✔️ with keyword
# ✔️ CSV handling
# ✔️ JSON handling

