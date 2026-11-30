from getpass import getpass
isLogin = False
loginAttempts = 0

user_name = "zetaneil"
password = "1234"

while isLogin == False:
    user_name = input("Enter your username: ")
    password = getpass("Enter your password: ")

    if user_name == user_name and password == password:
        print("Login successful!")
        print("Total login attempts:", loginAttempts)

    else:
        print("Incorrect Username and Password")
        loginAttempts += 1
