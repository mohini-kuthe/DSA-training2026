correct_username = "admin"
correct_password = "admin"

username = ""
password = ""

while username != correct_username or password != correct_password:
    username = input("Enter username: ")
    password = input("Enter password: ")

print("Login successful")