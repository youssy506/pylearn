from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 001
lesson(
    1,
    summary="""
        The video installs the Python interpreter (ticking "Add python.exe to PATH" on Windows),
        installs an IDE (PyCharm Community, or VS Code with the Python extension), creates a
        project with a main.py file, prints "I like pizza" and a second line with print(), and
        introduces comments written with #.
    """,
    objectives=[
        "Explain what the Python interpreter and an IDE each do",
        "Create a .py file and run it",
        "Use print() to display text, one call per line of output",
        "Write comments with # and know the interpreter ignores them",
    ],
    why="""
        A computer only runs machine code. The **interpreter** reads your Python source and
        executes it for you; the **IDE** is just a comfortable place to write and run that source.
        `print()` is the first way your program can *show* you what it is doing, which is why
        you will use it constantly to check your understanding.
    """,
    concepts=[
        C("Interpreter", "The program (python.exe) that reads your .py file and executes it line by line, top to bottom."),
        C("IDE", "Integrated Development Environment: an editor with a Run button, error highlighting and a console (PyCharm, VS Code)."),
        C("print()", "A built-in function that writes text to the console. Each call ends with a new line by default."),
        C("String", "Text between quotes: \"I like pizza\" or 'I like pizza'. Without quotes, Python thinks the word is a name of something."),
        C("Comment", "Everything after # on a line. Notes for humans; the interpreter skips them."),
    ],
    examples=[
        X("Your first program", '''
            # This is my first Python program
            print("I like pizza")
            print("It's really good")
        ''', "Two print() calls produce two lines. The comment line produces nothing."),
        X("Comments can sit at the end of a line", '''
            print("Hello")  # this note is ignored
            # print("This line is switched off")
            print("Bye")
        ''', "Putting # in front of code is a quick way to *disable* it while experimenting."),
    ],
    syntax=[
        S('print("text")', "Display text and move to a new line"),
        S("# note", "A comment; ignored by Python"),
        S('"double" or \'single\'', "Both kinds of quotes make a string"),
    ],
    mistakes=[
        M("Forgetting the quotes around text.", "Text must be inside quotes, otherwise Python looks for a variable with that name.",
          'print(I like pizza)   # SyntaxError'),
        M("Mismatched quotes.", "Start and end the string with the same kind of quote.", "print(\"I like pizza')"),
        M("Not ticking 'Add python.exe to PATH' on Windows.", "Re-run the installer and choose Modify, or use the `py` launcher in the terminal."),
        M("Capital P: Print(...)", "Python is case-sensitive. The function is print, all lowercase.", 'Print("hi")   # NameError'),
    ],
    guided=[
        G("Complete the program so it prints two lines: `Python is fun` and `I am learning`.",
          'print(___)\nprint(___)', 'print("Python is fun")\nprint("I am learning")',
          "Each line needs its own print() and the text must be in quotes."),
    ],
    check=[
        Q("predict", "What does this print?", "A\nC\n(the commented line is skipped)", 'print("A")\n# print("B")\nprint("C")'),
        Q("concept", "Why do we need an interpreter at all?", "The CPU only understands machine code. The interpreter reads Python source and carries out each instruction."),
        Q("debug", "Why does this fail and how do you fix it?", "Python is case-sensitive: use print, not Print.", 'Print("Hello")'),
    ],
    takeaways=[
        "The interpreter runs your code; the IDE is where you write it.",
        "print() shows output; each call prints on its own line.",
        "Text must be in matching quotes.",
        "# starts a comment that Python ignores.",
    ],
    cards=[
        Card("concept", "What is the difference between the Python interpreter and an IDE?",
             "The interpreter actually executes Python code. The IDE is an editor that helps you write and run it (it calls the interpreter for you)."),
        Card("predict", "What is printed?", "Pizza\nTacos", 'print("Pizza")\n# print("Burgers")\nprint("Tacos")'),
        Card("debug", "Find and fix the bug.", 'Missing quotes: print("Hello world")', "print(Hello world)"),
        Card("syntax", "How do you write a comment in Python?", "Start it with #. Everything after # on that line is ignored."),
        Card("explain", "Why might you 'comment out' a line of code instead of deleting it?",
             "To switch it off temporarily while testing, so you can easily turn it back on."),
        Card("apply", "You want to print the sentence: It's raining. Which quotes should surround it and why?",
             "Use double quotes: \"It's raining\". The apostrophe is a single quote, so single quotes would end the string early."),
    ],
    exercises=[
        E("beginner", "Three-line introduction",
          objective="Use several print() calls to produce exact output.",
          prompt="""
              Print exactly these three lines:

                  I like pizza
                  It's really good
                  This is my first Python program
          """,
          example_in="(no input)", example_out="I like pizza\nIt's really good\nThis is my first Python program",
          starter='# Write three print() calls below\n',
          hints=["You need one print() per line.",
                 "The second line contains an apostrophe, so wrap it in double quotes.",
                 'print("It\'s really good")'],
          tests=[T(expect=["I like pizza\n", "It's really good\n", "This is my first Python program\n"])],
          solution='print("I like pizza")\nprint("It\'s really good")\nprint("This is my first Python program")',
          explain="Each print() call writes its text followed by a newline, so three calls give three lines. Double quotes let the apostrophe in It's be part of the text."),
        E("intermediate", "Fix the broken program",
          objective="Read error messages and repair simple syntax mistakes.",
          prompt="""
              The starter code has two bugs. Fix them so the program prints:

                  Hello
                  Goodbye
          """,
          example_in="(no input)", example_out="Hello\nGoodbye",
          starter='Print("Hello")\n# print("Ignore me")\nprint(Goodbye)\n',
          hints=["Run it and read the first error. Which name does Python not recognise?",
                 "Python is case-sensitive, and text needs quotes.",
                 "Print -> print, and Goodbye needs quotes. The commented line is NOT a bug: leave it as a comment."],
          tests=[T(expect=["Hello\n", "Goodbye"], absent=["Ignore me"])],
          solution='print("Hello")\n# print("Ignore me")\nprint("Goodbye")',
          explain="`Print` is not a known name (NameError) and `Goodbye` without quotes is treated as a variable. The commented line is intentionally left as a comment, so it must not print."),
        E("problem", "Receipt banner",
          objective="Plan output line by line, including blank lines.",
          prompt="""
              Print this receipt header exactly (the 3rd line is empty):

                  ==========
                  PIZZA SHOP

                  Thank you!
                  ==========

              Hint: print() with nothing inside prints an empty line.
          """,
          example_in="(no input)", example_out="==========\nPIZZA SHOP\n\nThank you!\n==========",
          starter="",
          hints=["Count the lines: there are five, one of them empty.",
                 "An empty print() prints just a newline.",
                 'print("==========")\nprint("PIZZA SHOP")\nprint()\n...'],
          tests=[T(expect=["==========\nPIZZA SHOP\n\nThank you!\n==========\n"])],
          solution='print("==========")\nprint("PIZZA SHOP")\nprint()\nprint("Thank you!")\nprint("==========")',
          explain="Breaking the target output into lines first, then writing one print() per line, is how you plan any output. print() with no arguments outputs only the newline."),
        E("challenge", "Quotes inside quotes",
          objective="Choose quote styles so text containing quotes still works.",
          prompt="""
              Print these two lines exactly:

                  She said "hi"
                  It's Bro's code

              The first contains double quotes; the second contains apostrophes.
          """,
          example_in="(no input)", example_out='She said "hi"\nIt\'s Bro\'s code',
          starter="",
          hints=["A string can contain the *other* kind of quote freely.",
                 "Wrap the first line in single quotes, the second in double quotes.",
                 "print('She said \"hi\"')"],
          tests=[T(expect=['She said "hi"\n', "It's Bro's code"])],
          solution="print('She said \"hi\"')\nprint(\"It's Bro's code\")",
          explain="Python ends a string at the next matching quote. Using the opposite quote style for the outside lets the inner quotes be ordinary characters."),
    ],
)

# ---------------------------------------------------------------- 002
lesson(
    2,
    summary="""
        Variables as containers for values, and the four beginner data types: strings, integers,
        floats and booleans. The video builds f-strings like f"Hello {first_name}", prints ages,
        quantities, prices, GPA and distances, and previews using a boolean in an if/else.
    """,
    objectives=[
        "Create variables with the assignment operator =",
        "Recognise str, int, float and bool values",
        "Insert variables into text with f-strings",
        "Use a boolean variable to choose between two messages",
    ],
    why="""
        Programs need to remember things: a name typed by a user, a running total, whether a user
        is logged in. A variable gives a value a name so you can reuse it. Data types matter because
        they decide what you can do: you can do arithmetic with 25 but not with "25".
    """,
    concepts=[
        C("Variable", "A name that refers to a value. `age = 25` makes the name age refer to 25. The variable then behaves like the value."),
        C("Assignment (=)", "Stores the value on the right in the name on the left. It is not 'equals' in the maths sense."),
        C("str", "A string: a series of characters in quotes. \"25\" is text, not a number."),
        C("int / float", "int = whole number (3, -7). float = number with a decimal portion (10.99, 3.2)."),
        C("bool", "Exactly True or False (capital T/F). Mostly used inside programs to make decisions."),
        C("f-string", "f\"...\" lets you put {expressions} inside text. f\"Hello {name}\" inserts the value of name."),
    ],
    examples=[
        X("The four basic types", '''
            first_name = "Bro"        # str
            age = 25                  # int
            price = 10.99             # float
            is_student = True         # bool

            print(f"Hello {first_name}")
            print(f"You are {age} years old")
            print(f"The price is ${price}")
            print(f"Are you a student?: {is_student}")
        ''', "Each {…} inside the f-string is replaced by the variable's value."),
        X("A boolean choosing a message", '''
            is_online = True
            if is_online:
                print("You are online")
            else:
                print("You are offline")
        ''', "You don't need `== True`; the boolean itself is the condition. Change it to False and run again."),
        X("Quotes change the meaning", '''
            food = "pizza"
            print(food)          # the value
            print("food")        # the literal word
        ''', "Without quotes, food is a variable name. With quotes it is just the text 'food'."),
    ],
    syntax=[
        S("name = value", "Assign a value to a variable"),
        S('f"Hi {name}"', "f-string: insert a value into text"),
        S("True / False", "The two boolean values (capitalised)"),
        S("if flag:\\n    ...\\nelse:\\n    ...", "Choose code based on a boolean"),
    ],
    mistakes=[
        M("Putting the variable name in quotes when printing.", "print(first_name), not print(\"first_name\").",
          'name = "Ada"\nprint("name")   # prints: name'),
        M("Forgetting the f in an f-string.", "Without f, the braces are printed literally.", 'print("Hello {name}")  # Hello {name}'),
        M("Writing true/false in lowercase.", "Booleans are True and False.", "is_student = true   # NameError"),
        M("Storing a number in quotes, then doing maths with it.", "age = 25, not age = \"25\". Quoted digits are text."),
    ],
    guided=[
        G("Fill in the blanks so the program prints `Ada is 36 years old`.",
          'name = ___\nage = ___\nprint(f"{___} is {___} years old")',
          'name = "Ada"\nage = 36\nprint(f"{name} is {age} years old")',
          "Strings need quotes; integers don't. Inside the f-string, put the variable names in braces."),
    ],
    check=[
        Q("predict", "What is printed?", "Hi Sam, you have 3 items", 'name = "Sam"\nitems = 3\nprint(f"Hi {name}, you have {items} items")'),
        Q("concept", "Which data type is each value? 7, \"7\", 7.0, True", "int, str, float, bool"),
        Q("predict", "What is printed?", "Hello {name}  — no f, so no substitution", 'name = "Bo"\nprint("Hello {name}")'),
    ],
    takeaways=[
        "A variable is a named container for a value; = assigns.",
        "Four starter types: str (text), int (whole), float (decimal), bool (True/False).",
        "f-strings insert values: f\"…{variable}…\".",
        "Booleans can be used directly as if-conditions.",
    ],
    cards=[
        Card("concept", "What does `=` do in Python?", "It assigns: stores the value on the right under the name on the left. (Comparison is ==.)"),
        Card("predict", "What is printed?", "Total: 3", 'quantity = 3\nprint(f"Total: {quantity}")'),
        Card("debug", "Why does this print the braces literally?", "The f prefix is missing. Use f\"Hello {name}\".", 'name = "Ada"\nprint("Hello {name}")'),
        Card("concept", "What data type is \"25\" and why does it matter?", "str (text). You can't do arithmetic with it until you convert it with int()."),
        Card("apply", "Pick a type for: a price, a number of students, whether a store is open, a username.",
             "float, int, bool, str"),
        Card("explain", "Why can you write `if is_online:` instead of `if is_online == True:`?",
             "An if needs something that is True or False. A bool variable already is one, so comparing it to True adds nothing."),
    ],
    exercises=[
        E("beginner", "Profile card",
          objective="Create variables of each type and print them with an f-string.",
          prompt="""
              Create these variables: name = "Ada", age = 36, gpa = 3.9, is_student = False.
              Then print exactly:

                  Ada is 36 years old
                  GPA: 3.9
                  Student: False
          """,
          example_in="(no input)", example_out="Ada is 36 years old\nGPA: 3.9\nStudent: False",
          starter='name = "Ada"\n# create age, gpa and is_student\n\n# print the three lines with f-strings\n',
          hints=["Numbers and booleans are written without quotes.",
                 'Use f-strings: f"{name} is {age} years old"',
                 'print(f"GPA: {gpa}")'],
          tests=[T(expect=["Ada is 36 years old", "GPA: 3.9", "Student: False"],
                   check="type(age) is int and type(gpa) is float and type(is_student) is bool")],
          solution='name = "Ada"\nage = 36\ngpa = 3.9\nis_student = False\nprint(f"{name} is {age} years old")\nprint(f"GPA: {gpa}")\nprint(f"Student: {is_student}")',
          explain="The test also checks the *types*, so age must be an int (no quotes), gpa a float and is_student a bool."),
        E("intermediate", "Order summary",
          objective="Combine several variables in one f-string.",
          prompt="""
              Given item = "pizza", quantity = 3 and price = 4.5, create a variable
              total = price * quantity and print:

                  You ordered 3 pizza(s)
                  Total: $13.5
          """,
          example_in="(no input)", example_out="You ordered 3 pizza(s)\nTotal: $13.5",
          starter='item = "pizza"\nquantity = 3\nprice = 4.5\n',
          hints=["Arithmetic works on variables just like on numbers.",
                 "total = price * quantity",
                 'print(f"You ordered {quantity} {item}(s)")'],
          tests=[T(expect=["You ordered 3 pizza(s)", "Total: $13.5"], check="total == 13.5")],
          solution='item = "pizza"\nquantity = 3\nprice = 4.5\ntotal = price * quantity\nprint(f"You ordered {quantity} {item}(s)")\nprint(f"Total: ${total}")',
          explain="Variables behave like the values they hold, so price * quantity is 4.5 * 3 = 13.5. In the f-string, the $ is ordinary text placed before the {total} placeholder."),
        E("problem", "Online status",
          objective="Use a boolean to choose output.",
          prompt="""
              Create is_online = False and is_admin = True. Print `You are online` or
              `You are offline` depending on is_online, then on a new line print
              `Admin access` if is_admin is True, otherwise `Standard access`.
          """,
          example_in="(no input)", example_out="You are offline\nAdmin access",
          starter='is_online = False\nis_admin = True\n',
          hints=["You need two separate if/else blocks.",
                 "A boolean can be the whole condition: if is_online:",
                 "Remember the colon and indentation."],
          tests=[T(expect=["You are offline", "Admin access"], absent=["You are online", "Standard"])],
          solution='is_online = False\nis_admin = True\nif is_online:\n    print("You are online")\nelse:\n    print("You are offline")\nif is_admin:\n    print("Admin access")\nelse:\n    print("Standard access")',
          explain="Each if/else checks its own boolean independently. Because is_online is False the else branch runs; because is_admin is True the if branch runs."),
        E("challenge", "Swap two variables",
          objective="Reason about what a variable holds after each assignment.",
          prompt="""
              Start with a = "left" and b = "right". Swap their values so that a holds "right"
              and b holds "left", then print `a=right b=left`.
              Don't just retype the strings: your swap must work for ANY two values.
          """,
          example_in="(no input)", example_out="a=right b=left",
          starter='a = "left"\nb = "right"\n# swap here\n\nprint(f"a={a} b={b}")\n',
          hints=["If you write a = b first, the original value of a is lost. Why?",
                 "Save one value in a temporary variable before overwriting it.",
                 "temp = a\na = b\nb = temp   (Python also allows a, b = b, a)"],
          tests=[T(expect=["a=right b=left"])],
          solution='a = "left"\nb = "right"\ntemp = a\na = b\nb = temp\nprint(f"a={a} b={b}")',
          explain="Assignment overwrites. Keeping the old value of a in temp lets you restore it into b after a has been replaced. Python's a, b = b, a does the same in one line."),
    ],
)

# ---------------------------------------------------------------- 003
lesson(
    3,
    summary="""
        Type casting: converting a value from one data type to another. The video uses type() to
        inspect values, explicitly converts with float(), int(), str() and bool() (showing that
        int() drops the decimal part and that bool() is False only for 0 and empty strings), and
        shows implicit casting when an int is divided by a float.
    """,
    objectives=[
        "Inspect a value's type with type()",
        "Convert explicitly with int(), float(), str(), bool()",
        "Predict bool() results for numbers and strings",
        "Recognise implicit conversion in arithmetic",
    ],
    why="""
        Data often arrives in the wrong type. input() always gives you text, files give you text,
        but you need numbers to calculate. Casting is how you translate between types on purpose.
    """,
    concepts=[
        C("type()", "Returns the data type of a value: type(25) is int. Wrap it in print() to see it."),
        C("Explicit casting", "You convert on purpose: int(\"21\") -> 21, float(21) -> 21.0, str(True) -> \"True\"."),
        C("int() truncates", "int(1.9) is 1. It chops off the decimal part; it does not round."),
        C("Truthiness", "bool(x) is False for 0, 0.0 and the empty string \"\". Everything else in this lesson (even \" \" or -1) is True."),
        C("Implicit casting", "Python converts automatically in some operations: 2 / 2.0 gives the float 1.0."),
    ],
    examples=[
        X("Inspecting and converting", '''
            name = "Bro"
            age = 21
            gpa = 1.9
            student = True

            print(type(name), type(age), type(gpa), type(student))

            age = float(age)
            gpa = int(gpa)
            student = str(student)
            print(age, gpa, student, type(student))
        ''', "float(21) is 21.0; int(1.9) is 1 (truncated); str(True) is the text 'True'."),
        X("What is truthy?", '''
            print(bool(0), bool(42), bool(-1))
            print(bool(""), bool(" "), bool("Bro"))
        ''', "Only zero and the empty string are False. A single space is still a character, so it's True."),
        X("Implicit conversion", '''
            x = 2
            y = 2.0
            x = x / y
            print(x, type(x))
        ''', "Dividing an int by a float gives a float, so x becomes 1.0."),
    ],
    syntax=[
        S("type(value)", "Get the data type"),
        S("int(x)  float(x)  str(x)  bool(x)", "Explicit conversions"),
        S("x = int(x)", "Convert and reassign the variable"),
    ],
    mistakes=[
        M("Expecting int() to round.", "int(3.99) is 3. Use round(3.99) if you want 4."),
        M("Converting but not storing the result.", "int(age) returns a new value; write age = int(age).", 'age = "21"\nint(age)\nprint(age + 1)   # still TypeError'),
        M("int(\"3.5\") crashes.", "int() can't parse a decimal string. Use float(\"3.5\") first (or int(float(\"3.5\")))."),
        M("Thinking bool(\"False\") is False.", "It's True — any non-empty string is truthy, even the text \"False\"."),
    ],
    accuracy=[
        "Precisely, int() truncates *toward zero*: int(-1.9) is -1, not -2. For positive numbers that matches the video's 'drops the decimal'.",
    ],
    guided=[
        G("Convert the text \"19.99\" to a number and add 0.01 so it prints 20.0.",
          'price = "19.99"\nprice = ___(price)\nprint(price + ___)',
          'price = "19.99"\nprice = float(price)\nprint(price + 0.01)',
          "It contains a decimal point, so it must become a float."),
    ],
    check=[
        Q("predict", "What is printed?", "1 False True", 'print(int(1.99), bool(0), bool("0"))'),
        Q("concept", "Why is bool(\"0\") True?", "\"0\" is a non-empty string (one character). Only the empty string is falsy."),
        Q("predict", "What type is z?", "float — dividing with / always produces a float in Python 3.", "z = 10 / 5"),
    ],
    takeaways=[
        "type() tells you what you're working with.",
        "int(), float(), str(), bool() convert explicitly; remember to reassign.",
        "int() truncates decimals; it never rounds.",
        "0, 0.0 and \"\" are falsy; nearly everything else is truthy.",
    ],
    cards=[
        Card("predict", "What is printed?", "3", "print(int(3.99))"),
        Card("predict", "What is printed?", "True\nFalse", 'print(bool(" "))\nprint(bool(""))'),
        Card("debug", "Why does this still crash, and how do you fix it?", "int(age) result was thrown away. Write age = int(age).", 'age = "21"\nint(age)\nprint(age + 1)'),
        Card("concept", "Explicit vs implicit type casting?", "Explicit: you call int()/float()/str()/bool(). Implicit: Python converts for you, e.g. 2 / 2.0 -> 1.0."),
        Card("apply", "A user typed their name; how can bool() tell you if they typed anything?", "bool(name) is False only for the empty string, so `if bool(name):` (or just `if name:`) means they typed something."),
        Card("explain", "Why might you cast a float to an int?", "To drop the decimal portion, e.g. to get whole units — knowing it truncates rather than rounds."),
    ],
    exercises=[
        E("beginner", "Birthday maths",
          objective="Convert text to a number before arithmetic.",
          prompt="""
              age_text = "21" holds an age as text. Convert it to an int, add 1, and print:

                  Next year you will be 22
          """,
          example_in="(no input)", example_out="Next year you will be 22",
          starter='age_text = "21"\n',
          hints=["Strings can't be added to numbers.", "age = int(age_text)", 'print(f"Next year you will be {age + 1}")'],
          tests=[T(expect=["Next year you will be 22"])],
          solution='age_text = "21"\nage = int(age_text)\nprint(f"Next year you will be {age + 1}")',
          explain="int() turns the text \"21\" into the number 21 so + means addition instead of failing."),
        E("intermediate", "Join or add?",
          objective="See how the type decides what + does.",
          prompt="""
              Given a = "12" and b = "30", print two lines:
              first the two strings joined together, then their numeric sum.

                  1230
                  42
          """,
          example_in="(no input)", example_out="1230\n42",
          starter='a = "12"\nb = "30"\n',
          hints=["With strings, + joins (concatenates).", "Convert both to int for the sum.", "print(int(a) + int(b))"],
          tests=[T(expect=["1230\n", "42"])],
          solution='a = "12"\nb = "30"\nprint(a + b)\nprint(int(a) + int(b))',
          explain="The same + operator concatenates strings but adds numbers — the data type decides the behaviour."),
        E("problem", "Truthiness table",
          objective="Predict and verify bool() conversions.",
          prompt="""
              Print bool() of each value on its own line, in this order:
              0, 7, -3, "", " ", "False"
              Predict each answer *before* running!
          """,
          example_in="(no input)", example_out="False\nTrue\nTrue\nFalse\nTrue\nTrue",
          starter="",
          hints=["Zero is the only falsy number here.", "Only the empty string is a falsy string.", "print(bool(0)) ... and so on"],
          tests=[T(expect=["False\nTrue\nTrue\nFalse\nTrue\nTrue"])],
          solution='print(bool(0))\nprint(bool(7))\nprint(bool(-3))\nprint(bool(""))\nprint(bool(" "))\nprint(bool("False"))',
          explain="Numbers are falsy only when zero; strings only when empty. \"False\" is five characters, so it's truthy."),
        E("challenge", "Round vs truncate",
          objective="Distinguish int() from round() on positive and negative numbers.",
          prompt="""
              For x = 2.7 and y = -2.7 print int(x), round(x), int(y), round(y),
              each on its own line. Then explain to yourself why int(y) is -2 and not -3.
          """,
          example_in="(no input)", example_out="2\n3\n-2\n-3",
          starter="x = 2.7\ny = -2.7\n",
          hints=["round() goes to the nearest whole number.", "int() chops toward zero.", "print(int(x))\nprint(round(x)) ..."],
          tests=[T(expect=["2\n3\n-2\n-3"])],
          solution="x = 2.7\ny = -2.7\nprint(int(x))\nprint(round(x))\nprint(int(y))\nprint(round(y))",
          explain="int() truncates toward zero (-2.7 -> -2) while round() picks the nearest integer (-2.7 -> -3). They only agree when the decimal part is small."),
    ],
)

# ---------------------------------------------------------------- 004
lesson(
    4,
    summary="""
        Accepting user input with input(prompt), storing it in a variable, and the key rule that
        input() always returns a string — so age + 1 raises a TypeError until you cast with int()
        or float(), ideally in one line: int(input(...)). Exercises: Mad Libs, rectangle area and
        volume, and a shopping cart total rounded with round(total, 2).
    """,
    objectives=[
        "Read text from the keyboard with input()",
        "Cast input to int or float in one line",
        "Build small programs that combine input, arithmetic and f-strings",
        "Round a result with round(value, digits)",
    ],
    why="""
        Input makes programs interactive: the same code works for any user's numbers. Because the
        keyboard only produces characters, Python hands you a string — converting it is your job.
    """,
    concepts=[
        C("input(prompt)", "Shows the prompt, waits for the user to type and press Enter, then returns what they typed as a str."),
        C("Always a string", "Even if the user types 21, input() returns \"21\". Arithmetic needs int(...) or float(...)."),
        C("Casting inline", "age = int(input(\"Enter your age: \")) converts immediately, in one line."),
        C("round(x, n)", "Rounds x to n decimal places: round(44.910000001, 2) -> 44.91."),
    ],
    examples=[
        X("Greeting the user", '''
            name = input("Enter your name: ")
            age = int(input("Enter your age: "))
            age = age + 1
            print(f"Hello {name}!")
            print(f"Next year you will be {age}")
        ''', "Without int(), age + 1 would raise: TypeError: can only concatenate str (not \"int\") to str.", stdin=["Bro", "21"]),
        X("Rectangle area", '''
            length = float(input("Enter the length: "))
            width = float(input("Enter the width: "))
            area = length * width
            print(f"The area is: {area}cm²")
        ''', "float() lets the user type decimals like 2.5.", stdin=["9", "15"]),
        X("Shopping cart", '''
            item = input("What item would you like to buy?: ")
            price = float(input("What is the price?: "))
            quantity = int(input("How many would you like?: "))
            total = price * quantity
            print(f"You have bought {quantity} x {item}/s")
            print(f"Your total is: ${round(total, 2)}")
        ''', "4.99 * 9 is 44.910000000000004 in floating point; round(total, 2) tidies it to 44.91.", stdin=["pizza", "4.99", "9"]),
    ],
    syntax=[
        S('x = input("Prompt: ")', "Read a line of text"),
        S('n = int(input("…"))', "Read and convert to int"),
        S('f = float(input("…"))', "Read and convert to float"),
        S("round(value, 2)", "Round to 2 decimal places"),
    ],
    mistakes=[
        M("Doing maths on raw input.", "Cast first: int(input(...)) or float(input(...)).", 'age = input("Age: ")\nprint(age + 1)   # TypeError'),
        M("Using int() for prices.", "Prices have decimals; int(\"4.99\") raises ValueError. Use float()."),
        M("Concatenating instead of adding.", "\"9\" + \"15\" is \"915\". Convert to numbers to add."),
        M("Forgetting a space at the end of the prompt.", "input(\"Name: \") looks better than input(\"Name:\") because the cursor isn't glued to the colon."),
    ],
    accuracy=[
        "Floats are stored in binary, so 4.99 * 9 prints as 44.910000000000004. That's normal, not a bug; round() or a format specifier (lesson 15) controls display.",
    ],
    guided=[
        G("Ask for a width and height (decimals allowed) and print the area.",
          'width = ___(input("Width: "))\nheight = ___(input("Height: "))\nprint(f"Area: {___}")',
          'width = float(input("Width: "))\nheight = float(input("Height: "))\nprint(f"Area: {width * height}")',
          "Use float because decimals are allowed. You can put an expression inside {}.", stdin=["2.5", "4"]),
    ],
    check=[
        Q("predict", "The user types 5. What is printed?", "55 — x is the string \"5\", and \"5\" * 2 repeats it.", 'x = input("Number: ")\nprint(x * 2)'),
        Q("concept", "Why does input() return a string even when the user types digits?", "The keyboard produces characters. input() can't know what you intend, so it hands you raw text to convert."),
        Q("debug", "This crashes when the user types 4.5. Why?", "int() can't parse \"4.5\". Use float().", 'price = int(input("Price: "))'),
    ],
    takeaways=[
        "input() pauses, then returns a str.",
        "Convert immediately: int(input(...)) / float(input(...)).",
        "Use float for prices/measurements, int for counts.",
        "round(x, n) cleans up floating-point noise for display.",
    ],
    cards=[
        Card("concept", "What data type does input() return?", "Always str, even if the user typed digits."),
        Card("predict", "The user types 3. What is printed?", "333", 'n = input("n: ")\nprint(n * 3)'),
        Card("debug", "Fix: this raises TypeError.", 'age = int(input("Age: "))  — cast before adding.', 'age = input("Age: ")\nage = age + 1'),
        Card("syntax", "Read a price from the user as a number in one line.", 'price = float(input("Price: "))'),
        Card("apply", "Quantity of items vs weight in kg: which cast for each?", "int for a quantity (whole items), float for weight (can have decimals)."),
        Card("predict", "What is printed?", "44.91", "print(round(4.99 * 9, 2))"),
    ],
    exercises=[
        E("beginner", "Hello, next year",
          objective="Read text and a number, then use both.",
          prompt="""
              Ask for a name and an age. Print `Hello <name>!` and then
              `Next year you will be <age + 1>`.
          """,
          example_in="Bro\n21", example_out="Hello Bro!\nNext year you will be 22",
          starter='name = input("Enter your name: ")\n',
          hints=["The age must be converted before adding 1.", 'age = int(input("Enter your age: "))', 'print(f"Next year you will be {age + 1}")'],
          tests=[T(stdin=["Bro", "21"], expect=["Hello Bro!", "Next year you will be 22"]),
                 T(stdin=["Ada", "35"], expect=["Hello Ada!", "Next year you will be 36"])],
          solution='name = input("Enter your name: ")\nage = int(input("Enter your age: "))\nprint(f"Hello {name}!")\nprint(f"Next year you will be {age + 1}")',
          explain="input() gives two strings; only the age needs int() because only it is used in arithmetic."),
        E("intermediate", "Area and volume",
          objective="Cast several inputs to float and compute derived values.",
          prompt="""
              Ask for length, width and height (decimals allowed). Print:

                  Area: <length*width>
                  Volume: <length*width*height>
          """,
          example_in="9\n15\n7", example_out="Area: 135.0\nVolume: 945.0",
          starter="",
          hints=["Three float(input(...)) lines.", "Volume reuses length * width.", 'print(f"Area: {area}")'],
          tests=[T(stdin=["9", "15", "7"], expect=["Area: 135.0", "Volume: 945.0"]),
                 T(stdin=["2.5", "4", "2"], expect=["Area: 10.0", "Volume: 20.0"])],
          solution='length = float(input("Length: "))\nwidth = float(input("Width: "))\nheight = float(input("Height: "))\narea = length * width\nvolume = area * height\nprint(f"Area: {area}")\nprint(f"Volume: {volume}")',
          explain="Because the inputs are floats the results print with .0. Computing area once and reusing it for volume avoids repeating work."),
        E("problem", "Shopping cart total",
          objective="Design a small program from a description.",
          prompt="""
              Ask for an item, its price and the quantity. Print:

                  You bought <quantity> x <item>
                  Total: $<total rounded to 2 decimals>
          """,
          example_in="pizza\n4.99\n9", example_out="You bought 9 x pizza\nTotal: $44.91",
          starter="",
          hints=["Which values need casting, and to which type?", "price -> float, quantity -> int, item stays a string.", "round(price * quantity, 2)"],
          tests=[T(stdin=["pizza", "4.99", "9"], expect=["You bought 9 x pizza", "Total: $44.91"]),
                 T(stdin=["soda", "1.25", "4"], expect=["You bought 4 x soda", "Total: $5.0"])],
          solution='item = input("Item: ")\nprice = float(input("Price: "))\nquantity = int(input("Quantity: "))\ntotal = round(price * quantity, 2)\nprint(f"You bought {quantity} x {item}")\nprint(f"Total: ${total}")',
          explain="Each input gets the type that matches its meaning. round(..., 2) removes floating-point noise such as 44.910000000000004."),
        E("challenge", "Tip calculator",
          objective="Turn a percentage into a multiplier — a step the lesson didn't show.",
          prompt="""
              Ask for a bill amount and a tip percentage (e.g. 15 means 15%). Print:

                  Tip: <tip rounded to 2>
                  Total: <bill + tip rounded to 2>
          """,
          example_in="50\n15", example_out="Tip: 7.5\nTotal: 57.5",
          starter="",
          hints=["15% of a number is number * 15 / 100.", "tip = bill * percent / 100", "Round both values when printing."],
          tests=[T(stdin=["50", "15"], expect=["Tip: 7.5", "Total: 57.5"]),
                 T(stdin=["23.80", "20"], expect=["Tip: 4.76", "Total: 28.56"])],
          solution='bill = float(input("Bill: "))\npercent = float(input("Tip %: "))\ntip = bill * percent / 100\nprint(f"Tip: {round(tip, 2)}")\nprint(f"Total: {round(bill + tip, 2)}")',
          explain="A percentage is a fraction of 100, so dividing by 100 converts 15 into 0.15. Rounding at display time keeps the stored values precise."),
    ],
)

# ---------------------------------------------------------------- 005
lesson(
    5,
    summary="""
        Arithmetic operators (+ - * / ** %), augmented assignment (friends += 1), built-in math
        functions round(), abs(), pow(), max(), min(), and the math module (math.pi, math.e,
        math.sqrt, math.ceil, math.floor). Exercises: circle circumference, circle area and the
        hypotenuse of a right triangle.
    """,
    objectives=[
        "Use + - * / ** % and their augmented forms",
        "Use % to find remainders and test even/odd",
        "Call round, abs, pow, max, min",
        "Import math and use pi, sqrt, ceil, floor",
    ],
    why="""
        Nearly every program calculates something: totals, conversions, scores, coordinates.
        The modulus operator in particular shows up everywhere (even/odd, clocks, wrapping around
        lists), and the math module saves you from re-deriving common formulas.
    """,
    concepts=[
        C("Augmented assignment", "x += 1 means x = x + 1. Also -=, *=, /=, **=, %=."),
        C("Modulus %", "The remainder after division: 10 % 3 is 1. n % 2 == 0 means n is even."),
        C("Exponent **", "2 ** 3 is 8. pow(2, 3) does the same."),
        C("Built-ins", "round(x), abs(x), pow(b, e), max(a, b, c), min(a, b, c) work without importing anything."),
        C("math module", "import math, then math.pi, math.sqrt(x), math.ceil(x) (round up), math.floor(x) (round down)."),
    ],
    examples=[
        X("Operators and augmented assignment", '''
            friends = 10
            friends += 1      # 11
            friends -= 2      # 9
            friends *= 3      # 27
            friends /= 2      # 13.5
            print(friends)
            print(10 % 3, 10 % 2, 2 ** 5)
        ''', "/= always produces a float. % gives the remainder: 10 % 3 is 1."),
        X("Built-in and math functions", '''
            import math
            x, y, z = 3.14, -4, 5
            print(round(x), abs(y), pow(4, 3), max(x, y, z), min(x, y, z))
            print(math.pi)
            print(math.sqrt(9), math.ceil(9.1), math.floor(9.9))
        ''', "ceil always rounds up, floor always rounds down, round goes to the nearest."),
        X("Hypotenuse", '''
            import math
            a = float(input("Enter side A: "))
            b = float(input("Enter side B: "))
            c = math.sqrt(pow(a, 2) + pow(b, 2))
            print(f"Side C = {c}")
        ''', "c = √(a² + b²). With 3 and 4 the answer is 5.0.", stdin=["3", "4"]),
    ],
    syntax=[
        S("x += 1", "Increment x by 1"),
        S("a % b", "Remainder of a / b"),
        S("a ** b  /  pow(a, b)", "a to the power b"),
        S("import math", "Make the math module available"),
        S("math.sqrt(x)  math.ceil(x)  math.floor(x)", "Square root, round up, round down"),
    ],
    mistakes=[
        M("Using ^ for powers.", "In Python ^ is bitwise XOR. Use ** or pow().", "print(2 ^ 3)   # 1, not 8"),
        M("Calling sqrt without the module name.", "After import math, write math.sqrt(9).", "import math\nprint(sqrt(9))   # NameError"),
        M("Expecting / to give an int.", "/ always returns a float (6 / 3 is 2.0)."),
        M("Assuming round() always rounds .5 up.", "Python rounds halves to the nearest even number: round(2.5) is 2, round(3.5) is 4."),
    ],
    accuracy=[
        "round() uses 'banker's rounding' for exact halves (round(2.5) == 2). The video's examples don't hit this case, but it surprises many beginners.",
    ],
    guided=[
        G("Compute the area of a circle with radius r = 2 and print it rounded to 2 decimals (12.57).",
          'import math\nr = 2\narea = ___ * ___(r, 2)\nprint(round(area, ___))',
          'import math\nr = 2\narea = math.pi * pow(r, 2)\nprint(round(area, 2))',
          "Area = π × r². π is math.pi."),
    ],
    check=[
        Q("predict", "What is printed?", "2 1 0", "print(17 % 5, 10 % 3, 8 % 2)"),
        Q("predict", "What is printed?", "10 9 9", "import math\nprint(math.ceil(9.1), math.floor(9.9), round(9.4))"),
        Q("concept", "How can % tell you whether a number is even?", "If n % 2 == 0 there is no remainder after dividing by 2, so n is even."),
    ],
    takeaways=[
        "x += 1 is shorthand for x = x + 1 (works for all operators).",
        "% is the remainder — the key to even/odd and 'wrap-around' problems.",
        "round/abs/pow/max/min are built in; sqrt/ceil/floor/pi need import math.",
        "/ always gives a float.",
    ],
    cards=[
        Card("predict", "What is printed?", "1", "print(10 % 3)"),
        Card("predict", "What is printed?", "13.5", "x = 27\nx /= 2\nprint(x)"),
        Card("debug", "Why does this print 1 instead of 8?", "^ is XOR in Python. Use 2 ** 3 or pow(2, 3).", "print(2 ^ 3)"),
        Card("syntax", "Round 9.1 UP to 10 and 9.9 DOWN to 9.", "import math; math.ceil(9.1); math.floor(9.9)"),
        Card("apply", "How would you check whether a number of people can be split into teams of 4 with nobody left over?", "people % 4 == 0"),
        Card("concept", "What does `friends *= 3` do?", "Multiplies friends by 3 and stores the result back in friends (friends = friends * 3)."),
        Card("predict", "What is printed?", "2", "print(round(2.5))  # banker's rounding"),
    ],
    exercises=[
        E("beginner", "Counter workout",
          objective="Practise augmented assignment operators.",
          prompt="""
              Start with friends = 5. Using ONLY augmented assignment, do in order:
              add 3, multiply by 2, subtract 6, then keep only the remainder after
              dividing by 4 (%=). Print friends after each step, one per line.
          """,
          example_in="(no input)", example_out="8\n16\n10\n2",
          starter="friends = 5\n",
          hints=["+=, *=, -=, %=", "friends += 3\nprint(friends)", "10 % 4 is 2"],
          tests=[T(expect=["8\n16\n10\n2"], check="friends == 2")],
          solution="friends = 5\nfriends += 3\nprint(friends)\nfriends *= 2\nprint(friends)\nfriends -= 6\nprint(friends)\nfriends %= 4\nprint(friends)",
          explain="Each augmented operator updates the variable in place, so every step builds on the previous value."),
        E("intermediate", "Circle calculator",
          objective="Use math.pi and pow() with user input.",
          prompt="""
              Ask for a radius. Print the circumference (2πr) and the area (πr²), each rounded to 2:

                  Circumference: 65.97
                  Area: 346.36
          """,
          example_in="10.5", example_out="Circumference: 65.97\nArea: 346.36",
          starter="import math\n",
          hints=["radius = float(input(...))", "circumference = 2 * math.pi * radius", "area = math.pi * pow(radius, 2)"],
          tests=[T(stdin=["10.5"], expect=["Circumference: 65.97", "Area: 346.36"]),
                 T(stdin=["1"], expect=["Circumference: 6.28", "Area: 3.14"])],
          solution='import math\nradius = float(input("Radius: "))\ncircumference = 2 * math.pi * radius\narea = math.pi * pow(radius, 2)\nprint(f"Circumference: {round(circumference, 2)}")\nprint(f"Area: {round(area, 2)}")',
          explain="math.pi supplies π; pow(radius, 2) squares the radius. Rounding only when printing keeps full precision during the calculation."),
        E("problem", "Hypotenuse",
          objective="Translate a formula (c = √(a² + b²)) into code.",
          prompt="Ask for sides a and b of a right triangle and print `Side C = <c>` (not rounded).",
          example_in="3\n4", example_out="Side C = 5.0",
          starter="",
          hints=["You need the math module for sqrt.", "Square each side, add, then take the square root.", "c = math.sqrt(a ** 2 + b ** 2)"],
          tests=[T(stdin=["3", "4"], expect=["Side C = 5.0"]), T(stdin=["5", "12"], expect=["Side C = 13.0"])],
          solution='import math\na = float(input("Side A: "))\nb = float(input("Side B: "))\nc = math.sqrt(a ** 2 + b ** 2)\nprint(f"Side C = {c}")',
          explain="Writing the formula inside-out — squares first, then the sum, then the root — mirrors how Python evaluates nested calls."),
        E("challenge", "Seconds to h:m:s",
          objective="Use % and int() to split a quantity into units.",
          prompt="""
              Ask for a number of seconds and print it as hours, minutes and seconds:

                  1 h 2 m 5 s

              (3725 seconds = 1 hour, 2 minutes, 5 seconds.)
          """,
          example_in="3725", example_out="1 h 2 m 5 s",
          starter="",
          hints=["There are 3600 seconds in an hour.", "hours = int(total / 3600); what's left over is total % 3600.", "minutes = int(leftover / 60); seconds = leftover % 60"],
          tests=[T(stdin=["3725"], expect=["1 h 2 m 5 s"]), T(stdin=["59"], expect=["0 h 0 m 59 s"]), T(stdin=["7200"], expect=["2 h 0 m 0 s"])],
          solution='total = int(input("Seconds: "))\nhours = int(total / 3600)\nleftover = total % 3600\nminutes = int(leftover / 60)\nseconds = leftover % 60\nprint(f"{hours} h {minutes} m {seconds} s")',
          explain="Division tells you how many whole units fit; modulus tells you what remains for the next smaller unit. (Python also has // for whole-number division.)"),
    ],
)

# ---------------------------------------------------------------- 006
lesson(
    6,
    summary="""
        if / elif / else for decision making. A credit-card sign-up checks age >= 18, adds
        elif age < 0 and elif age >= 100 — and shows that the ORDER of conditions matters
        (age 111 was 'signed up' until the >= 100 check moved first). Also: == vs =, checking for
        an empty string, and using a boolean variable directly as a condition.
    """,
    objectives=[
        "Write if / elif / else blocks with correct colons and indentation",
        "Use comparison operators: == != < > <= >=",
        "Order conditions so the most specific is checked first",
        "Use a boolean variable as a condition",
    ],
    why="""
        Programs must react differently to different situations. if statements are the most basic
        form of decision making — every validation, game rule and menu depends on them.
    """,
    concepts=[
        C("if", "Runs its indented block only when the condition is True."),
        C("elif", "'else if': checked only if every condition above it was False. You can have many."),
        C("else", "Runs when none of the conditions above were True. Optional, at most one, always last."),
        C("== vs =", "== compares two values (True/False). = assigns. Using = in a condition is a SyntaxError."),
        C("First match wins", "Python checks top to bottom and runs only the FIRST true branch, so order matters."),
    ],
    examples=[
        X("Order matters", '''
            age = int(input("Enter your age: "))
            if age >= 100:
                print("You are too old to sign up")
            elif age >= 18:
                print("You are now signed up!")
            elif age < 0:
                print("You haven't been born yet!")
            else:
                print("You must be 18+ to sign up")
        ''', "If age >= 18 came first, 111 would match it and never reach the >= 100 check.", stdin=["111"]),
        X("Comparing strings", '''
            response = input("Would you like food? (Y/N): ")
            if response == "Y":
                print("Have some food!")
            else:
                print("No food for you!")
        ''', "== compares exactly — 'y' is not equal to 'Y'.", stdin=["Y"]),
        X("Empty input check", '''
            name = input("Enter your name: ")
            if name == "":
                print("You did not type in your name!")
            else:
                print(f"Hello {name}")
        ''', "An empty string means the user just pressed Enter.", stdin=[""]),
    ],
    syntax=[
        S("if cond:\\n    ...", "Run block if cond is True"),
        S("elif other:", "Another condition, checked if earlier ones failed"),
        S("else:", "Fallback branch"),
        S("== != < > <= >=", "Comparison operators"),
    ],
    mistakes=[
        M("Using = instead of == in a condition.", "== compares; = assigns.", 'if response = "Y":   # SyntaxError'),
        M("Forgetting the colon or the indentation.", "Every if/elif/else line ends with : and its block is indented (4 spaces)."),
        M("Putting a broad condition before a narrow one.", "Check the most specific case (age >= 100) before the general one (age >= 18)."),
        M("Comparing a string input to a number.", "input() returns text: compare to \"5\" or convert with int() first.", 'n = input()\nif n == 5:   # never True'),
    ],
    guided=[
        G("Complete the program: print `positive`, `negative` or `zero` for n.",
          'n = -3\nif n ___ 0:\n    print("positive")\n___ n < 0:\n    print("negative")\n___:\n    print("zero")',
          'n = -3\nif n > 0:\n    print("positive")\nelif n < 0:\n    print("negative")\nelse:\n    print("zero")',
          "Use >, then elif, then else."),
    ],
    check=[
        Q("predict", "What is printed when age = 120?", "adult — 120 >= 18 is checked first, so the senior branch is never reached.",
          'age = 120\nif age >= 18:\n    print("adult")\nelif age >= 65:\n    print("senior")'),
        Q("concept", "How many branches of an if/elif/else chain can run?", "At most one — the first one whose condition is True (or else)."),
        Q("debug", "Why does this never print 'five' even when the user types 5?", "input() returns \"5\" (a str); \"5\" == 5 is False. Use int(input()).",
          'n = input("n: ")\nif n == 5:\n    print("five")'),
    ],
    takeaways=[
        "if / elif / else = decision making; only the first true branch runs.",
        "Order conditions from most specific to most general.",
        "== compares, = assigns.",
        "A boolean (or truthy value) can be the whole condition.",
    ],
    cards=[
        Card("predict", "What is printed?", "B", 'x = 15\nif x > 20:\n    print("A")\nelif x > 10:\n    print("B")\nelif x > 5:\n    print("C")\nelse:\n    print("D")'),
        Card("debug", "What's wrong?", "= is assignment. The condition needs == : if answer == \"yes\":", 'if answer = "yes":\n    print("ok")'),
        Card("concept", "Why did age 111 print 'signed up' instead of 'too old' in the video?", "age >= 18 was checked first and is True for 111, so the later >= 100 branch never ran. Order matters."),
        Card("syntax", "What punctuation ends every if, elif and else line?", "A colon :, followed by an indented block."),
        Card("apply", "You need to print 'freezing' below 0, 'cold' below 15, otherwise 'warm'. In which order do you check?",
             "temp < 0 first, then temp < 15 (elif), then else. Narrowest/most extreme first."),
        Card("explain", "What is the difference between a chain of if/elif and several separate if statements?",
             "In an if/elif chain at most one branch runs. Separate ifs are each checked independently, so several could run."),
    ],
    exercises=[
        E("beginner", "Credit-card sign-up",
          objective="Reproduce the lesson's if/elif/else chain in the right order.",
          prompt="""
              Ask for an age. Print:
              - `Too old to sign up` if age >= 100
              - `Signed up!` if age >= 18
              - `Not born yet` if age < 0
              - otherwise `Must be 18+`
          """,
          example_in="21", example_out="Signed up!",
          starter='age = int(input("Enter your age: "))\n',
          hints=["Which check must come before age >= 18?", "Use if, elif, elif, else.", "if age >= 100: ... elif age >= 18: ..."],
          tests=[T(stdin=["21"], expect=["Signed up!"]), T(stdin=["111"], expect=["Too old to sign up"], absent=["Signed up"]),
                 T(stdin=["-1"], expect=["Not born yet"]), T(stdin=["13"], expect=["Must be 18+"])],
          solution='age = int(input("Enter your age: "))\nif age >= 100:\n    print("Too old to sign up")\nelif age >= 18:\n    print("Signed up!")\nelif age < 0:\n    print("Not born yet")\nelse:\n    print("Must be 18+")',
          explain="Because only the first true branch runs, age >= 100 must be tested before age >= 18 or 111 would be signed up."),
        E("intermediate", "Ticket price",
          objective="Use comparisons on numbers and combine with output formatting.",
          prompt="""
              Ask for an age. Ticket prices: under 4 -> free, 4 to 17 -> $8, 18 to 64 -> $12,
              65 and over -> $9. Print `Price: free` or `Price: $<n>`.
          """,
          example_in="30", example_out="Price: $12",
          starter="",
          hints=["Start with the youngest group.", "elif age < 18 already implies age >= 4 — why?", "if age < 4: ... elif age < 18: ... elif age < 65: ... else: ..."],
          tests=[T(stdin=["2"], expect=["Price: free"]), T(stdin=["4"], expect=["Price: $8"]), T(stdin=["17"], expect=["Price: $8"]),
                 T(stdin=["18"], expect=["Price: $12"]), T(stdin=["65"], expect=["Price: $9"])],
          solution='age = int(input("Age: "))\nif age < 4:\n    print("Price: free")\nelif age < 18:\n    print("Price: $8")\nelif age < 65:\n    print("Price: $12")\nelse:\n    print("Price: $9")',
          explain="Ordering by increasing age means each elif only needs an upper bound: reaching it implies all earlier (smaller) bounds failed. Boundary tests (4, 17, 18, 65) catch off-by-one mistakes."),
        E("problem", "Name check",
          objective="Handle the 'user typed nothing' case.",
          prompt="Ask for a name. If it's empty print `You did not type in your name!`, otherwise `Hello <name>`.",
          example_in="(just press Enter)", example_out="You did not type in your name!",
          starter="",
          hints=["What string do you get when the user just presses Enter?", 'Compare with == ""', "else: print(f\"Hello {name}\")"],
          tests=[T(stdin=[""], expect=["You did not type in your name!"], absent=["Hello"]), T(stdin=["Bro"], expect=["Hello Bro"])],
          solution='name = input("Enter your name: ")\nif name == "":\n    print("You did not type in your name!")\nelse:\n    print(f"Hello {name}")',
          explain="Pressing Enter immediately returns the empty string \"\", which is exactly what the condition tests."),
        E("challenge", "Letter grade with validation",
          objective="Combine range validation with a grading chain.",
          prompt="""
              Ask for a score. If it is below 0 or above 100 print `Invalid score`.
              Otherwise print the grade: A (90+), B (80+), C (70+), D (60+), F (below 60)
              in the form `Grade: A`.
          """,
          example_in="85", example_out="Grade: B",
          starter="",
          hints=["Do the invalid check first so the rest can assume 0–100.", "You'll need two conditions for invalid — you can use two elifs, or `or` (next lesson!).", "if score < 0: ... elif score > 100: ... elif score >= 90: ..."],
          tests=[T(stdin=["85"], expect=["Grade: B"]), T(stdin=["90"], expect=["Grade: A"]), T(stdin=["59"], expect=["Grade: F"]),
                 T(stdin=["101"], expect=["Invalid score"], absent=["Grade"]), T(stdin=["-5"], expect=["Invalid score"])],
          solution='score = int(input("Score: "))\nif score < 0:\n    print("Invalid score")\nelif score > 100:\n    print("Invalid score")\nelif score >= 90:\n    print("Grade: A")\nelif score >= 80:\n    print("Grade: B")\nelif score >= 70:\n    print("Grade: C")\nelif score >= 60:\n    print("Grade: D")\nelse:\n    print("Grade: F")',
          explain="Validation goes first ('guard' conditions). After that, grades go from highest to lowest so each >= check only triggers for the right band."),
    ],
)

# ---------------------------------------------------------------- 007
lesson(
    7,
    summary="""
        A beginner calculator: input an operator (+ - * /) and two numbers, show that adding
        unconverted input concatenates ("10" + "11" = "101"), cast with float(), choose the
        operation with if/elif, round results with round(result, 3), and add an else branch for
        an invalid operator such as "pizza".
    """,
    objectives=[
        "Combine input, casting and if/elif into a complete program",
        "Explain why input must be cast before arithmetic",
        "Handle invalid input with a final else",
        "Use pass as a temporary placeholder",
    ],
    why="""
        This is the first program that is a real tool. Building it practises the core loop of
        programming: read input → decide → compute → output, and planning for bad input.
    """,
    concepts=[
        C("String concatenation surprise", "input() returns text, so \"10\" + \"11\" is \"101\". float() fixes it."),
        C("Dispatch with if/elif", "Compare the operator against each supported symbol and run the matching calculation."),
        C("pass", "A do-nothing statement you can put in an empty block while you write the rest."),
        C("Defensive else", "A final else catches anything you didn't plan for and tells the user."),
    ],
    examples=[
        X("The calculator from the video", '''
            operator = input("Enter an operator (+ - * /): ")
            num1 = float(input("Enter the 1st number: "))
            num2 = float(input("Enter the 2nd number: "))

            if operator == "+":
                result = num1 + num2
                print(round(result, 3))
            elif operator == "-":
                result = num1 - num2
                print(round(result, 3))
            elif operator == "*":
                result = num1 * num2
                print(round(result, 3))
            elif operator == "/":
                result = num1 / num2
                print(round(result, 3))
            else:
                print(f"{operator} is not a valid operator")
        ''', "Try 420 / 69, then try the operator pizza.", stdin=["/", "420", "69"]),
        X("Why cast?", '''
            a = "10"
            b = "11"
            print(a + b)                # 1011? No: "1011"
            print(float(a) + float(b))  # 21.0
        ''', "Strings join; numbers add."),
    ],
    syntax=[
        S("pass", "Placeholder statement that does nothing"),
        S("round(x, 3)", "Round to three decimal places"),
        S('if op == "+": ... elif op == "-": ...', "Choose behaviour from a symbol"),
    ],
    mistakes=[
        M("Adding raw input values.", "Cast with float() first; otherwise + concatenates."),
        M("Computing before checking the operator is valid.", "Do the calculation inside each branch, and report invalid operators in else."),
        M("Dividing by zero.", "num2 = 0 with / raises ZeroDivisionError. Check for it (see the problem exercise)."),
    ],
    guided=[
        G("Add a branch so the operator `%` returns the remainder.",
          'op = "%"\na, b = 10.0, 3.0\nif op == "+":\n    print(a + b)\nelif op == ___:\n    print(___)\nelse:\n    print("invalid")',
          'op = "%"\na, b = 10.0, 3.0\nif op == "+":\n    print(a + b)\nelif op == "%":\n    print(a % b)\nelse:\n    print("invalid")',
          "Compare op to the string \"%\" and use the % operator."),
    ],
    check=[
        Q("predict", "Inputs: 10 then 11 (no casting). What is printed?", "1011", 'a = input()\nb = input()\nprint(a + b)'),
        Q("concept", "Why does the else branch matter in this program?", "Users can type anything. Without else, an invalid operator would silently do nothing (or crash later)."),
        Q("concept", "What does `pass` do and why use it?", "Nothing. It fills a block that must exist syntactically while you haven't written it yet."),
    ],
    takeaways=[
        "Real programs = input → cast → decide → compute → output.",
        "Cast input before maths or + will join strings.",
        "Always plan an else for unexpected input.",
    ],
    cards=[
        Card("predict", "The user enters 10 and 11. What is printed?", "1011 (strings concatenate)", 'x = input()\ny = input()\nprint(x + y)'),
        Card("concept", "What is `pass` for?", "A placeholder statement that does nothing, used where Python requires a block you haven't written yet."),
        Card("debug", "The user types + but the program says '+ is not a valid operator'. Why?", "The comparison string is ' +' with a leading space, which never equals '+'. Compare against exactly \"+\".", 'op = input("op: ")\nif op == " +":\n    print("add")\nelse:\n    print(f"{op} is not a valid operator")'),
        Card("apply", "How would you stop the calculator crashing when dividing by zero?", "Before dividing, check: if num2 == 0: print an error, else compute num1 / num2."),
        Card("explain", "Why is the result of 5 + 6 printed as 11.0 in the calculator?", "Both inputs were cast with float(), and float + float gives a float."),
    ],
    exercises=[
        E("beginner", "Four-function calculator",
          objective="Rebuild the video's calculator from memory.",
          prompt="""
              Ask for an operator (+ - * /) then two numbers. Print the result rounded to 3 decimals.
              For any other operator print `<op> is not a valid operator`.
          """,
          example_in="/\n420\n69", example_out="6.087",
          starter='operator = input("Enter an operator (+ - * /): ")\n',
          hints=["float() both numbers.", "One elif per operator.", "print(round(result, 3))"],
          tests=[T(stdin=["+", "5.5", "6.9"], expect=["12.4"]), T(stdin=["/", "420", "69"], expect=["6.087"]),
                 T(stdin=["*", "3", "4"], expect=["12.0"]), T(stdin=["pizza", "1", "2"], expect=["pizza is not a valid operator"])],
          solution='operator = input("Enter an operator (+ - * /): ")\nnum1 = float(input("Enter the 1st number: "))\nnum2 = float(input("Enter the 2nd number: "))\nif operator == "+":\n    print(round(num1 + num2, 3))\nelif operator == "-":\n    print(round(num1 - num2, 3))\nelif operator == "*":\n    print(round(num1 * num2, 3))\nelif operator == "/":\n    print(round(num1 / num2, 3))\nelse:\n    print(f"{operator} is not a valid operator")',
          explain="Each branch handles one operator; the else catches everything else. Rounding to 3 places hides float noise like 12.399999999."),
        E("intermediate", "More operators",
          objective="Extend an existing program with new cases.",
          prompt="Same calculator, but also support `**` (power) and `%` (remainder). Round to 3 decimals.",
          example_in="**\n2\n10", example_out="1024.0",
          starter="",
          hints=["Add two elif branches.", 'elif operator == "**":', "% on floats works too: 10.0 % 3.0 is 1.0"],
          tests=[T(stdin=["**", "2", "10"], expect=["1024.0"]), T(stdin=["%", "10", "3"], expect=["1.0"]), T(stdin=["-", "1", "0.5"], expect=["0.5"])],
          solution='operator = input("Operator: ")\nnum1 = float(input("1st: "))\nnum2 = float(input("2nd: "))\nif operator == "+":\n    result = num1 + num2\nelif operator == "-":\n    result = num1 - num2\nelif operator == "*":\n    result = num1 * num2\nelif operator == "/":\n    result = num1 / num2\nelif operator == "**":\n    result = num1 ** num2\nelif operator == "%":\n    result = num1 % num2\nelse:\n    result = None\nif result is None:\n    print(f"{operator} is not a valid operator")\nelse:\n    print(round(result, 3))',
          explain="Storing the result in each branch and printing once at the end avoids repeating the print/round line six times."),
        E("problem", "Safe division",
          objective="Anticipate and handle a runtime error.",
          prompt="""
              Calculator with + - * /. If the user divides by zero, print
              `Cannot divide by zero` instead of crashing.
          """,
          example_in="/\n5\n0", example_out="Cannot divide by zero",
          starter="",
          hints=["The check belongs inside the / branch.", "if num2 == 0:", "Use a nested if inside elif operator == \"/\":"],
          tests=[T(stdin=["/", "5", "0"], expect=["Cannot divide by zero"]), T(stdin=["/", "9", "3"], expect=["3.0"]), T(stdin=["+", "2", "2"], expect=["4.0"])],
          solution='operator = input("Operator: ")\nnum1 = float(input("1st: "))\nnum2 = float(input("2nd: "))\nif operator == "+":\n    print(round(num1 + num2, 3))\nelif operator == "-":\n    print(round(num1 - num2, 3))\nelif operator == "*":\n    print(round(num1 * num2, 3))\nelif operator == "/":\n    if num2 == 0:\n        print("Cannot divide by zero")\n    else:\n        print(round(num1 / num2, 3))\nelse:\n    print(f"{operator} is not a valid operator")',
          explain="A nested if inside the division branch tests the one input that would crash. Preventing an error is better than letting it happen (error handling comes in a later lesson)."),
        E("challenge", "Words instead of symbols",
          objective="Normalise messy input before comparing.",
          prompt="""
              Accept the operator as a word: plus, minus, times or divide — in any capitalisation
              (PLUS, Plus…). Print the result rounded to 3 decimals or `Unknown operation`.
          """,
          example_in="TIMES\n6\n7", example_out="42.0",
          starter="",
          hints=["Strings have a .lower() method that returns an all-lowercase copy.", "op = input(...).lower()", 'Compare with "plus", "minus", "times", "divide".'],
          tests=[T(stdin=["TIMES", "6", "7"], expect=["42.0"]), T(stdin=["Plus", "1", "2"], expect=["3.0"]), T(stdin=["divide", "1", "3"], expect=["0.333"]),
                 T(stdin=["modulo", "1", "3"], expect=["Unknown operation"])],
          solution='op = input("Operation: ").lower()\nnum1 = float(input("1st: "))\nnum2 = float(input("2nd: "))\nif op == "plus":\n    print(round(num1 + num2, 3))\nelif op == "minus":\n    print(round(num1 - num2, 3))\nelif op == "times":\n    print(round(num1 * num2, 3))\nelif op == "divide":\n    print(round(num1 / num2, 3))\nelse:\n    print("Unknown operation")',
          explain="Converting input to one canonical form (lowercase) before comparing means you only write each comparison once. You'll see .lower() again in lessons 12 and 22."),
    ],
)

# ---------------------------------------------------------------- 008
lesson(
    8,
    summary="""
        Weight converter: input a weight (float) and a unit — capital K for kilograms or L for
        pounds — convert with × or ÷ 2.205, reassign the unit to "Lbs."/"Kgs.", round to one
        decimal, and move the final print into the valid branches so an invalid unit only prints
        an error.
    """,
    objectives=[
        "Reassign variables inside if branches",
        "Convert between units with a conversion factor",
        "Keep output inside branches so invalid input doesn't print nonsense",
    ],
    why="""
        Unit conversion is a classic pattern: same value, different representation. It also teaches
        a subtle design point — where you put a print statement decides when it runs.
    """,
    concepts=[
        C("Conversion factor", "1 kg ≈ 2.205 lb. kg → lb multiply; lb → kg divide."),
        C("Reassignment", "weight = weight * 2.205 replaces the old value with the converted one."),
        C("Placement of output", "If the final print sits after the if/elif/else, it also runs after the error branch. Put it inside the valid branches."),
    ],
    examples=[
        X("Weight converter", '''
            weight = float(input("Enter your weight: "))
            unit = input("Kilograms or Pounds? (K or L): ")

            if unit == "K":
                weight = weight * 2.205
                unit = "Lbs."
                print(f"Your weight is: {round(weight, 1)} {unit}")
            elif unit == "L":
                weight = weight / 2.205
                unit = "Kgs."
                print(f"Your weight is: {round(weight, 1)} {unit}")
            else:
                print(f"{unit} was not valid")
        ''', "180 L -> 81.6 Kgs.  An invalid unit prints only the error.", stdin=["180", "L"]),
    ],
    syntax=[
        S("x = x * factor", "Convert and overwrite"),
        S("round(x, 1)", "One decimal place"),
    ],
    mistakes=[
        M("Printing the result after the whole if/else.", "Then 'pizzas was not valid' is followed by a meaningless weight line. Print inside valid branches."),
        M("Multiplying when you should divide.", "Sanity-check: 100 lb should be LESS than 100 in kg."),
        M("Case-sensitive unit comparison.", "\"k\" != \"K\". Either tell the user to use capitals or convert with .upper()."),
    ],
    guided=[
        G("Convert 50 km to miles (1 mile = 1.609 km) and print it rounded to 1 decimal (31.1).",
          'km = 50\nmiles = km ___ 1.609\nprint(round(miles, ___))',
          'km = 50\nmiles = km / 1.609\nprint(round(miles, 1))',
          "There are fewer miles than km, so divide."),
    ],
    check=[
        Q("predict", "unit is \"X\". What is printed?", "X was not valid", 'unit = "X"\nif unit == "K":\n    print("kg")\nelif unit == "L":\n    print("lb")\nelse:\n    print(f"{unit} was not valid")'),
        Q("concept", "Why did the video move the final print into the if and elif blocks?", "So that an invalid unit doesn't also print a 'Your weight is…' line."),
    ],
    takeaways=["Conversion = multiply or divide by a factor.", "Where you place output determines when it runs.", "Sanity-check direction (bigger/smaller)."],
    cards=[
        Card("concept", "Converting kg to lb: multiply or divide by 2.205?", "Multiply — a kilogram is heavier than a pound, so the number of pounds is bigger."),
        Card("debug", "Why does an invalid unit still print a weight?", "The final print is outside the if/elif, so it always runs. Move it into the valid branches.",
             'if unit == "K":\n    weight *= 2.205\nelif unit == "L":\n    weight /= 2.205\nelse:\n    print("invalid")\nprint(f"Weight: {weight}")'),
        Card("predict", "What is printed?", "178.6", "print(round(81 * 2.205, 1))"),
        Card("apply", "How could the program accept both 'k' and 'K'?", "Convert the input: unit = input(...).upper(), then compare to \"K\"."),
    ],
    exercises=[
        E("beginner", "Weight converter",
          objective="Rebuild the converter with output inside valid branches.",
          prompt="""
              Ask for a weight and a unit (K or L). Print `Your weight is: <w> Lbs.` or
              `Your weight is: <w> Kgs.` rounded to 1 decimal, or `<unit> was not valid`.
          """,
          example_in="180\nL", example_out="Your weight is: 81.6 Kgs.",
          starter="",
          hints=["K means the weight is in kilograms → convert to pounds.", "weight * 2.205 or weight / 2.205", "Put the success print inside both valid branches."],
          tests=[T(stdin=["180", "L"], expect=["Your weight is: 81.6 Kgs."]), T(stdin=["81", "K"], expect=["Your weight is: 178.6 Lbs."]),
                 T(stdin=["180", "pizzas"], expect=["pizzas was not valid"], absent=["Your weight"])],
          solution='weight = float(input("Weight: "))\nunit = input("K or L: ")\nif unit == "K":\n    weight = weight * 2.205\n    print(f"Your weight is: {round(weight, 1)} Lbs.")\nelif unit == "L":\n    weight = weight / 2.205\n    print(f"Your weight is: {round(weight, 1)} Kgs.")\nelse:\n    print(f"{unit} was not valid")',
          explain="Both valid branches convert and print; the invalid branch only reports the problem."),
        E("intermediate", "Forgiving units",
          objective="Accept lowercase and uppercase units.",
          prompt="Same as before, but k/K and l/L are all accepted. Output format unchanged.",
          example_in="100\nk", example_out="Your weight is: 220.5 Lbs.",
          starter="",
          hints=["Normalise the input once.", "unit = input(...).upper()", "Then compare to \"K\" and \"L\" as before."],
          tests=[T(stdin=["100", "k"], expect=["Your weight is: 220.5 Lbs."]), T(stdin=["220.5", "l"], expect=["Your weight is: 100.0 Kgs."]),
                 T(stdin=["5", "x"], expect=["X was not valid"])],
          solution='weight = float(input("Weight: "))\nunit = input("K or L: ").upper()\nif unit == "K":\n    print(f"Your weight is: {round(weight * 2.205, 1)} Lbs.")\nelif unit == "L":\n    print(f"Your weight is: {round(weight / 2.205, 1)} Kgs.")\nelse:\n    print(f"{unit} was not valid")',
          explain=".upper() returns an uppercase copy, so both spellings match one comparison. Note the error message now shows the uppercased unit."),
        E("problem", "Height converter",
          objective="Apply the same pattern to a new conversion.",
          prompt="""
              Ask for a height and a unit: C (centimetres) or I (inches). 1 inch = 2.54 cm.
              Print `<value> in` or `<value> cm` rounded to 1 decimal, otherwise `Invalid unit`.
          """,
          example_in="180\nC", example_out="70.9 in",
          starter="",
          hints=["C means the input is in cm → convert to inches (divide).", "I → multiply by 2.54.", "Same if/elif/else shape as the weight converter."],
          tests=[T(stdin=["180", "C"], expect=["70.9 in"]), T(stdin=["70", "I"], expect=["177.8 cm"]), T(stdin=["1", "M"], expect=["Invalid unit"])],
          solution='height = float(input("Height: "))\nunit = input("C or I: ")\nif unit == "C":\n    print(f"{round(height / 2.54, 1)} in")\nelif unit == "I":\n    print(f"{round(height * 2.54, 1)} cm")\nelse:\n    print("Invalid unit")',
          explain="Same structure, different factor. Recognising that two problems share a shape is a core programming skill."),
        E("challenge", "Three units",
          objective="Extend a two-way converter to three units.",
          prompt="""
              Ask for a weight and its unit: K (kg), L (lb) or S (stone; 1 st = 14 lb).
              Convert to the OTHER two units and print both, rounded to 1 decimal, e.g. for 14 L:

                  6.3 Kgs.
                  1.0 St.
          """,
          example_in="14\nL", example_out="6.3 Kgs.\n1.0 St.",
          starter="",
          hints=["Convert everything to pounds first, then from pounds to what you need.", "From S: pounds = weight * 14. From K: pounds = weight * 2.205.", "kg = pounds / 2.205, stone = pounds / 14"],
          tests=[T(stdin=["14", "L"], expect=["6.3 Kgs.", "1.0 St."]), T(stdin=["10", "S"], expect=["140.0 Lbs.", "63.5 Kgs."]),
                 T(stdin=["63.5", "K"], expect=["140.0 Lbs.", "10.0 St."]), T(stdin=["1", "Q"], expect=["Q was not valid"])],
          solution='weight = float(input("Weight: "))\nunit = input("K, L or S: ")\nif unit == "L":\n    print(f"{round(weight / 2.205, 1)} Kgs.")\n    print(f"{round(weight / 14, 1)} St.")\nelif unit == "K":\n    pounds = weight * 2.205\n    print(f"{round(pounds, 1)} Lbs.")\n    print(f"{round(pounds / 14, 1)} St.")\nelif unit == "S":\n    pounds = weight * 14\n    print(f"{round(pounds, 1)} Lbs.")\n    print(f"{round(pounds / 2.205, 1)} Kgs.")\nelse:\n    print(f"{unit} was not valid")',
          explain="With 3+ units, converting through one 'hub' unit (pounds) means you only need two factors instead of one per pair."),
    ],
)

# ---------------------------------------------------------------- 009
lesson(
    9,
    summary="""
        Temperature converter: input a unit (C or F) and a temperature, convert Celsius to
        Fahrenheit with 9 * temp / 5 + 32 and Fahrenheit to Celsius with (temp - 32) * 5 / 9,
        round to one decimal, and print an error for an invalid unit (tested first with K).
    """,
    objectives=[
        "Translate the C↔F formulas into Python with correct precedence",
        "Test the error branch first, then each conversion",
        "Round results for display",
    ],
    why="""
        Formulas are where operator precedence bites. (temp - 32) * 5 / 9 is not the same as
        temp - 32 * 5 / 9. This exercise trains you to use parentheses deliberately.
    """,
    concepts=[
        C("Operator precedence", "** before * / % before + -. Parentheses override everything."),
        C("C → F", "F = 9 * C / 5 + 32"),
        C("F → C", "C = (F - 32) * 5 / 9 — the parentheses are essential."),
        C("Test each branch", "Deliberately enter invalid input to make sure the else branch works too."),
    ],
    examples=[
        X("Temperature converter", '''
            unit = input("Is this temperature in Celsius or Fahrenheit (C/F): ")
            temp = float(input("Enter the temperature: "))

            if unit == "C":
                temp = round((9 * temp) / 5 + 32, 1)
                print(f"The temperature in Fahrenheit is: {temp}°F")
            elif unit == "F":
                temp = round((temp - 32) * 5 / 9, 1)
                print(f"The temperature in Celsius is: {temp}°C")
            else:
                print(f"{unit} is an invalid unit of measurement")
        ''', "33 C -> 91.4°F, 91.4 F -> 33.0°C.", stdin=["C", "33"]),
        X("Precedence matters", '''
            f = 212
            print((f - 32) * 5 / 9)   # 100.0  correct
            print(f - 32 * 5 / 9)     # 194.22…  wrong!
        ''', "Without parentheses, 32 * 5 / 9 is computed first."),
    ],
    syntax=[S("(a - b) * c", "Parentheses force evaluation order"), S("round(x, 1)", "One decimal")],
    mistakes=[
        M("Missing parentheses in (F - 32) * 5 / 9.", "Multiplication happens before subtraction, giving a wrong answer."),
        M("Not testing the invalid branch.", "Type a bad unit on purpose (e.g. K) to check your error message."),
    ],
    guided=[G("Fix the formula so 212°F prints 100.0.", 'f = 212\nc = f - 32 * 5 / 9\nprint(c)', 'f = 212\nc = (f - 32) * 5 / 9\nprint(c)', "Which operation should happen first?")],
    check=[
        Q("predict", "What is printed?", "14", "print(2 + 3 * 4)"),
        Q("predict", "What is printed?", "20", "print((2 + 3) * 4)"),
        Q("concept", "Why test with an invalid unit like K before testing real conversions?", "To confirm the error branch works; untested branches hide bugs."),
    ],
    takeaways=["Use parentheses to make formula order explicit.", "C→F: 9*C/5+32. F→C: (F-32)*5/9.", "Test every branch, including errors."],
    cards=[
        Card("predict", "What is printed?", "100.0", "print((212 - 32) * 5 / 9)"),
        Card("debug", "Why is this conversion wrong?", "Precedence: 32 * 5 / 9 is computed first. Write (f - 32) * 5 / 9.", "c = f - 32 * 5 / 9"),
        Card("concept", "In Python, which happens first: + or *?", "* (and /, %, //) before + and -. ** before all of them."),
        Card("apply", "How would you add Kelvin input? (K = C + 273.15)", "Add elif unit == \"K\": convert to Celsius with temp - 273.15, then to Fahrenheit if needed."),
    ],
    exercises=[
        E("beginner", "C to F and back",
          objective="Implement both formulas with correct precedence.",
          prompt="""
              Ask for a unit (C/F) then a temperature. Print, rounded to 1 decimal:
              `<t>°F` when converting from C, `<t>°C` when converting from F,
              or `<unit> is an invalid unit` otherwise.
          """,
          example_in="C\n33", example_out="91.4°F",
          starter="",
          hints=["temp = float(input(...))", "C→F: 9 * temp / 5 + 32", "F→C: (temp - 32) * 5 / 9"],
          tests=[T(stdin=["C", "33"], expect=["91.4°F"]), T(stdin=["F", "91.4"], expect=["33.0°C"]), T(stdin=["K", "100"], expect=["K is an invalid unit"])],
          solution='unit = input("C or F: ")\ntemp = float(input("Temperature: "))\nif unit == "C":\n    print(f"{round(9 * temp / 5 + 32, 1)}°F")\nelif unit == "F":\n    print(f"{round((temp - 32) * 5 / 9, 1)}°C")\nelse:\n    print(f"{unit} is an invalid unit")',
          explain="The F→C formula needs parentheses so the subtraction happens before multiplying."),
        E("intermediate", "Water state",
          objective="Combine a conversion with a classification.",
          prompt="""
              Ask for a temperature in Fahrenheit. Convert to Celsius (rounded to 1) and print
              `<c>°C` and then `ice` (≤ 0), `water` (< 100) or `steam` (≥ 100).
          """,
          example_in="212", example_out="100.0°C\nsteam",
          starter="",
          hints=["Convert first, store in a variable.", "Then an if/elif/else on the Celsius value.", "if c <= 0: ... elif c < 100: ... else: ..."],
          tests=[T(stdin=["212"], expect=["100.0°C", "steam"]), T(stdin=["32"], expect=["0.0°C", "ice"]), T(stdin=["98.6"], expect=["37.0°C", "water"])],
          solution='f = float(input("°F: "))\nc = round((f - 32) * 5 / 9, 1)\nprint(f"{c}°C")\nif c <= 0:\n    print("ice")\nelif c < 100:\n    print("water")\nelse:\n    print("steam")',
          explain="Computing a value once and then making decisions on it keeps the program readable."),
        E("problem", "Kelvin too",
          objective="Extend the converter with a third unit.",
          prompt="""
              Ask for a unit (C, F or K) and a temperature. Print the temperature in the
              other two units (each rounded to 1 decimal) on two lines, e.g. for C 0:
              `32.0°F` then `273.1K`. Invalid unit: `Invalid unit`.
          """,
          example_in="C\n0", example_out="32.0°F\n273.1K",
          starter="",
          hints=["K = C + 273.15", "Convert the input to Celsius first, whatever its unit.", "Then derive F and K from Celsius."],
          tests=[T(stdin=["C", "0"], expect=["32.0°F", "273.1K"]), T(stdin=["F", "212"], expect=["100.0°C", "373.1K"]),
                 T(stdin=["K", "0"], expect=["-273.1°C", "-459.7°F"]), T(stdin=["X", "1"], expect=["Invalid unit"])],
          solution='unit = input("C, F or K: ")\nt = float(input("Temperature: "))\nif unit == "C":\n    print(f"{round(9 * t / 5 + 32, 1)}°F")\n    print(f"{round(t + 273.15, 1)}K")\nelif unit == "F":\n    c = (t - 32) * 5 / 9\n    print(f"{round(c, 1)}°C")\n    print(f"{round(c + 273.15, 1)}K")\nelif unit == "K":\n    c = t - 273.15\n    print(f"{round(c, 1)}°C")\n    print(f"{round(9 * c / 5 + 32, 1)}°F")\nelse:\n    print("Invalid unit")',
          explain="Same hub idea as the 3-unit weight converter: get to Celsius, then everything else is one formula away. Round only at output time to avoid compounding rounding errors."),
        E("challenge", "Comfort check",
          objective="Use a converted value inside a multi-branch decision with ranges.",
          prompt="""
              Ask for a temperature in Celsius. Print the Fahrenheit value rounded to 1 (`<f>°F`),
              then a comment: below 10°C `Cold`, 10–24.9 `Comfortable`, 25 or more `Hot`.
          """,
          example_in="18", example_out="64.4°F\nComfortable",
          starter="",
          hints=["Decide on the Celsius value, not the rounded Fahrenheit.", "Boundaries: 10 is Comfortable, 25 is Hot.", "if c < 10: ... elif c < 25: ... else: ..."],
          tests=[T(stdin=["18"], expect=["64.4°F", "Comfortable"]), T(stdin=["10"], expect=["50.0°F", "Comfortable"]),
                 T(stdin=["25"], expect=["77.0°F", "Hot"]), T(stdin=["-3"], expect=["26.6°F", "Cold"])],
          solution='c = float(input("°C: "))\nprint(f"{round(9 * c / 5 + 32, 1)}°F")\nif c < 10:\n    print("Cold")\nelif c < 25:\n    print("Comfortable")\nelse:\n    print("Hot")',
          explain="Boundary tests (exactly 10 and 25) check that you used < rather than <= where needed."),
    ],
)
