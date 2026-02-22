# 🔥 DAY 34 – try & except (DEEP DIVE 🔍 da mapla)

# DAY 32 → error types
# DAY 33 → why exception handling
# 👉 Ippo DAY 34 la heart of error handling: try & except
# Oru concept-um miss pannaama, engineer-level explain pannren 💪



# try:
#     # risky code
# try:
#     print("Start")
#     x = 10 / 0
#     print("End")
# except:
#     print("Error occurred")


# 🧠 2️⃣ except block – enna?

# 👉 try-la error vandha
# 👉 handle pannra code inga podanum

# except:
#     # handle error

# try:
#     x = 10 / 0
# except ZeroDivisionError:
#     print("Cannot divide by zero")


# try:
#     a = int(input("Enter number: "))
#     print(10 / a)

# except ValueError:
#     print("Enter numbers only")

# except ZeroDivisionError:
#     print("Cannot divide by zero")



# try:
#     x = 10 / 0
# except ZeroDivisionError:
#     print("Zero division")
# except Exception:
#     print("General error")


# try:
#     a = int(input("Enter number: "))
#     print(10 / a)

# except (ValueError, ZeroDivisionError):
#     print("Invalid input or division error")



# data = ["10", "20", "x", "5"]

# for d in data:
#     try:
#         num = int(d)
#         print(100 / num)
#     except ValueError:
#         print("Bad data skipped")
#     except ZeroDivisionError:
#         print("Zero skipped")


# ⚠️ENGINEER RULES (IMPORTANT 🔥)

# ❌ except: blindly use pannadha
# ❌ Errors hide pannaadha
# ✅ Specific exception catch pannu
# ✅ Error message log pannu
# ✅ Clean readable handling

# 1️⃣ Write program with two except blocks
# ValueError & ZeroDivisionError

# 2️⃣ Print actual error message using "as e"

# 3️⃣ Try wrong except order
# Observe behavior



# 📌 DAY 34 SUMMARY

# ✔️ try block behavior
# ✔️ except block usage
# ✔️ Specific vs generic except
# ✔️ Multiple except
# ✔️ Order importance
# ✔️ Real-world handling





