# ITCS102 - Fundamentals of Computer Programming
# FINAL PROJECT: Python Fundamentals - Interactive Menu Program
# Name: Neil E. Zeta
#
# Every topic has lessons. Each lesson shows an EXPLANATION,
# an EXAMPLE code, and the OUTPUT of that example.

# ============================================================
#  DATA: lessons for every topic
#  Each lesson = [title, explanation, example code, output]
# ============================================================

print_title = 'PRINT STATEMENTS'
print_intro = 'print() shows text or values on the screen.'
print_lessons = [
    ['Basic print',
     'print() displays whatever is inside the parentheses. Text must be inside quotes.',
     'print("Hello World")\nprint("My name is Neil E. Zeta")\nprint(2024)',
     'Hello World\nMy name is Neil E. Zeta\n2024'],
    ['Printing many values',
     'Separate values with commas. Python puts a space between them.\nsep changes the separator, end changes what comes at the end.',
     'print("My age is", 17)\nprint("Python", "is", "fun")\nprint(1, 2, 3, sep="-")\nprint("Hello", end=" ")\nprint("World")',
     'My age is 17\nPython is fun\n1-2-3\nHello World'],
    ['Escape sequences',
     'Escape sequences start with a backslash.\n\\n = new line, \\t = tab space, \\\\ = backslash, \\" = quotation mark.',
     'print("Line 1\\nLine 2")\nprint("Name:\\tNeil")\nprint("A backslash: \\\\")\nprint("She said \\"Hi\\"")',
     'Line 1\nLine 2\nName:\tNeil\nA backslash: \\\nShe said "Hi"'],
    ['Printing a design',
     'You can use many print() lines to make a simple design.',
     'print("*********************")\nprint("*   BSIT - 1B       *")\nprint("*   Neil E. Zeta    *")\nprint("*********************")',
     '*********************\n*   BSIT - 1B       *\n*   Neil E. Zeta    *\n*********************'],
]

var_title = 'VARIABLES'
var_intro = 'A variable is a name that stores a value.'
var_lessons = [
    ['Data types',
     'Common data types:\nint = whole number, float = decimal number,\nstr = text, bool = True or False.\ntype() tells you the data type of a value.',
     'age = 17\ntemp = 34.5\nname = "Neil"\nis_student = True\nprint(age, type(age))\nprint(temp, type(temp))\nprint(name, type(name))\nprint(is_student, type(is_student))',
     "17 <class 'int'>\n34.5 <class 'float'>\nNeil <class 'str'>\nTrue <class 'bool'>"],
    ['Changing a variable',
     'A variable can be given a new value at any time.\nThe old value is replaced.',
     'score = 10\nprint("Score:", score)\nscore = 25\nprint("New score:", score)\nscore = score + 5\nprint("After adding 5:", score)',
     'Score: 10\nNew score: 25\nAfter adding 5: 30'],
    ['Math with variables',
     'Arithmetic operators: + add, - subtract, * multiply, / divide,\n% remainder, ** exponent, // floor division.',
     'a = 7\nb = 2\nprint("a + b =", a + b)\nprint("a - b =", a - b)\nprint("a * b =", a * b)\nprint("a / b =", a / b)\nprint("a % b =", a % b)\nprint("a ** b =", a ** b)\nprint("a // b =", a // b)',
     'a + b = 9\na - b = 5\na * b = 14\na / b = 3.5\na % b = 1\na ** b = 49\na // b = 3'],
    ['User input',
     'input() asks the user to type something. It always gives back text (str).\nUse int() or float() to change the text into a number.\n(Here we use fixed values so you can see the output.)',
     'name = "Neil"          # name = input("Your name: ")\nage = int("17")        # age = int(input("Your age: "))\nprint("Hello", name)\nprint("Next year you will be", age + 1)',
     'Hello Neil\nNext year you will be 18'],
]

cond_title = 'CONDITIONALS'
cond_intro = 'Conditionals let the program make decisions using if, elif and else.'
cond_lessons = [
    ['if / else',
     'The if block runs only when the condition is True.\nThe else block runs when it is False.\nRelational operators: ==  !=  >  <  >=  <=',
     'num = 8\nif num >= 0:\n    print("Positive or zero")\nelse:\n    print("Negative")',
     'Positive or zero'],
    ['Even or odd',
     'A number is even when the remainder after dividing by 2 is 0.',
     'num = 7\nif num % 2 == 0:\n    print(num, "is even")\nelse:\n    print(num, "is odd")',
     '7 is odd'],
    ['if / elif / else',
     'elif lets you check many conditions, one after another.\nOnly the first True block runs.',
     'age = 16\nif age <= 5:\n    print("Infant")\nelif age <= 12:\n    print("Kid")\nelif age <= 19:\n    print("Teenager")\nelse:\n    print("Adult")',
     'Teenager'],
    ['and / or / not',
     'and = both must be True. or = at least one must be True.\nnot = reverses True and False.',
     'username = "user1"\npassword = "1234"\nu = "user1"\np = "1234"\nif u == username and p == password:\n    print("Access granted")\nelse:\n    print("Access denied")\nprint(not False)',
     'Access granted\nTrue'],
]

loop_title = 'LOOP'
loop_intro = 'Loops repeat a block of code.'
loop_lessons = [
    ['for loop with range()',
     'range(1, 6) gives 1, 2, 3, 4, 5.\nThe last number is not included.',
     'for i in range(1, 6):\n    print(i, "- Hello World")',
     '1 - Hello World\n2 - Hello World\n3 - Hello World\n4 - Hello World\n5 - Hello World'],
    ['Multiplication table',
     'A for loop that prints the table of 5.',
     'n = 5\nfor i in range(1, 6):\n    print(n, "x", i, "=", n * i)',
     '5 x 1 = 5\n5 x 2 = 10\n5 x 3 = 15\n5 x 4 = 20\n5 x 5 = 25'],
    ['Nested loop (star triangle)',
     'A loop inside a loop. The inner loop prints the stars,\nthe outer loop moves to the next row.',
     'for row in range(1, 5):\n    for star in range(row):\n        print("*", end=" ")\n    print()',
     '* \n* * \n* * * \n* * * * '],
    ['while loop',
     'while repeats as long as its condition is True.\nMake sure the condition becomes False at some point.',
     'count = 3\nwhile count > 0:\n    print(count)\n    count = count - 1\nprint("Liftoff!")',
     '3\n2\n1\nLiftoff!'],
    ['break and continue',
     'break stops the loop. continue skips to the next round.',
     'for i in range(1, 8):\n    if i == 3:\n        continue\n    if i == 6:\n        break\n    print(i)',
     '1\n2\n4\n5'],
]

list_title = 'LIST'
list_intro = 'A list stores many values in one variable.'
list_lessons = [
    ['Creating and accessing a list',
     'Items are inside square brackets. The first index is 0.\nA negative index counts from the end.',
     'fruits = ["apple", "banana", "cherry", "date"]\nprint(fruits)\nprint(fruits[0])\nprint(fruits[2])\nprint(fruits[-1])\nprint(len(fruits))',
     "['apple', 'banana', 'cherry', 'date']\napple\ncherry\ndate\n4"],
    ['Adding and removing',
     'append() adds at the end, insert() adds at a position,\nremove() deletes by value, pop() deletes by position.',
     'fruits = ["apple", "banana"]\nfruits.append("mango")\nprint(fruits)\nfruits.insert(1, "grape")\nprint(fruits)\nfruits.remove("banana")\nprint(fruits)\nfruits.pop(0)\nprint(fruits)',
     "['apple', 'banana', 'mango']\n['apple', 'grape', 'banana', 'mango']\n['apple', 'grape', 'mango']\n['grape', 'mango']"],
    ['Slicing',
     'list[start:stop] gets part of a list. The stop index is not included.',
     'nums = [10, 20, 30, 40, 50, 60]\nprint(nums[0:3])\nprint(nums[2:])\nprint(nums[:4])\nprint(nums[-3:])',
     '[10, 20, 30]\n[30, 40, 50, 60]\n[10, 20, 30, 40]\n[40, 50, 60]'],
    ['Looping through a list',
     'A for loop can go through every item in a list.',
     'fruits = ["apple", "banana", "cherry"]\nfor f in fruits:\n    print("I like", f)',
     'I like apple\nI like banana\nI like cherry'],
    ['sum, max, min, sort',
     'Handy tools for lists of numbers.',
     'nums = [45, 12, 78, 3, 56]\nprint("Sorted:", sorted(nums))\nprint("Biggest:", max(nums))\nprint("Smallest:", min(nums))\nprint("Total:", sum(nums))',
     'Sorted: [3, 12, 45, 56, 78]\nBiggest: 78\nSmallest: 3\nTotal: 194'],
]

func_title = 'FUNCTIONS'
func_intro = 'A function is a reusable block of code. Use def to make one.'
func_lessons = [
    ['Simple function',
     'Define the function with def, then call it by its name with ().',
     'def say_hello():\n    print("Hello from a function!")\n\nsay_hello()\nsay_hello()',
     'Hello from a function!\nHello from a function!'],
    ['Parameters',
     'Parameters let you send values into a function.',
     'def greet(name):\n    print("Hi " + name)\n\ngreet("Neil")\ngreet("Zeta")',
     'Hi Neil\nHi Zeta'],
    ['return',
     'return sends a result back to the code that called the function.',
     'def add(a, b):\n    return a + b\n\nresult = add(4, 6)\nprint("4 + 6 =", result)\nprint("10 + 20 =", add(10, 20))',
     '4 + 6 = 10\n10 + 20 = 30'],
    ['Factorial',
     '5! = 5 x 4 x 3 x 2 x 1 = 120',
     'def my_factorial(n):\n    fact = 1\n    for x in range(n, 0, -1):\n        fact = fact * x\n    return fact\n\nprint(my_factorial(5))\nprint(my_factorial(7))',
     '120\n5040'],
    ['Box function',
     'A function that draws a box of any size.',
     'def box(size):\n    for x in range(size):\n        for y in range(size):\n            if x == 0 or x == size - 1 or y == 0 or y == size - 1:\n                print("*", end=" ")\n            else:\n                print(" ", end=" ")\n        print()\n\nbox(4)',
     '* * * * \n*     * \n*     * \n* * * * '],
]

dict_title = 'DICTIONARY'
dict_intro = 'A dictionary stores data as key : value pairs.'
dict_lessons = [
    ['Creating and accessing',
     'Use curly braces { }. Get a value by using its key.',
     'student = {"name": "Neil", "age": 17, "course": "BSIT"}\nprint(student)\nprint(student["name"])\nprint(student.get("course"))\nprint(len(student))',
     "{'name': 'Neil', 'age': 17, 'course': 'BSIT'}\nNeil\nBSIT\n3"],
    ['Adding, changing, removing',
     'Assign to a key to add or change it. pop() removes a key.',
     'student = {"name": "Neil", "age": 17}\nstudent["course"] = "BSIT"\nprint(student)\nstudent["age"] = 18\nprint(student)\nstudent.pop("course")\nprint(student)',
     "{'name': 'Neil', 'age': 17, 'course': 'BSIT'}\n{'name': 'Neil', 'age': 18, 'course': 'BSIT'}\n{'name': 'Neil', 'age': 18}"],
    ['Looping through a dictionary',
     'A for loop goes through the keys. keys() gives all the keys,\nvalues() gives all the values.',
     'grades = {"Math": 90, "English": 85, "Science": 88}\nfor subject in grades:\n    print(subject, "->", grades[subject])\nprint(list(grades.keys()))\nprint(list(grades.values()))',
     "Math -> 90\nEnglish -> 85\nScience -> 88\n['Math', 'English', 'Science']\n[90, 85, 88]"],
    ['Checking a key',
     'Use in to check if a key exists.',
     'phone = {"Neil": "0917", "Leonard": "0928"}\nif "Neil" in phone:\n    print("Found:", phone["Neil"])\nif "Silang" not in phone:\n    print("Silang is not in the dictionary")',
     'Found: 0917\nSilang is not in the dictionary'],
]

def line():
    print("=" * 60)


def pause():
    input("\nPress ENTER to continue...")


def ask_choice(prompt, low, high):
    # keeps asking until the user types a valid number
    while True:
        answer = input(prompt).strip()
        if answer == "":
            print("  [!] You did not type anything. Please try again.")
        elif not answer.isdigit():
            print("  [!] '" + answer + "' is not a number. Please type digits only.")
        elif int(answer) < low or int(answer) > high:
            print("  [!] Please choose a number from", low, "to", high)
        else:
            return int(answer)


def ask_yes_no(prompt):
    # keeps asking until the user types yes or no
    while True:
        answer = input(prompt).strip().lower()
        if answer == "yes" or answer == "y":
            return True
        elif answer == "no" or answer == "n":
            return False
        else:
            print("  [!] Please type yes or no.")


def show_lesson(lesson):
    print()
    line()
    print("LESSON:", lesson[0])
    line()
    print("EXPLANATION:")
    print(lesson[1])
    print()
    print("EXAMPLE:")
    print("-" * 60)
    number = 1
    for code_line in lesson[2].split("\n"):
        print(str(number).rjust(2), "|", code_line)
        number += 1
    print("-" * 60)
    print("OUTPUT:")
    print("-" * 60)
    print(lesson[3])
    print("-" * 60)
    pause()


def submenu(title, intro, lessons):
    while True:
        print()
        line()
        print(title)
        line()
        print(intro)
        print()
        number = 1
        for lesson in lessons:
            print(" ", number, "-", lesson[0])
            number += 1
        print("  0 - Back to Main Menu")
        line()
        choice = ask_choice("Choose a lesson (0-" + str(len(lessons)) + ") --> ", 0, len(lessons))
        if choice == 0:
            return
        show_lesson(lessons[choice - 1])


def main_menu(name):
    while True:
        print()
        line()
        print("   PYTHON FUNDAMENTALS - MAIN MENU")
        print("   Welcome,", name)
        line()
        print("  1 - PRINT STATEMENTS")
        print("  2 - VARIABLES")
        print("  3 - CONDITIONALS")
        print("  4 - LOOP")
        print("  5 - LIST")
        print("  6 - FUNCTIONS")
        print("  7 - DICTIONARY")
        print("  8 - EXIT")
        line()
        choice = ask_choice("Enter your choice (1-8) --> ", 1, 8)

        if choice == 1:
            submenu(print_title, print_intro, print_lessons)
        elif choice == 2:
            submenu(var_title, var_intro, var_lessons)
        elif choice == 3:
            submenu(cond_title, cond_intro, cond_lessons)
        elif choice == 4:
            submenu(loop_title, loop_intro, loop_lessons)
        elif choice == 5:
            submenu(list_title, list_intro, list_lessons)
        elif choice == 6:
            submenu(func_title, func_intro, func_lessons)
        elif choice == 7:
            submenu(dict_title, dict_intro, dict_lessons)
        elif choice == 8:
            print()
            print("Thank you for using the program,", name + "! Goodbye!")
            break


# ============================================================
#  START OF THE PROGRAM
# ============================================================
line()
print("   PYTHON FUNDAMENTALS - INTERACTIVE MENU PROGRAM")
print("   ITCS102 Final Project  |  Neil E. Zeta")
line()

user_name = ""
while user_name == "":
    user_name = input("Please enter your name --> ").strip()
    if user_name == "":
        print("  [!] Your name cannot be empty.")

print()
print("Hello,", user_name + "!")
start = ask_yes_no("Do you want to start the program? (yes/no) --> ")

if start == True:
    main_menu(user_name)
else:
    print()
    print("Okay,", user_name + ". The program will now end. Goodbye!")
