from Activity23 import my_factorial
from Activity23 import greet_me
from Activity23 import box

while True:
    print("SELECT AN OPTION")
    print("1 - Factorial")
    print("2 - Greet me")
    print("3 - Box")
    print("4 - exit")
    choose = int(input("Please type of your choice -->"))

    if choose == 1:
        print("FACTORIAL")
        num = int(input("Enter any number"))
        print(my_factorial(num))
        continue

    elif choose == 2:
        print("GREETINGS")
        name = input("Enter any name -->")
        greet_me(name)
        continue

    elif choose == 3:
        print("BOX")
        num = int(input("Enter box size -->"))
        box(num)
        continue

    elif choose == 4:
        print("EXITING")
        break

    else:
        print("Invalid input")
        continue
