def my_factorial(sagot):
    fact = 1
    for x in range(sagot, 0, -1):
        fact *= x
    return fact

def greet_me(name):
    bati = "hi" + name
    print(bati)

def box(num):
    for x in range(num+1):
        for y in range(num+1):
            if x == 0 or x == num or y == 0 or y == num:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

print("output", my_factorial(13))
print("output", my_factorial(7))
print("output", my_factorial(8))
print("output", my_factorial(5))
print("output", my_factorial(21))

greet_me("Zeta")
greet_me("Leonard")
greet_me("Silang")
greet_me("Garcia")

box(5)
box(10)
