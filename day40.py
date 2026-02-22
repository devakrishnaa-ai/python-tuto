# # 🔹 OBJECT ORIENTED PROGRAMMING (OOPS) – FULL MASTER GUIDE

# 1️⃣ Class – Blueprint 🏗️

# 👉 Class = design / blueprint
# Real world:

# Car design

# House plan

# class Car:
#     pass

# car1 = Car()
# car2 = Car()

# car1, car2 = different objects

# Same design, different memory

# class Car:
#     def __init__(self, brand, price):
#         self.brand = brand
#         self.price = price

# car1 = Car("BMW", 5000000)    

# print(car1.brand)
# class Car:
#     wheels = 4   # class variable

#     def __init__(self, brand):
#         self.brand = brand


# 📌 Use case:

# Tax %

# Company name

# Constants

# class Car:
#     def drive(self):
#         print("Car is driving")

# c
# car1.drive()


# class Car:
#     wheels = 4

#     @classmethod
#     def change_wheels(cls, new):
#         cls.wheels = new

#         Car.change_wheels(6)

# class MathUtils:
#     @staticmethod
#     def add(a, b):
#         return a + b

# MathUtils.add(2, 3)


# class Vehicle:
#     def start(self):
#         print("Vehicle started")

# class Car(Vehicle):
#     def drive(self):
#         print("Car driving")

# c = Car()
# c.start()
# c.drive()   

# class A: pass
# class B(A): pass


# class A: pass
# class B: pass
# class C(A, B): pass

# class A: pass
# class B(A): pass
# class C(B): pass

# class A: pass
# class B(A): pass
# class C(A): pass

# class Vehicle:
#     def start(self):
#         print("Vehicle started")

# class Car(Vehicle):
#     def start(self):
#         print("Car started")

# c = Car()
# c.start()     
#   # 1️⃣2️⃣ Polymorphism – Same name, different behavior 🔥
# # Example 1: Method overriding
# for obj in [Car(), Vehicle()]:
#     obj.start()



# print(len("Mapla"))
# print(len([1,2,3]))


# class Account:
#     def __init__(self):
#         self.__balance = 1000

#     a = Account()
# a.__balance ❌ error

# def get_balance(self):
#     return self.__balance

# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Square(Shape):
#     def area(self):
#         return 4 * 4

# from abc import ABC, abstractmethod

# class Payment(ABC):
#     @abstractmethod
#     def pay(self):
#         pass

# class GPay(Payment):
#     def pay(self):
#         print("Paid via GPay") 



# class Model(ABC):
#     @abstractmethod
#     def train(self):
#         pass

# class CNN(Model):
#     def train(self):
#         print("Training CNN model")


# cla👉 Tomorrow CNN → Transformer change pannalaam
# 👉 Code break aagathu 🔥

# 🧠 FINAL SUMMARY (ENGINEER LEVEL)

# ✔️ Class → Blueprint
# ✔️ Object → Real instance
# ✔️ Constructor → Setup
# ✔️ Inheritance → Reuse
# ✔️ Polymorphism → Flexibility
# ✔️ Encapsulation → Security
# ✔️ Abstraction → Simplicity
# ✔️ Interface → Scalable design

# Seri da mapla 👍
# OOPS – FULL PRACTICAL TUTORIAL (Step-by-Step, Beginner → Pro)
# # Idha line-by-line practice pannu. Oru step-um skip pannadha 🔥
# class Student:
#     pass

# s1 = Student()
# s2 = Student()

# print(s1)
# print(s2)

# class Student:
#     def __init__(self, name, roll):
#         self.name = name
#         self.roll = roll

# s1 = Student("Deva", 101)
# s2 = Student("Kumar", 102)

# print(s1.name, s1.roll)
# print(s2.name, s2.roll)


# class Student:
#     def __init__(self, name):
#         self.name = name

#     def greet(self):
#         print("Hello", self.name)

# s = Student("Mapla")
# s.greet()

# class Student:
#     college = "ABC College"   # class variable

#     def __init__(self, name):
#         self.name = name

# s1 = Student("Deva")
# s2 = Student("Arun")

# print(s1.college)
# print(s2.college)

# class Student:
#     college = "ABC College"

#     @classmethod
#     def change_college(cls, new):
#         cls.college = new

# Student.change_college("XYZ College")
# print(Student.college)



# class MathUtil:
#     @staticmethod
#     def add(a, b):
#         return a + b

# print(MathUtil.add(2, 3))

# class Animal:
#     def speak(self):
#         print("Animal speaks")

# class Dog(Animal):
#     def bark(self):
#         print("Dog barks")

# d = Dog()
# d.speak()
# d.bark()

# class Animal:
#     def sound(self):
#         print("Some sound")

# class Dog(Animal):
#     def sound(self):
#        NotImplemented
# d = Dog()
# d.sound()

# class Bird:
#     def fly(self):
#         print("Bird flies")

# class Airplane:
#     def fly(self):
#         print("Plane flies")

# for obj in (Bird(), Airplane()):
#     obj.fly()


# class Bank:
#     def __init__(self):
#         self.__balance = 1000

#     def get_balance(self):
#         return self.__balance

# b = Bank()
# print(b.get_balance())

# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Square(Shape):
#     def area(self):
#         return 4 * 4

# s = Square()
# print(s.area())

# from abc import ABC, abstractmethod

# class Database(ABC):
#     @abstractmethod
#     def connect(self):
#         pass

#     class MySQL(Database):
#     def connect(self):
# #         print("MySQL connected")
# class Student:
#     college = "ABC College"

#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def result(self):
#         return "Pass" if self.marks >= 50 else "Fail"

# s1 = Student("Deva", 80)
# s2 = Student("Arun", 45)

# print(s1.name, s1.result())
# print(s2.name, s2.result())


