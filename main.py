# print("Hello Usman")



# # Variables
# # Varibles = Data Stores krna ka box
# name = "UsmanUmer"
# age = 19
# print("Hello ", name , "How old are you ", age)



# # Data types
# # python mein different type ka data hota haa
# name = "Usman"
# age = 20
# price = 99.5
# is_student = True


# # Input(function)
# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# print("Hello ", name, "How old are you ", age)



# # If else Condition
# age = 18
# if age >= 18:
#     print("Adult")
# else:
#     print("Minor")



# # Loop
# # loop = Same kam bar bar krna
# for i in range(5):
#     print(i)
# # range(5) kya hai
# # 0 sa 4 tak numbers do


# # While loop
# count = 10
# while count <= 20:
#     print(count)
#     count += 1  




# Function
# Function = reusable code back
# def greet():
#     print("Hello")
# greet()




# Function with parameter
# def greet(name):
#     print("Hello", name)
# greet("Usman")




# # List
# # Multiple cheezein store krna
# fruits = ["apple", "bananana", "mango"]
# # Add new items
# fruits.append("orange")
# print(fruits[3])

# # Index kya hota hai
# # items                    index
# # Apple                      0
# # bananana                   1
# # mango                      3
# # python counting 0 sa start krta hai




# # Dictionary
# # key + Value pair.
# students = {
#     "name": "UsmanUmer",
#     "city": "Lahore",
#     "age": 19
# }
# print(students["city"])





# OOPS (CLASSES)
# Real World Objects banana.
# class Car:
#     def __init__(self, brand):
#         self.brand = brand
#     def show(self):
#         print(self.brand)
# c1 = Car("BMW")
# c1.show()



# File Handling
# file banana yaa read krna 
# file = open("text.txt", "w")
# file.write("Helo")
# print("File done ha")
# file.close()




# Error Handling
# Program crashh hona se bachana
# try:
#     num = int(input("Enter number: "))
#     print(num)
# except:
#     print("Wrong Number")



# Ab Kya Practice Karni Hai? 🧠
# Beginner Projects

# print("================Simple Practice=====================")
# num1 = int(input("Enter your First Number: "))
# num2 = int(input("Enter your Secound Number: "))

# # ========== Proccess
# # 1. One Number to User
# # 2. Secound Number to User

# addition = num1 + num2
# substraction = num1 - num2

# # Output
# print("This is Add: ", addition)
# print("This is Sub: ", substraction)





# # Next Concept Suggestion 
# age = int(input("Enter your age = "))

# # Sab se pehle bari value (20) check karein
# if age >= 20:
#     print("Yuh You passes you are 20 years old or older")

# # Agar 20 se chota hai, toh check karein kya 10 se bara/barabar hai?
# elif age >= 10:
#     print("You are older age (between 10 and 19)")

# # Agar age 10 se bhi choti hai (jaise 5, 8, etc.)
# else:
#     print("You are too young. Plz select a valid number.")









# name = input("Enter your Name: ")
# marks = int(input("Enter your marks: "))
# print("Student-Name: ", name)
# print("Marks: ", marks)

# if marks > 100:
#     print("Invalid Marks")
# elif marks >= 90:
#     print("Grade: A")
# elif marks >= 70:
#     print("Grade: B")
# elif marks  >= 50:
#     print("Grade: C")
# else:
#     print("Fail")




# Project — Multiplication Table
# num = int(input("Enter Number: "))

# for i in range(1,11):
#     print(num, "x", i, "=", num * i)




# while True:
#     guess = input("Enter your password: ")

#     if guess == "admin":
#         print("Access Granted")
#         break
#     else:
#         print("try again")


# i = 5
# while i >= 1:
#     print(i)
#     i -= 1
# print("GO")






# TO-TODO-APP
# User
# tasks = []

# while True:
#     print("\n===== TO-DO APP =====")
#     print("1. Add Task")
#     print("2. View Tasks")
#     print("3. Exit")

#     user = input("Enter Your Choice: ")

#     if user == "1":
#         task = input("Enter Your Task: ")
#         tasks.append(task)
#         print("Task added")

#     elif user == "2":
#         print("\n View Task")
#         for index, task in enumerate(tasks, start=1):
#             print(index, "-", task)

#     elif user == "3":
#         print("Good Byee")
#         break
#     else:
#         print("Invalid Choice")





# 🎯 YOUR TASK
# Create:
# multiply() function
# User se:
# 2 numbers lo
# function mein multiply karo
# result print karo
# def multiply(a,b):
#     return a * b
# mul = multiply(20, 30)
# print("MULTIPLICATION: ",mul)
# def add(c, d):
#     return c + d
# ad = add(20, 30)
# print("ADDITION: ",ad)





# 🎯 NEXT TASK
# Create:
# add_task() function


# tasks = []

# def add_task(task):
#     tasks.append(task)
#     print("✅ Task Added")

# def view_tasks():

#     print("\n📋 Your Tasks:")

#     for task in tasks:
#         print("-", task)

# # Add task first
# add_task("Learn Python")
# add_task("Build AI App")

# # Then view tasks
# view_tasks()











# 🧠 THINK LIKE PROGRAMMER
# Pseudo Code First
# 1. Ask username
# 2. Ask password
# 3. Check credentials
# 4. If correct → success
# 5. Else → retry
# 6. After 3 wrong attempts → block

# user = input("Enter Your Username: ")
# password = int(input("Enter Your Password: "))
# attempt = 3

# for i in range(3):
#        print("Attempt Left: ", i)

# if user == "admin" and password == 123:
#         print("SuccessFull Login")


# else:
#     print("Invalid Username or Password") 

   



# 🎯 NEXT PROJECT
# 📋 STUDENT MANAGEMENT SYSTEM
# Ismein tum use karoge:
# ✅ lists
# ✅ functions
# ✅ loops
# ✅ if else
# ✅ menu system

# 1. Create empty list
# 2. Show menu
# 3. Take choice
# 4. Add/view/search
# 5. Loop again

# 1. Add Student
# 2. View Students
# 3. Search Student
# 4. Exit

# # 1. Create empty list
# students = []

# while True:
#     print("\n===== STUDENT MANAGEMENT SYSTEM =====")
#     print("1. Add Student")
#     print("2. View Students")
#     print("3. Search Student")
#     print("4. Exit")

#     choice = input("Choose Your Number: ")

#     if choice == "1":
#         add = input("Add the Student: ")
#         students.append(add)
#         print("Added the Student")

#     elif choice == "2":
#         print("\n View Student")
#         for index, choice in enumerate(students, start=1):
#             print(index, "-", choice)

#     elif choice == "3":
#           search = input("Enter Student Name: ")

#     if search in students:
#         print("✅ Student Found")
        

#     elif choice == "4":
#         print("GoodByeee")
#         break

#     else:
#         print("Invalid Choice")
    
    
    







# Dictionary
# students = {
#     "name": "UsmanUmer", 
#     "age": 19,
#     "city": "Lahore"
# }
# print(students["name"])
# students["city"] = "Pakistan"
# print(students)




# 🎯 TODAY PROJECT
# 👨‍🎓 STUDENT RECORD SYSTEM
# Store:
# name
# marks
# grade
# using dictionary 😎


# user = input("Enter Your Name: ")
# marks = int(input("Enter Your Marks: "))
# if marks >= 90:
#     grade = "A"
# elif marks >= 70:
#     grade = "B"
# else:
#     print("Fail")
# student = {
#     "name": user,
#     "marks": marks,
#     "grade": grade
# }
# print(student)




# MULTIPLE STUDENT ADD

# students = []
# user = input("Enter Your Name: ")
# marks = int(input("Enter Your Marks: "))


# if marks >= 90:
#     grade = "A"

# elif marks >= 70:
#     grade = "B"

# elif marks >= 40:
#     grade = "C"

# else:
#     print("FAIL")
# student = {
#   "name": user,
#   "marks": marks,
#   "grade": grade
# }
# students.append(student)

# print(students)






# students = []

# user = input("Enter Your Name: ")
# marks = int(input("Enter Your Marks: "))

# if marks >= 90:
#     grade = "A"

# elif marks >= 70:
#     grade = "B"

# elif marks >= 40:
#     grade = "C"

# else: 
#     grade = "FAIL"


# student = {
#     "name": user,
#     "marks": marks,
#     "grade": grade
# }

# students.append(student)


# for student in students:
#     print("\nName: ", student["name"])
#     print("Marks: ", student["marks"])
#     print("Grade: ", student["grade"])






# students = []

# while True:

#     user = input("Enter Your Name: ")
#     marks = int(input("Enter your Marks: "))

#     if marks >= 90:
#         grade = "A"

#     elif marks >= 70:
#         grade = "B"

#     elif marks >= 40:
#         grade = "C"

#     else:
#         grade = "FAIL"

#     student = {
#         "name": user,
#         "marks": marks,
#         "grade": grade
#     }

#     students.append(student)

#     choice = input("Add More Student YES/NO: ")

#     if choice == "no":
#         print("GOOD BYE")
#         break

# # 🔥 AFTER LOOP (IMPORTANT)

# print("\n===== ALL STUDENTS =====")
# for student in students:
#     print("\nName:", student["name"])
#     print("Marks:", student["marks"])
#     print("Grade:", student["grade"])

# # 🔍 SEARCH
# search = input("\nEnter Student Name to Search: ")

# found = False
# for student in students:
#     if student["name"] == search:
#         print("\nFOUND ✅")
#         print("Name:", student["name"])
#         print("Marks:", student["marks"])
#         print("Grade:", student["grade"])
#         found = True
#         break

# if not found:
#     print("Student Not Found ❌")

# # 🗑 DELETE
# delete = input("\nEnter Student Name to Delete: ")

# for student in students:
#     if student["name"] == delete:
#         students.remove(student)
#         print("Deleted ✅")
#         break








# 1. Add Student
# 2. View Students
# 3. Search Student
# 4. Delete Student
# 5. Exit


# # 🚀 STEP 1 — Empty Database
# students = []

# # 🚀 STEP 2 — Infinite Loop
# while True:

#     # 🚀 STEP 3 — Menu Show Karo
#     print("\n===== STUDENT SYSTEM =====")
#     print("1. Add Student")
#     print("2. View Students")
#     print("3. Search Student")
#     print("4. Delete Student")
#     print("5. Exit")

#     # 🚀 STEP 4 — Chooice Your Items
#     choice = input("Enter Choice: ")


#     # 🚀 STEP 5 — Add Student 😎
#     if choice == "1":
#         student = input("Enter Your Student: ")
#         students.append(student)
#         print("Studennt Added")

#     elif choice == "2":
#         print("\n View Students")
#         for index, choice in enumerate(students, start=1):
#             print(index, "-", choice)

#     elif choice == "3":
#         search = input("Enter Student Name to Search: ")
#         found = False
#         for student in students:
#             if student["name"] == search:
#                 print("\nFound")
#                 print("Name: ", student)
#                 found = True
#                 break

#         if not found:
#                 print("Student Not Found")

        
#     elif choice == "4":
#         delete = input("Enter Student Name to Delete: ")
#         if delete in students:
#             students.remove(delete)
#             print("Student Deleted")

#         else:
#             print("Student Not Found")

#     elif choice == "5":
#         print("Good Byee")
#         break

#     else:
#         print("Wrong Chooice")






# 🎯 TASK 1 — EVEN OR ODD CHECKER
# num = int(input("Enter Your Number: "))
# if num % 2 == 0:
#     print("Even Number: ", num)
# else:
#     print("Odd Number: ", num)



# 🎯 TASK 2 — SIMPLE LOGIN SYSTEM
# user = input("Enter Your Username: ")
# password = input("Enter Your Password: ")

# if user == "admin" and password == "1234":
#     print("Login Successful")
# else:
#     print("Invalid Credentials")


# 🎯 TASK 3 — MULTIPLICATION TABLE
# mul = int(input("Enter Your Number: "))
# for i in range(1,11):
#     print(mul, "x", i, "=", i*mul)



# 🎯 TASK 4 — STUDENT GRADE SYSTEM
# name = input("Enter Your Name: ")
# marks = int(input("Enter Your Marks: "))
# print("Name: ", name)
# print("Marks: ", marks)

# if marks >= 90:
#     print("Grade: A")
    
# elif marks >= 70:
#     print("Grade: B")

# elif marks >= 40:
#     print("Grade: C")

# else:
#     print("Fail")



# 🎯 TASK 5 — TO DO APP MINI
# students = []

# while True:
#     print("1. Add Task")
#     print("2. View Task")
#     print("3. Exit")

#     choice = input("Choice Your Items 1/3: ")

#     if choice == "1":
#         task = input("Add Your Task: ")
#         students.append(task)
#         print("Added Your Tasks")

#     elif choice == "2":
#         print("\nViews Student")
#         for index, choice in enumerate(students, start=1):
#             print(index, "-", choice)

#     elif choice == "3":
#         print("Good Byee")
#         break

#     else:
#         print("Wrong Choice")





# 🎯 TASK 6 — SEARCH SYSTEM
# items = ["Usman", "Ali", "Ahmed", "Sara", "Zainab"]
# search = input("Enter Your Search: ")
# if search in items:
#      print("Item Found: ", search)
# else:
#      print("Item Not Found: ", search)



# 🎯 TASK 7 — DELETE SYSTEM
# items = ["Usman", "Ali", "Ahmed", "Sara", "Zainab"]
# delete = input("Enter Your Delete: ")
# if delete in items:
#     items.remove(delete)
#     print("Item Deleted: ", delete)
# else:    print("Item Not Found: ", delete)




# 🎯 TASK 8 — FUNCTION PRACTICE
# def mul(a, b):
#     print(a * b)
# mul(2, 5)


# add
# def add(a, b):
#     print(a + b)
# add(10, 10)







# # PROJECT — Student Marks Checker 🎓
# name = input("Enter your Name: ")
# marks = int(input("Enter your marks: "))

# if marks == 90:
#     print("Grade A")
#     print("Marks: ", marks)
# elif marks > 100:
#     print("Invalid Marks")
# elif marks >= 70:
#     print("Grade B")
# elif marks  >= 50:
#     print("Grade C")
# else:
#     print("Fail")