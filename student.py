def student(name, usn, college, city, email, age):
    return name, usn, college, city, email, age

name = input("Enter name: ")
usn = input("Enter USN: ")
college = input("Enter college: ")
city = input("Enter city: ")
email = input("Enter email: ")
age = input("Enter age: ")

print("Student Details:")
print(student(name, usn, college, city, email, age))