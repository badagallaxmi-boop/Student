def student(name, usn, college, city, email):
    return name, usn, college, city, email

name = input("Enter name: ")
usn = input("Enter USN: ")
college = input("Enter college: ")
city = input("Enter city: ")
email = input("Enter email: ")

print("Student Details:")
print(student(name, usn, college, city, email))