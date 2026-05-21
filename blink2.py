# # Dictionary Comprehension:

# squares={x:x*x for x in range(1,6)}
# print(squares)                                      #O/p - {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# # double ={x:2*x for x in range(1,6)}
# # print(doubles)

# # ===================================================
# a,b,c = [float(x) for x in input("Enter 3 float numbers: ").split(',')]
# print("The Sum is:", a+b+c)     

#   # O/p - Enter 3 float numbers: 2.5,3.5,4.5
#   # The Sum is: 10.5

# =========================================
# # using else block
# mycart = [10, 20, 800, 60, 70]
# for item in mycart:
#     if item>400:
#         print("This is not in my budget")
#         continue
#     print(item)
# else:
#     print("You have purchased everything") 

#==============================================
# username = "admin"
# password = "admin"

# Enter username
# Enter password

while True:
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == "admin" and password == "admin":
       print("Logged in successfully!")
       break
    else:
        print("Invalid")
  
  # Output:
# #PS C:\NEW5> python blink2.py
# Enter username: admin
# Enter password: admin
# Logged in successfully!
# PS C:\NEW5> python blink2.py
# Enter username: mini
# Enter password: admiin
# Invalid
# Enter username: 








