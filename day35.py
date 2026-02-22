# 🗓️ Day 35 – Custom Exceptions in Python
# 🔹 Custom Exception na enna?

# Python-la already neraya built-in exceptions irukku
# (ValueError, TypeError, ZeroDivisionError etc.)

# Aana namma own rules ku exception venumna
# 👉 Custom Exception create pannalam

# Example:

# Age < 18 → error

# Balance < withdrawal amount → error

# Password weak → error



# 🗓️ Day 35 – Custom Excepclass MyError(Exception):
#     pass

# class AgeError(Exception):
#     pass

# age = int(input("Enter your age: "))

# if age < 18:
#     raise AgeError("Age must be 18 or above")
# else:
#     print("Eligible")



# class InsufficientBalanceError(Exception):
#     pass

# balance = 5000
# withdraw = int(input("Enter amount: "))

# if withdraw > balance:
#     raise InsufficientBalanceError("Not enough balance")
# else:
#     balance -= withdraw
#     print("Transaction successful")
#     print("Balance:", balance)

# class PasswordError(Exception):
#     pass

# try:
#     password = input("Enter password: ")

#     if len(password) < 8:
#         raise PasswordError("Password too short")

#     print("Password accepted")

# except PasswordError as e:
#     print("Error:", e)

# class LoginError(Exception):
#     def __init__(self, message):
#         super().__init__(message)

# try:
#     username = "admin"
#     if username != "root":
#         raise LoginError("Invalid user")

# except LoginError as e:
#     print(e)
# 
# 📝 Day 35 Summary

# ✔️ Custom Exception enna
# ✔️ How to create
# ✔️ raise keyword
# ✔️ try/except with custom error
# ✔️ Real-world examples


