# 1. Grade Checker
# Take a score as input and print the grade based on the following:
# 90+ : "A"
# 80-89 : "B"
# 70-79 : "C"
# 60-69 : "D"
# Below 60 : "F"
# here we used a basic if else statement to carry out marks and all.

# Ans-- 1

Number = int(input("Enter your marks...")) 

if Number >= 90:
    print("90+ : A")
elif Number >= 80:
    print("80+ : B")
elif Number >= 70:
    print("70+ : C")
elif Number >= 60:
    print("60+ : D")
else:
    print("Below 60: F")


# 2 Student Grades
# Create a dictionary where the keys are student names and the values are their grades. Allow the user to:
# Add a new student and grade.
# Update an existing student’s grade.
# Print all student grades.

# Used dictionary and basic operations. Using if else:
# Ans-- 2
students_dict = {"Muzim":"A"}
# # add new
studentname = input("Enter Name...")
studentgrade = input("Enter Grade...")
students_dict[studentname] = studentgrade
print(students_dict)
# add update 
students_dict["Muzim"] = 95
print(students_dict)

# 3.Write to a File
# Write a program to create a text file and write some content to it.
# Using file functions like write and open.
# Ans-- 3
file = open("sample.txt","w")
file.write("Hello Tudedude")
file.close()

# Ans-- 4
file = open("sample.txt", "r")
content = file.read()
print(content)




