# Da🖥️ OS MODULE in Python (Day 37)

# 👉 os module na Operating System oda direct-a pesura bridge
# File, folder, path, system info ellam handle panna use aagum.



# import os

# print(os.getcwd())

# im📌 Use case:

# File path confusion avoid panna

# Project structure understand panna

# os.chdir("C:/Users/Deva/Documents")
# print(os.getcwd())
# print(os.listdir())



# print(os.listdir("C:\Users\devakrishna\OneDrive\Desktop\python tuto> "))



# os.mkdir("new_folder")

# os.makedirs("project/data/images")

# os.rmdir("new_folder")

# import shutil
# shutil.rmtree("project")

# open("test.txt", "w").close()

# os.remove("test.txt")

# os.rename("old.txt", "new.txt")
# os.rename("old_folder", "new_folder")
# import os
# # os.path.exists("data.txt")

# os.path.isfile("data.txt")
# os.path.isdir("project")

# path = os.path.join("project", "data", "file.txt")
# print(path)
# print(os.path.abspath("data.txt"))

# file = "data.csv"
# print(os.path.splitext(file))

# file = "data.cprint(os.environ)

# print(os.environ.get("USERNAME"))

# 📌 Real-time use:

# API keys

# Passwords

# Secure configs

# import os

# folders = ["data", "models", "logs", "output"]

# for folder in folders:
#     if not os.path.exists(folder):
#         os.mkdir(folder)
#         print(f"{folder} created")
#     else:
#         print(f"{folder} already exists")
# 📌 Use case:

# AI project structure

# Company-level practice

# 🧠 Day 37 Summary

# ✔️ os.getcwd()
# ✔️ os.chdir()
# ✔️ os.listdir()
# ✔️ Create / Delete folders
# ✔️ Rename files
# ✔️ Path handling
# ✔️ Real-time mini project

