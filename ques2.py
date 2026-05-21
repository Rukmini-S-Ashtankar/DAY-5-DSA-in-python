# Write a program to accept student name and marks from the keyboard and create a dictionary.
# Also display student marks by taking student name

n =int(input("Enter the number of students: "))            #2
d={}
for i in range(n):
    name=input("Enter Student Name: ")
    marks=input("Enter Student's marks: ")
    d[name]=marks    # add key:value
while True:
    name=input("Enter Student name to get marks: ")
    marks=d.get(name,-1)
    if marks == -1:
        print("Student Not Found")
    else:
        print("The Marks of" ,name, "are" ,marks)
    option=input("Do you want to find another student marks [Yes][No]")
    if option=="No":
        break
print("Thanks for using our application")