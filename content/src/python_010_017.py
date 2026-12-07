from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 010
lesson(
    10,
    summary="""
        Logical operators and, or, not. A temperature check uses `temp > 0 and temp < 30` for a
        'good' range, then rewrites it with or (`temp <= 0 or temp >= 30` means bad). A boolean
        `sunny` shows that `if sunny:` replaces `if sunny == True:` and that `not` flips a result.
    """,
    objectives=[
        "Combine conditions with and / or",
        "Invert a condition with not",
        "Rewrite a range check using either and or or",
    ],
    why="""
        Real rules have several parts: 'between 0 and 30', 'admin or owner', 'not logged in'.
        Logical operators let one condition express all of that.
    """,
    concepts=[
        C("and", "True only if BOTH sides are True. Great for ranges: low < x and x < high."),
        C("or", "True if AT LEAST ONE side is True."),
        C("not", "Flips True to False and False to True."),
        C("Equivalent forms", "'inside the range' with and is the opposite of 'outside the range' with or: not (a and b) == (not a) or (not b)."),
    ],
    examples=[
        X("Range with and", '''
            temp = 25
            if temp > 0 and temp < 30:
                print("The temperature is good")
            else:
                print("The temperature is bad")
        ''', "Change temp to -10 or 40 to see the else branch."),
        X("Same rule with or", '''
            temp = 40
            if temp <= 0 or temp >= 30:
                print("The temperature is bad")
            else:
                print("The temperature is good")
        ''', "Here we describe the BAD case: below/at 0 OR at/above 30."),
        X("not flips a boolean", '''
            sunny = False
            if not sunny:
                print("It is cloudy outside")
            else:
                print("It is sunny outside")
        ''', "not sunny is True when sunny is False."),
    ],
    syntax=[
        S("a and b", "True if both are True"),
        S("a or b", "True if either is True"),
        S("not a", "Opposite of a"),
        S("0 < t < 30", "Python also allows chained comparisons (same as 0 < t and t < 30)"),
    ],
    mistakes=[
        M("Writing `if x == 1 or 2:`", "Each side must be a full condition: if x == 1 or x == 2.", 'x = 5\nif x == 1 or 2:\n    print("always runs!")'),
        M("Using and when you mean or.", "A value can't be both < 0 and > 30. 'Outside a range' needs or."),
        M("Over-negating.", "`not temp < 0` works but `temp >= 0` is clearer."),
    ],
    accuracy=["Python also supports chained comparisons: `0 < temp < 30` is equivalent to the video's `temp > 0 and temp < 30`."],
    guided=[G("Print `weekend` if day is \"Sat\" or \"Sun\", else `weekday`.",
              'day = "Sun"\nif day == "Sat" ___ day == ___:\n    print("weekend")\nelse:\n    print("weekday")',
              'day = "Sun"\nif day == "Sat" or day == "Sun":\n    print("weekend")\nelse:\n    print("weekday")',
              "Either day qualifies, so use or. Both sides must be full comparisons.")],
    check=[
        Q("predict", "What is printed?", "False True False", "a, b = True, False\nprint(a and b, a or b, not a)"),
        Q("debug", "Why does this always print 'match'?", "`or 2` is a separate condition, and 2 is truthy. Write x == 1 or x == 2.", 'x = 7\nif x == 1 or 2:\n    print("match")'),
        Q("concept", "Rewrite `not (t > 0 and t < 30)` without not.", "t <= 0 or t >= 30"),
    ],
    takeaways=["and = all must be true; or = at least one; not = flip.", "Ranges: low < x and x < high (or low < x < high).", "Each side of and/or must be a complete condition."],
    cards=[
        Card("predict", "What is printed?", "The temperature is bad", 'temp = 30\nif temp > 0 and temp < 30:\n    print("The temperature is good")\nelse:\n    print("The temperature is bad")'),
        Card("debug", "Why does this always print?", "`or \"q\"` is its own condition and a non-empty string is truthy. Write: if choice == \"Q\" or choice == \"q\":", 'choice = "x"\nif choice == "Q" or "q":\n    print("quit")'),
        Card("concept", "When is `a or b` False?", "Only when both a and b are False."),
        Card("apply", "Check that a password length n is between 8 and 64 inclusive.", "8 <= n and n <= 64   (or 8 <= n <= 64)"),
        Card("explain", "Why is `not sunny` clearer than `sunny == False`?", "sunny is already a boolean; not expresses 'the opposite of' directly without a redundant comparison."),
    ],
    exercises=[
        E("beginner", "Good temperature",
          objective="Use and for a range check.",
          prompt="Ask for a temperature (float). Print `The temperature is good` if it's above 0 AND below 30, otherwise `The temperature is bad`.",
          example_in="25", example_out="The temperature is good",
          starter="", hints=["Two comparisons joined by and.", "temp > 0 and temp < 30", "Remember to convert input to float."],
          tests=[T(stdin=["25"], expect=["The temperature is good"]), T(stdin=["-10"], expect=["bad"]), T(stdin=["30"], expect=["bad"]), T(stdin=["0"], expect=["bad"])],
          solution='temp = float(input("Temp: "))\nif temp > 0 and temp < 30:\n    print("The temperature is good")\nelse:\n    print("The temperature is bad")',
          explain="Both comparisons must hold. 0 and 30 themselves fail because the operators are strict (> and <)."),
        E("intermediate", "Quit command",
          objective="Use or to accept several equivalent inputs.",
          prompt="Ask for a command. If it's `q`, `Q` or `quit` print `Goodbye`, otherwise print `Running <command>`.",
          example_in="Q", example_out="Goodbye",
          starter="", hints=["Three full comparisons joined by or.", 'cmd == "q" or cmd == "Q" or ...', "Don't write cmd == \"q\" or \"Q\"."],
          tests=[T(stdin=["Q"], expect=["Goodbye"]), T(stdin=["quit"], expect=["Goodbye"]), T(stdin=["q"], expect=["Goodbye"]),
                 T(stdin=["list"], expect=["Running list"], absent=["Goodbye"])],
          solution='cmd = input("Command: ")\nif cmd == "q" or cmd == "Q" or cmd == "quit":\n    print("Goodbye")\nelse:\n    print(f"Running {cmd}")',
          explain="Each side of or must be a complete comparison; otherwise a bare string like \"Q\" is always truthy and the branch always runs."),
        E("problem", "Can I drive?",
          objective="Combine and, or and not in one decision.",
          prompt="""
              Ask for age (int), whether they have a licence (y/n) and whether they are
              banned (y/n). Print `You can drive` if age >= 18 and they have a licence and are
              NOT banned. Otherwise print `You cannot drive`.
          """,
          example_in="20\ny\nn", example_out="You can drive",
          starter="", hints=["Turn y/n answers into booleans: has_licence = answer == \"y\"", "banned = input(...) == \"y\"", "if age >= 18 and has_licence and not banned:"],
          tests=[T(stdin=["20", "y", "n"], expect=["You can drive"]), T(stdin=["17", "y", "n"], expect=["You cannot drive"]),
                 T(stdin=["30", "n", "n"], expect=["You cannot drive"]), T(stdin=["30", "y", "y"], expect=["You cannot drive"])],
          solution='age = int(input("Age: "))\nhas_licence = input("Licence? (y/n): ") == "y"\nbanned = input("Banned? (y/n): ") == "y"\nif age >= 18 and has_licence and not banned:\n    print("You can drive")\nelse:\n    print("You cannot drive")',
          explain="A comparison like answer == \"y\" already produces True/False, so you can store it as a boolean and combine it with and/not."),
        E("challenge", "Leap year",
          objective="Encode a multi-part rule with and/or.",
          prompt="""
              A year is a leap year if it is divisible by 4 AND not divisible by 100,
              OR if it is divisible by 400. Ask for a year and print `Leap year` or `Not a leap year`.
          """,
          example_in="2000", example_out="Leap year",
          starter="", hints=["Divisible by 4 means year % 4 == 0.", "Two big parts joined by or; the first part uses and.", "(year % 4 == 0 and year % 100 != 0) or year % 400 == 0"],
          tests=[T(stdin=["2000"], expect=["Leap year"]), T(stdin=["1900"], expect=["Not a leap year"]), T(stdin=["2024"], expect=["Leap year"]), T(stdin=["2023"], expect=["Not a leap year"])],
          solution='year = int(input("Year: "))\nif (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:\n    print("Leap year")\nelse:\n    print("Not a leap year")',
          explain="Parentheses group the 'divisible by 4 but not 100' part. 1900 fails it (divisible by 100) and isn't divisible by 400; 2000 passes via the or."),
    ],
)

# ---------------------------------------------------------------- 011
lesson(
    11,
    summary="""
        Conditional expressions (Python's ternary operator): `X if condition else Y`, a one-line
        shortcut for if/else to print or assign one of two values. Examples: positive/negative,
        even/odd with %, max and min of a and b, adult/child status, hot/cold weather, and
        "Full Access" vs "Limited Access" based on a user role.
    """,
    objectives=[
        "Read and write `value_if_true if condition else value_if_false`",
        "Use a conditional expression inside print() or an assignment",
        "Decide when a full if/else is clearer",
    ],
    why="""
        Many decisions just pick between two values. A conditional expression says that in one
        readable line, e.g. `status = "adult" if age >= 18 else "child"`.
    """,
    concepts=[
        C("Conditional expression", "X if condition else Y evaluates to X when the condition is True, otherwise Y."),
        C("It's an expression", "It produces a value, so it can go anywhere a value can: in print(), on the right of =, in an f-string."),
        C("Only two outcomes", "For three or more outcomes, a normal if/elif/else is clearer."),
    ],
    examples=[
        X("Assign one of two values", '''
            num = 6
            a, b = 6, 7
            age = 13
            print("Positive" if num > 0 else "Negative")
            result = "EVEN" if num % 2 == 0 else "ODD"
            max_num = a if a > b else b
            min_num = a if a < b else b
            status = "Adult" if age >= 18 else "Child"
            print(result, max_num, min_num, status)
        ''', "Each line picks between exactly two values based on one condition."),
        X("Access level", '''
            user_role = "guest"
            access_level = "Full Access" if user_role == "admin" else "Limited Access"
            print(access_level)
        ''', "Change user_role to \"admin\"."),
    ],
    syntax=[S("x if cond else y", "Pick x or y"), S('label = "on" if flag else "off"', "Assign with a conditional expression")],
    mistakes=[
        M("Forgetting the else part.", "A conditional expression always needs else: `\"yes\" if ok` is a SyntaxError."),
        M("Nesting them deeply.", "a if c1 else b if c2 else c works but quickly becomes unreadable; use if/elif."),
        M("Reversing the order (C-style).", "It's value_if_true if condition else value_if_false — the condition sits in the middle."),
    ],
    guided=[G("Set label to \"pass\" if score >= 50, else \"fail\".", 'score = 72\nlabel = ___ if ___ else ___\nprint(label)',
              'score = 72\nlabel = "pass" if score >= 50 else "fail"\nprint(label)', "value_if_true if condition else value_if_false")],
    check=[
        Q("predict", "What is printed?", "cold", 'temperature = 20\nprint("hot" if temperature > 20 else "cold")'),
        Q("concept", "When should you NOT use a conditional expression?", "When there are more than two outcomes or the branches do more than produce a value (several statements)."),
    ],
    takeaways=["X if cond else Y — always both values.", "Use it to assign/print one of two values.", "Prefer if/elif for 3+ outcomes."],
    cards=[
        Card("predict", "What is printed?", "ODD", 'n = 7\nprint("EVEN" if n % 2 == 0 else "ODD")'),
        Card("syntax", "Rewrite as a conditional expression:\nif a > b:\n    m = a\nelse:\n    m = b", "m = a if a > b else b"),
        Card("debug", "Why is this a SyntaxError?", "A conditional expression needs an else part: \"adult\" if age >= 18 else \"child\"", 'status = "adult" if age >= 18'),
        Card("apply", "Print 'item' or 'items' depending on count, inside an f-string.", 'f"{count} {\'item\' if count == 1 else \'items\'}"'),
    ],
    exercises=[
        E("beginner", "Even or odd",
          objective="Use a conditional expression to choose a label.",
          prompt="Ask for an integer and print `EVEN` or `ODD` using a conditional expression.",
          example_in="6", example_out="EVEN",
          starter="", hints=["n % 2 == 0 for even.", 'result = "EVEN" if ... else "ODD"', "print(result)"],
          tests=[T(stdin=["6"], expect=["EVEN"]), T(stdin=["7"], expect=["ODD"]), T(stdin=["0"], expect=["EVEN"])],
          solution='n = int(input("Number: "))\nprint("EVEN" if n % 2 == 0 else "ODD")',
          explain="The expression evaluates to one of the two strings, which print() then displays."),
        E("intermediate", "Bigger and smaller",
          objective="Compute max and min with conditional expressions (no max()/min()).",
          prompt="Ask for two numbers a and b (int). Print `Max: <..>` and `Min: <..>` without using max() or min().",
          example_in="6\n7", example_out="Max: 7\nMin: 6",
          starter="", hints=["biggest = a if a > b else b", "Do the same with < for the minimum.", "Equal numbers: either value works."],
          tests=[T(stdin=["6", "7"], expect=["Max: 7", "Min: 6"]), T(stdin=["9", "-2"], expect=["Max: 9", "Min: -2"]), T(stdin=["4", "4"], expect=["Max: 4", "Min: 4"])],
          solution='a = int(input("a: "))\nb = int(input("b: "))\nbiggest = a if a > b else b\nsmallest = a if a < b else b\nprint(f"Max: {biggest}")\nprint(f"Min: {smallest}")',
          explain="Each conditional expression chooses one of two variables; when they're equal both choices give the same number."),
        E("problem", "Plural labels",
          objective="Embed a conditional expression in an f-string.",
          prompt="Ask how many apples. Print `1 apple` for exactly 1, otherwise `<n> apples` (including 0 apples).",
          example_in="3", example_out="3 apples",
          starter="", hints=["Only the word changes.", 'word = "apple" if n == 1 else "apples"', 'print(f"{n} {word}")'],
          tests=[T(stdin=["1"], expect=["1 apple"], absent=["apples"]), T(stdin=["3"], expect=["3 apples"]), T(stdin=["0"], expect=["0 apples"])],
          solution='n = int(input("How many apples? "))\nword = "apple" if n == 1 else "apples"\nprint(f"{n} {word}")',
          explain="Only the part that varies is chosen by the expression; the rest of the sentence is shared."),
        E("challenge", "Shipping fee",
          objective="Use a conditional expression in arithmetic.",
          prompt="""
              Ask for an order total (float). Shipping is free for totals of 50 or more,
              otherwise 4.99. Print `Shipping: <fee>` and `Grand total: <total + fee rounded to 2>`.
          """,
          example_in="42", example_out="Shipping: 4.99\nGrand total: 46.99",
          starter="", hints=["fee = 0 if total >= 50 else 4.99", "Then add it to the total.", "round(total + fee, 2)"],
          tests=[T(stdin=["42"], expect=["Shipping: 4.99", "Grand total: 46.99"]), T(stdin=["50"], expect=["Shipping: 0", "Grand total: 50.0"]),
                 T(stdin=["120.5"], expect=["Shipping: 0", "Grand total: 120.5"])],
          solution='total = float(input("Order total: "))\nfee = 0 if total >= 50 else 4.99\nprint(f"Shipping: {fee}")\nprint(f"Grand total: {round(total + fee, 2)}")',
          explain="The conditional expression produces a number that is then used in a calculation — it isn't limited to strings."),
    ],
)

# ---------------------------------------------------------------- 012
lesson(
    12,
    summary="""
        String methods: len() for length; .find() (first index, -1 if missing) and .rfind()
        (last index); .capitalize(), .upper(), .lower(); .isdigit() and .isalpha() (both return
        booleans and isalpha() is False if there are spaces); .count(); .replace() (e.g. remove
        dashes from a phone number); help(str). Exercise: validate a username (≤ 12 characters,
        no spaces, no digits).
    """,
    objectives=[
        "Measure strings with len()",
        "Search with find/rfind and count",
        "Transform with capitalize/upper/lower/replace",
        "Validate with isdigit/isalpha",
        "Know that string methods return NEW strings",
    ],
    why="""
        Most user data is text. Cleaning it (lowercasing, removing dashes) and validating it
        (only digits? too long?) are everyday tasks, and the methods are already built in.
    """,
    concepts=[
        C("Method", "A function attached to a value, called with a dot: name.upper()."),
        C("Strings are immutable", "Methods don't change the original string; they return a new one. Reassign: name = name.upper()."),
        C("find vs rfind", "find returns the index of the first occurrence, rfind the last. Both return -1 if not found."),
        C("Index starts at 0", "The first character is at index 0, so a space found 'fourth' is at index 3."),
        C("isdigit / isalpha", "True only if EVERY character is a digit / a letter. Spaces make isalpha() False."),
    ],
    examples=[
        X("Inspecting a name", '''
            name = "Bro Code"
            print(len(name))          # 8 (the space counts)
            print(name.find(" "))     # 3
            print(name.rfind("o"))    # 5
            print(name.find("q"))     # -1
            print(name.upper(), name.lower())
            print(name.isalpha(), "Bro".isalpha(), "123".isdigit())
        ''', "isalpha() is False for \"Bro Code\" because of the space."),
        X("Cleaning a phone number", '''
            phone_number = "1-234-567-8901"
            print(phone_number.count("-"))
            phone_number = phone_number.replace("-", "")
            print(phone_number)
        ''', "replace returns a new string; we reassign it to keep the change."),
        X("Username validation", '''
            username = input("Enter a username: ")
            if len(username) > 12:
                print("Your username can't be more than 12 characters")
            elif not username.find(" ") == -1:
                print("Your username can't contain spaces")
            elif not username.isalpha():
                print("Your username can't contain numbers")
            else:
                print(f"Welcome {username}")
        ''', "Try 'Bro Code', 'bro123', and 'BroCode'.", stdin=["bro123"]),
    ],
    syntax=[
        S("len(s)", "Number of characters"), S("s.find(x) / s.rfind(x)", "First / last index of x, or -1"),
        S("s.upper() s.lower() s.capitalize()", "Case changes (new string)"), S("s.isdigit() s.isalpha()", "All digits? All letters?"),
        S("s.count(x)", "How many times x appears"), S("s.replace(old, new)", "Replace every occurrence"), S("help(str)", "List all string methods"),
    ],
    mistakes=[
        M("Calling a method but not saving the result.", "name.upper() alone does nothing visible; write name = name.upper().", 'name = "bro"\nname.upper()\nprint(name)   # still bro'),
        M("Forgetting the parentheses.", "name.upper without () is the method itself, not its result."),
        M("Expecting find to raise an error when missing.", "find returns -1. (index() raises ValueError — see lesson 14.)"),
        M("Using isalpha() on a full name.", "Spaces aren't letters, so \"Bro Code\".isalpha() is False."),
    ],
    accuracy=["`not username.find(\" \") == -1` from the video works, but `\" \" in username` (membership, lesson 37) is the more idiomatic way to check for a space."],
    guided=[G("Remove all spaces from s and print it in uppercase (HELLOWORLD).", 's = "hello world"\ns = s.___(" ", ___)\nprint(s.___())',
              's = "hello world"\ns = s.replace(" ", "")\nprint(s.upper())', "replace with an empty string deletes characters.")],
    check=[
        Q("predict", "What is printed?", "3 -1 2", 's = "banana"\nprint(s.count("a"), s.find("x"), s.find("n"))'),
        Q("predict", "What is printed?", "bro\nBRO — the first upper() result was thrown away.", 's = "bro"\ns.upper()\nprint(s)\nprint(s.upper())'),
        Q("concept", "Why is \"12a\".isdigit() False?", "isdigit() requires EVERY character to be a digit; 'a' isn't."),
    ],
    takeaways=["Methods are called with a dot and parentheses.", "Strings never change in place; reassign the returned string.",
               "find/rfind return an index or -1.", "len, count, replace, upper/lower, isdigit/isalpha cover most cleanup and validation."],
    cards=[
        Card("predict", "What is printed?", "3", 'print("Bro Code".find(" "))'),
        Card("predict", "What is printed?", "False", 'print("Bro Code".isalpha())'),
        Card("debug", "Why is name still lowercase?", "Strings are immutable; upper() returns a new string. Use name = name.upper().", 'name = "bro"\nname.upper()\nprint(name)'),
        Card("syntax", "Remove every dash from phone.", 'phone = phone.replace("-", "")'),
        Card("concept", "What does find() return if the text isn't there?", "-1"),
        Card("apply", "How can you check that a PIN typed by a user contains only digits?", "pin.isdigit() — True only if every character is a digit (and the string isn't empty)."),
        Card("predict", "What is printed?", "8", 'print(len("Bro Code"))'),
    ],
    exercises=[
        E("beginner", "String inspector",
          objective="Call several string methods on user input.",
          prompt="""
              Ask for a word. Print on separate lines: its length, the word in uppercase,
              and how many times the letter `a` appears in it.
          """,
          example_in="banana", example_out="6\nBANANA\n3",
          starter="", hints=["len(word)", "word.upper()", 'word.count("a")'],
          tests=[T(stdin=["banana"], expect=["6\n", "BANANA\n", "3"]), T(stdin=["Python"], expect=["6\n", "PYTHON\n", "0"])],
          solution='word = input("Word: ")\nprint(len(word))\nprint(word.upper())\nprint(word.count("a"))',
          explain="Each method returns a new value without changing word, so you can call them one after another on the same original."),
        E("intermediate", "Phone number cleaner",
          objective="Use replace() to normalise input.",
          prompt="""
              Ask for a phone number that may contain dashes and spaces. Print the number with
              ALL dashes and spaces removed, then `Digits: <count of characters left>`.
          """,
          example_in="1-234 567-8901", example_out="12345678901\nDigits: 11",
          starter="", hints=["You can chain: s.replace(\"-\", \"\").replace(\" \", \"\")", "Store the cleaned string.", "len(cleaned)"],
          tests=[T(stdin=["1-234 567-8901"], expect=["12345678901", "Digits: 11"]), T(stdin=["555 0199"], expect=["5550199", "Digits: 7"])],
          solution='phone = input("Phone: ")\ncleaned = phone.replace("-", "").replace(" ", "")\nprint(cleaned)\nprint(f"Digits: {len(cleaned)}")',
          explain="replace returns a string, so you can call replace again on the result (method chaining)."),
        E("problem", "Username rules",
          objective="Apply several validation checks in priority order.",
          prompt="""
              Ask for a username. Print exactly one message:
              - longer than 12 characters: `Too long`
              - contains a space: `No spaces allowed`
              - contains anything that isn't a letter: `Letters only`
              - otherwise: `Welcome <username>`
          """,
          example_in="BroCode", example_out="Welcome BroCode",
          starter="", hints=["Check the rules in the order given.", 'username.find(" ") != -1 means there IS a space', "not username.isalpha()"],
          tests=[T(stdin=["BroCode"], expect=["Welcome BroCode"]), T(stdin=["averyveryverylongname"], expect=["Too long"]),
                 T(stdin=["Bro Code"], expect=["No spaces allowed"]), T(stdin=["bro123"], expect=["Letters only"])],
          solution='username = input("Username: ")\nif len(username) > 12:\n    print("Too long")\nelif username.find(" ") != -1:\n    print("No spaces allowed")\nelif not username.isalpha():\n    print("Letters only")\nelse:\n    print(f"Welcome {username}")',
          explain="An if/elif chain reports only the first broken rule. The space rule comes before isalpha() so users get the most specific message."),
        E("challenge", "Title case by hand",
          objective="Combine find, slicing-free methods and concatenation to transform text.",
          prompt="""
              Ask for a first and last name typed in any case on one line separated by ONE space,
              e.g. `sPONGEBOB squarePANTS`. Print it as `Spongebob Squarepants`.
              Use find() to locate the space; don't use .title().
          """,
          example_in="sPONGEBOB squarePANTS", example_out="Spongebob Squarepants",
          starter="", hints=["capitalize() uppercases the first letter AND lowercases the rest — but only for the whole string.",
                             "Find the space, then take the part before and after it. Slicing is next lesson, but you can use s[:i] and s[i+1:].",
                             "first = full[:space].capitalize(); last = full[space + 1:].capitalize()"],
          tests=[T(stdin=["sPONGEBOB squarePANTS"], expect=["Spongebob Squarepants"]), T(stdin=["ada LOVELACE"], expect=["Ada Lovelace"])],
          solution='full = input("Name: ")\nspace = full.find(" ")\nfirst = full[:space].capitalize()\nlast = full[space + 1:].capitalize()\nprint(first + " " + last)',
          explain="capitalize() on the whole string would only fix the first word. Splitting at the space's index lets you capitalise each part separately — a preview of slicing in lesson 13."),
    ],
)

# ---------------------------------------------------------------- 013
lesson(
    13,
    summary="""
        String indexing and slicing with the indexing operator [start:end:step] on a credit-card
        number: index 0 is the first character; [0:4] (or [:4]) gives the first four digits
        (start inclusive, end exclusive); [5:] gives everything from 5 on; negative indexes count
        from the end; a step of 2 or 3 skips characters; [-4:] gets the last four digits and
        [::-1] reverses the string.
    """,
    objectives=[
        "Access single characters with positive and negative indexes",
        "Slice with start:end and explain why end is exclusive",
        "Use a step, including -1 to reverse",
    ],
    why="""
        Text often has structure: the area code is the first 3 digits, a file extension follows the
        last dot, the last 4 card digits are safe to display. Slicing extracts those parts.
    """,
    concepts=[
        C("Index", "Position of a character, starting at 0. s[0] is the first character."),
        C("Negative index", "Counts from the end: s[-1] is the last character, s[-2] the one before."),
        C("Slice s[start:end]", "Characters from start up to but NOT including end. Omitted start = beginning, omitted end = to the end."),
        C("Step", "s[::2] takes every 2nd character; s[::-1] walks backwards, reversing the string."),
    ],
    examples=[
        X("Slicing a card number", '''
            credit_number = "1234-5678-9012-3456"
            print(credit_number[0])      # 1
            print(credit_number[:4])     # 1234
            print(credit_number[5:9])    # 5678
            print(credit_number[5:])     # 5678-9012-3456
            print(credit_number[-1])     # 6
            print(credit_number[::3])    # every 3rd character
        ''', "End indexes are exclusive: [:4] stops before index 4 (the dash)."),
        X("Masking and reversing", '''
            credit_number = "1234-5678-9012-3456"
            last_digits = credit_number[-4:]
            print(f"XXXX-XXXX-XXXX-{last_digits}")
            print(credit_number[::-1])
        ''', "[-4:] = from the 4th-last character to the end."),
    ],
    syntax=[S("s[i]", "Character at index i"), S("s[-1]", "Last character"), S("s[a:b]", "From a up to (not including) b"),
            S("s[a:]  s[:b]", "To the end / from the start"), S("s[::step]", "Every step-th character"), S("s[::-1]", "Reversed string")],
    mistakes=[
        M("Off-by-one with the end index.", "s[0:4] has 4 characters: indexes 0,1,2,3. The end is exclusive."),
        M("Index out of range.", "s[len(s)] raises IndexError (last valid index is len(s)-1). Slices never raise — they just stop at the end."),
        M("Trying to change a character: s[0] = 'X'.", "Strings are immutable. Build a new string: 'X' + s[1:]."),
    ],
    guided=[G("Print the file extension of filename (everything after the last dot): `py`.",
              'filename = "lesson.notes.py"\ndot = filename.___(".")\nprint(filename[___:])',
              'filename = "lesson.notes.py"\ndot = filename.rfind(".")\nprint(filename[dot + 1:])',
              "rfind gives the LAST dot; start one character after it.")],
    check=[
        Q("predict", "What is printed?", "Pyt n hon", 's = "Python"\nprint(s[:3], s[-1], s[3:])'),
        Q("predict", "What is printed?", "nohtyP", 's = "Python"\nprint(s[::-1])'),
        Q("concept", "Why does s[0:4] contain 4 characters, not 5?", "The end index is exclusive: it takes 0,1,2,3. Length of a slice = end - start."),
    ],
    takeaways=["Indexes start at 0; -1 is the last.", "s[start:end] includes start, excludes end.", "Omit start/end for 'from beginning'/'to end'.", "[::-1] reverses."],
    cards=[
        Card("predict", "What is printed?", "1234", 'card = "1234-5678"\nprint(card[:4])'),
        Card("predict", "What is printed?", "5678", 'card = "1234-5678"\nprint(card[-4:])'),
        Card("predict", "What is printed?", "olleh", 'print("hello"[::-1])'),
        Card("predict", "What is printed?", "ace", 'print("abcdef"[::2])'),
        Card("concept", "In s[2:5], which indexes are included?", "2, 3 and 4. Start is inclusive, end is exclusive."),
        Card("debug", "Why does this crash?", "Strings are immutable. Use s = \"J\" + s[1:].", 's = "java"\ns[0] = "J"'),
        Card("apply", "Get the area code (first 3 digits) from phone = \"5551234567\".", "phone[:3]"),
    ],
    exercises=[
        E("beginner", "Card mask",
          objective="Slice the last characters of a string.",
          prompt="Ask for a card number like 1234-5678-9012-3456. Print `XXXX-XXXX-XXXX-` followed by its last four characters.",
          example_in="1234-5678-9012-3456", example_out="XXXX-XXXX-XXXX-3456",
          starter="", hints=["Negative indexes count from the end.", "number[-4:]", 'print(f"XXXX-XXXX-XXXX-{last}")'],
          tests=[T(stdin=["1234-5678-9012-3456"], expect=["XXXX-XXXX-XXXX-3456"]), T(stdin=["9999-0000-1111-2468"], expect=["XXXX-XXXX-XXXX-2468"])],
          solution='number = input("Card: ")\nlast = number[-4:]\nprint(f"XXXX-XXXX-XXXX-{last}")',
          explain="[-4:] starts four characters from the end and runs to the end, regardless of the string's length."),
        E("intermediate", "Palindrome check",
          objective="Use [::-1] to compare a string with its reverse.",
          prompt="Ask for a word. Print `Palindrome` if it reads the same backwards (ignore capitals), otherwise `Not a palindrome`.",
          example_in="Racecar", example_out="Palindrome",
          starter="", hints=["Lowercase first so R and r match.", "word[::-1] is the reverse.", "if word == word[::-1]:"],
          tests=[T(stdin=["Racecar"], expect=["Palindrome"]), T(stdin=["level"], expect=["Palindrome"]), T(stdin=["python"], expect=["Not a palindrome"])],
          solution='word = input("Word: ").lower()\nif word == word[::-1]:\n    print("Palindrome")\nelse:\n    print("Not a palindrome")',
          explain="Normalising case first means 'Racecar' and its reverse 'racecaR' compare equal once both are lowercase."),
        E("problem", "Date parts",
          objective="Extract fixed-position fields with slices.",
          prompt="""
              Ask for a date in the form YYYY-MM-DD (e.g. 2026-12-05). Print:

                  Year: 2026
                  Month: 12
                  Day: 05
          """,
          example_in="2026-12-05", example_out="Year: 2026\nMonth: 12\nDay: 05",
          starter="", hints=["Write the indexes under each character on paper first.", "Year is [0:4]. The dash is at index 4.", "Month [5:7], day [8:10] (or [8:])"],
          tests=[T(stdin=["2026-12-05"], expect=["Year: 2026", "Month: 12", "Day: 05"]), T(stdin=["1999-01-31"], expect=["Year: 1999", "Month: 01", "Day: 31"])],
          solution='date = input("Date (YYYY-MM-DD): ")\nprint(f"Year: {date[:4]}")\nprint(f"Month: {date[5:7]}")\nprint(f"Day: {date[8:]}")',
          explain="Because the format is fixed, each field always lives at the same indexes. Drawing the indexes out is the reliable way to find slice bounds."),
        E("challenge", "Every other character from the end",
          objective="Combine negative steps with a start position.",
          prompt="""
              Ask for a message. Print the characters at odd positions (index 1, 3, 5…) and then,
              on a second line, the whole message reversed but taking only every 2nd character
              starting from the last one.
          """,
          example_in="abcdefg", example_out="bdf\ngeca",
          starter="", hints=["Odd positions start at index 1 with step 2: s[1::2]", "Reverse every 2nd: s[::-2]", "Check: 'abcdefg'[::-2] is 'geca'."],
          tests=[T(stdin=["abcdefg"], expect=["bdf\n", "geca"]), T(stdin=["Python!"], expect=["yhn\n", "!otP"])],
          solution='msg = input("Message: ")\nprint(msg[1::2])\nprint(msg[::-2])',
          explain="A slice's start defaults to the beginning for positive steps and to the END for negative steps, which is why [::-2] begins at the last character."),
    ],
)

# ---------------------------------------------------------------- 014
lesson(
    14,
    summary="""
        Email slicer: read an email like bro123@gmail.com, find the @ with the string method
        .index(), slice email[:index] for the username and email[index + 1:] for the domain
        (the + 1 skips the @), and optionally inline the index() call (shorter but less readable).
    """,
    objectives=[
        "Locate a separator with index()",
        "Split a string into two parts with slices",
        "Explain why the domain slice starts at index + 1",
    ],
    why="""
        'Find the separator, slice around it' is one of the most common text-processing patterns:
        emails, URLs, key=value pairs, file paths.
    """,
    concepts=[
        C("str.index(x)", "Like find(), returns the first index of x — but raises ValueError if x is missing instead of returning -1."),
        C("Slicing around a separator", "before = s[:i], after = s[i + 1:] where i is the separator's index."),
        C("Readability vs brevity", "email[:email.index('@')] works, but a named variable `index` is easier to read and debug."),
    ],
    examples=[
        X("Email slicer", '''
            email = input("Enter your email: ")
            index = email.index("@")
            username = email[:index]
            domain = email[index + 1:]
            print(f"Your username is {username} and domain is {domain}")
        ''', "Without + 1 the domain would start with '@'.", stdin=["bro123@gmail.com"]),
    ],
    syntax=[S('i = s.index("@")', "Index of first @ (ValueError if missing)"), S("s[:i]  s[i + 1:]", "Text before / after position i")],
    mistakes=[
        M("Starting the domain slice at index.", "That includes the @. Start at index + 1."),
        M("Using index() on input that might not contain @.", "It raises ValueError. Check with find() != -1 (or '@' in email) first."),
    ],
    guided=[G("Split \"key=value\" into key and value.", 'pair = "color=blue"\ni = pair.index(___)\nkey = pair[___]\nvalue = pair[___]\nprint(key, value)',
              'pair = "color=blue"\ni = pair.index("=")\nkey = pair[:i]\nvalue = pair[i + 1:]\nprint(key, value)', "Same pattern as the email slicer with = instead of @.")],
    check=[
        Q("predict", "What is printed?", "@gmail.com — the slice starts AT the @.", 'email = "bo@gmail.com"\ni = email.index("@")\nprint(email[i:])'),
        Q("concept", "Difference between find() and index() when the text is missing?", "find() returns -1; index() raises ValueError."),
    ],
    takeaways=["index() finds a separator (or raises ValueError).", "before = s[:i], after = s[i+1:].", "Prefer clarity (a named index) over one-liners."],
    cards=[
        Card("predict", "What is printed?", "gmail.com", 'email = "bro@gmail.com"\ni = email.index("@")\nprint(email[i + 1:])'),
        Card("concept", "find() vs index() when the character is missing?", "find returns -1; index raises ValueError."),
        Card("debug", "Why does domain start with '@'?", "The slice starts at the @ itself. Use email[index + 1:].", 'index = email.index("@")\ndomain = email[index:]'),
        Card("apply", "Get the file name without extension from 'report.pdf'.", 'name[:name.index(".")]  (or rfind for names with several dots)'),
    ],
    exercises=[
        E("beginner", "Email slicer",
          objective="Rebuild the video's program.",
          prompt="Ask for an email and print `Username: <user>` and `Domain: <domain>`.",
          example_in="bro123@gmail.com", example_out="Username: bro123\nDomain: gmail.com",
          starter="", hints=["index = email.index(\"@\")", "username = email[:index]", "domain = email[index + 1:]"],
          tests=[T(stdin=["bro123@gmail.com"], expect=["Username: bro123", "Domain: gmail.com"], absent=["@"]),
                 T(stdin=["a@b.org"], expect=["Username: a", "Domain: b.org"])],
          solution='email = input("Email: ")\nindex = email.index("@")\nprint(f"Username: {email[:index]}")\nprint(f"Domain: {email[index + 1:]}")',
          explain="The @ splits the address; the +1 keeps it out of the domain. The test checks that no @ is printed."),
        E("intermediate", "Safe slicer",
          objective="Avoid a crash on invalid input.",
          prompt="Same as before, but if the input has no @ print `Invalid email` instead of crashing.",
          example_in="not-an-email", example_out="Invalid email",
          starter="", hints=["find() returns -1 instead of crashing.", "Check before slicing.", "if email.find(\"@\") == -1:"],
          tests=[T(stdin=["not-an-email"], expect=["Invalid email"]), T(stdin=["me@site.io"], expect=["Username: me", "Domain: site.io"])],
          solution='email = input("Email: ")\nindex = email.find("@")\nif index == -1:\n    print("Invalid email")\nelse:\n    print(f"Username: {email[:index]}")\n    print(f"Domain: {email[index + 1:]}")',
          explain="Using find() lets you test for the 'missing' case with a simple comparison before slicing."),
        E("problem", "Domain parts",
          objective="Apply the separator pattern twice.",
          prompt="""
              Ask for an email like bro123@gmail.com. Print the username, then the domain name
              without its ending, then the ending:

                  bro123
                  gmail
                  com
          """,
          example_in="bro123@gmail.com", example_out="bro123\ngmail\ncom",
          starter="", hints=["First split at @, then split the domain at its LAST dot.", "dot = domain.rfind(\".\")", "domain[:dot] and domain[dot + 1:]"],
          tests=[T(stdin=["bro123@gmail.com"], expect=["bro123\n", "gmail\n", "com"]), T(stdin=["ada@mail.co.uk"], expect=["ada\n", "mail.co\n", "uk"])],
          solution='email = input("Email: ")\nat = email.index("@")\nuser = email[:at]\ndomain = email[at + 1:]\ndot = domain.rfind(".")\nprint(user)\nprint(domain[:dot])\nprint(domain[dot + 1:])',
          explain="Once you have the domain as its own string, the same 'find separator, slice around it' pattern applies again — with rfind so mail.co.uk splits at the final dot."),
        E("challenge", "URL parts",
          objective="Transfer the pattern to an unfamiliar format.",
          prompt="""
              Ask for a URL like https://www.example.com/docs/page. Print the scheme (before ://),
              the host (between :// and the next /), and the path (from that / to the end):

                  https
                  www.example.com
                  /docs/page
          """,
          example_in="https://www.example.com/docs/page", example_out="https\nwww.example.com\n/docs/page",
          starter="", hints=["The scheme ends where :// starts.", "Remove the 'scheme://' part first: rest = url[i + 3:]", "Then find the first / in rest."],
          tests=[T(stdin=["https://www.example.com/docs/page"], expect=["https\n", "www.example.com\n", "/docs/page"]),
                 T(stdin=["http://localhost/x"], expect=["http\n", "localhost\n", "/x"])],
          solution='url = input("URL: ")\ni = url.index("://")\nscheme = url[:i]\nrest = url[i + 3:]\nslash = rest.index("/")\nprint(scheme)\nprint(rest[:slash])\nprint(rest[slash:])',
          explain="A separator can be several characters (://), so you skip its full length (+3). Splitting progressively — scheme first, then host/path from the remainder — keeps each step simple."),
    ],
)

# ---------------------------------------------------------------- 015
lesson(
    15,
    summary="""
        Format specifiers inside f-string placeholders: {value:flags}. Covered: decimal precision
        (.2f, .1f, .3f), width (:10), zero padding (:010), left/right/centre alignment (< > ^),
        showing a sign (+) or a space for positives, the thousands separator (,), and combining
        flags such as {price:+,.2f}.
    """,
    objectives=[
        "Control decimal places with .Nf",
        "Set a width and alignment for table-like output",
        "Use zero-padding, sign and thousands separators",
        "Combine several flags in one specifier",
    ],
    why="""
        Raw floats look messy (12.340000000001) and columns don't line up. Format specifiers
        change how a value is *displayed* without changing the value itself.
    """,
    concepts=[
        C("Format spec", "After the value in a placeholder, a colon then flags: f\"{price:.2f}\"."),
        C(".2f", "Fixed-point with 2 decimals; rounds for display and pads zeros (12.3 -> 12.30)."),
        C("Width", ":10 reserves 10 characters. Numbers are right-aligned by default, strings left-aligned."),
        C("Alignment", "< left, > right, ^ centre. A 0 before the width pads numbers with zeros."),
        C("Sign & separator", "+ shows + for positives, a space leaves room for a sign; , adds thousands separators."),
    ],
    examples=[
        X("Precision and width", '''
            price1 = 3.14159
            price2 = -987.65
            price3 = 12.34
            print(f"Price 1 is ${price1:.2f}")
            print(f"Price 2 is ${price2:.2f}")
            print(f"Price 3 is ${price3:.3f}")
            print(f"|{price3:10}|{price3:010}|{price3:<10}|{price3:^10}|")
        ''', ".3f pads 12.34 to 12.340. Width 10 lines things up."),
        X("Signs and thousands", '''
            price1 = 3000.14159
            price2 = -9870.65
            print(f"{price1:+,.2f}")
            print(f"{price2:+,.2f}")
            print(f"{price1: }")
        ''', "Flags combine: sign, thousands separator, precision — in that order."),
    ],
    syntax=[S("{x:.2f}", "2 decimal places"), S("{x:10}", "Width 10"), S("{x:010}", "Zero-pad to width 10"),
            S("{x:<10} {x:>10} {x:^10}", "Left / right / centre"), S("{x:+}", "Always show sign"), S("{x:,}", "Thousands separator"), S("{x:+,.2f}", "Combined")],
    mistakes=[
        M("Thinking .2f changes the variable.", "It only affects the text produced. The variable keeps full precision."),
        M("Wrong flag order like {x:.2f,}.", "The order is [fill][align][sign][0][width][,][.precision][type], e.g. {x:>+10,.2f}."),
        M("Using .2f on a string.", "f (fixed-point) only works on numbers: ValueError for strings."),
    ],
    guided=[G("Print 1234567.891 as 1,234,567.89", 'n = 1234567.891\nprint(f"{n:___}")', 'n = 1234567.891\nprint(f"{n:,.2f}")', "Thousands separator, then precision.")],
    check=[
        Q("predict", "What is printed?", "3.14|  3.1|0042", 'x = 3.14159\nprint(f"{x:.2f}|{x:5.1f}|{42:04}")'),
        Q("concept", "Does f\"{price:.2f}\" round the variable price?", "No. It formats the displayed text only; price is unchanged."),
    ],
    takeaways=["{value:spec} formats for display only.", ".2f decimals, width, 0-pad, < > ^, +, , combine.", "Great for money and aligned tables."],
    cards=[
        Card("predict", "What is printed?", "12.30", 'print(f"{12.3:.2f}")'),
        Card("predict", "What is printed?", "+1,000.00", 'print(f"{1000:+,.2f}")'),
        Card("predict", "What is printed?", "   7\n0007\n(width 4: spaces by default, zeros with 04)", 'print(f"{7:4}")\nprint(f"{7:04}")'),
        Card("syntax", "Centre a word in 20 characters.", 'f"{word:^20}"'),
        Card("concept", "Default alignment for numbers vs strings when you give a width?", "Numbers right-aligned, strings left-aligned."),
        Card("apply", "Print a price list where names take 10 characters and prices show 2 decimals.", 'f"{name:<10}${price:.2f}"'),
    ],
    exercises=[
        E("beginner", "Money format",
          objective="Display a float with exactly two decimals.",
          prompt="Ask for a price and print `Price: $<price with 2 decimals>`.",
          example_in="3.14159", example_out="Price: $3.14",
          starter="", hints=["float(input(...))", "{price:.2f}", 'print(f"Price: ${price:.2f}")'],
          tests=[T(stdin=["3.14159"], expect=["Price: $3.14"]), T(stdin=["12.3"], expect=["Price: $12.30"]), T(stdin=["5"], expect=["Price: $5.00"])],
          solution='price = float(input("Price: "))\nprint(f"Price: ${price:.2f}")',
          explain=".2f always shows exactly two decimals: it rounds 3.14159 and pads 12.3 and 5."),
        E("intermediate", "Aligned receipt line",
          objective="Use width and alignment to build columns.",
          prompt="""
              Ask for an item name and a price. Print one line: the name left-aligned in 10
              characters, then `$`, then the price right-aligned in 8 characters with 2 decimals.
              e.g. `pizza     $    5.99`
          """,
          example_in="pizza\n5.99", example_out="pizza     $    5.99",
          starter="", hints=["{name:<10}", "{price:>8.2f}", "Put the $ between them as plain text."],
          tests=[T(stdin=["pizza", "5.99"], expect=["pizza     $    5.99"]), T(stdin=["nachos", "123.5"], expect=["nachos    $  123.50"])],
          solution='name = input("Item: ")\nprice = float(input("Price: "))\nprint(f"{name:<10}${price:>8.2f}")',
          explain="Fixed widths make every line the same shape, which is how text tables line up."),
        E("problem", "Big numbers",
          objective="Combine separator, sign and precision.",
          prompt="Ask for a balance change (float, may be negative). Print it with a sign, thousands separators and 2 decimals, e.g. `+1,234,567.80`.",
          example_in="1234567.8", example_out="+1,234,567.80",
          starter="", hints=["Flags: + then , then .2f", "{change:+,.2f}", "Negative numbers show - automatically."],
          tests=[T(stdin=["1234567.8"], expect=["+1,234,567.80"]), T(stdin=["-9870.654"], expect=["-9,870.65"]), T(stdin=["0"], expect=["+0.00"])],
          solution='change = float(input("Change: "))\nprint(f"{change:+,.2f}")',
          explain="The flags apply together in a fixed order: sign, grouping, precision."),
        E("challenge", "Zero-padded clock",
          objective="Use zero padding to format times.",
          prompt="Ask for hours, minutes and seconds (ints) and print them as `HH:MM:SS` with zero padding, e.g. 7, 5, 3 → `07:05:03`.",
          example_in="7\n5\n3", example_out="07:05:03",
          starter="", hints=["Width 2 with zero padding: {h:02}", "Three placeholders separated by colons.", 'print(f"{h:02}:{m:02}:{s:02}")'],
          tests=[T(stdin=["7", "5", "3"], expect=["07:05:03"]), T(stdin=["12", "30", "45"], expect=["12:30:45"]), T(stdin=["0", "0", "9"], expect=["00:00:09"])],
          solution='h = int(input("Hours: "))\nm = int(input("Minutes: "))\ns = int(input("Seconds: "))\nprint(f"{h:02}:{m:02}:{s:02}")',
          explain="02 means 'width 2, pad with zeros'. You'll reuse exactly this in the countdown timer (lesson 20)."),
    ],
)

# ---------------------------------------------------------------- 016
lesson(
    16,
    summary="""
        while loops execute code while a condition stays True. Examples: re-prompt while the name
        is empty (and an infinite loop when you forget to re-prompt), re-prompt while age < 0,
        a 'food you like' loop that stops on q using `while not food == "q"`, and a number
        between 1 and 10 using `while num < 1 or num > 10`.
    """,
    objectives=[
        "Write a while loop with a condition",
        "Avoid infinite loops by changing the condition inside the loop",
        "Validate input by re-prompting",
        "Use not and or in loop conditions",
    ],
    why="""
        Sometimes you don't know how many times something must happen: keep asking until the input
        is valid, keep playing until the user quits. That's exactly what a while loop expresses.
    """,
    concepts=[
        C("while", "Checks the condition; if True runs the body, then checks again. Stops when the condition is False."),
        C("Infinite loop", "If nothing in the body can make the condition False, the loop never ends (stop it with Ctrl+C / the stop button)."),
        C("Input validation loop", "Ask once before the loop; inside the loop, complain and ask again."),
        C("Sentinel value", "A special input such as q that means 'stop'."),
    ],
    examples=[
        X("Re-prompt until valid", '''
            age = int(input("Enter your age: "))
            while age < 0:
                print("Age can't be negative")
                age = int(input("Enter your age: "))
            print(f"You are {age} years old")
        ''', "The loop only ends once the user types a non-negative number.", stdin=["-1", "-5", "21"]),
        X("Loop until q", '''
            food = input("Enter a food you like (q to quit): ")
            while not food == "q":
                print(f"You like {food}")
                food = input("Enter another food you like (q to quit): ")
            print("bye")
        ''', "`while food != \"q\"` means the same thing.", stdin=["pizza", "sushi", "q"]),
        X("Range check with or", '''
            num = int(input("Enter a # between 1 - 10: "))
            while num < 1 or num > 10:
                print(f"{num} is not valid")
                num = int(input("Enter a # between 1 - 10: "))
            print(f"Your number is {num}")
        ''', "Invalid if it's too small OR too large.", stdin=["0", "100", "5"]),
    ],
    syntax=[S("while condition:\\n    ...", "Repeat while condition is True"), S("while not x == \"q\":", "Repeat until x is q"), S("while n < 1 or n > 10:", "Repeat while out of range")],
    mistakes=[
        M("Not updating the variable inside the loop → infinite loop.", "Re-prompt (or change the variable) inside the body.",
          'name = input("Name: ")\nwhile name == "":\n    print("You did not enter your name")   # never asks again!'),
        M("Using and for an out-of-range check.", "num < 1 and num > 10 can never be True. Use or."),
        M("Asking only inside the loop and using the variable before it exists.", "Ask once before the loop so the condition has something to test (or use while True + break, lesson 17)."),
    ],
    guided=[G("Keep asking for a password until it equals \"python\", then print `Access granted`.",
              'password = input("Password: ")\nwhile password ___ "python":\n    print("Wrong")\n    password = ___\nprint("Access granted")',
              'password = input("Password: ")\nwhile password != "python":\n    print("Wrong")\n    password = input("Password: ")\nprint("Access granted")',
              "Loop while it's NOT equal, and ask again inside the loop.", stdin=["java", "python"])],
    check=[
        Q("predict", "What is printed?", "3\n2\n1\nLift off", 'n = 3\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("Lift off")'),
        Q("debug", "Why does this run forever?", "count never changes inside the loop. Add count += 1.", 'count = 0\nwhile count < 3:\n    print("hi")'),
        Q("concept", "When is a while loop a better choice than a for loop?", "When you don't know in advance how many repetitions you need (e.g. until the user enters valid input)."),
    ],
    takeaways=["while repeats as long as its condition is True.", "Something inside the loop must eventually make it False.", "Pattern: ask → while invalid: complain + ask again."],
    cards=[
        Card("predict", "What is printed?", "1\n2\n3", "i = 1\nwhile i <= 3:\n    print(i)\n    i += 1"),
        Card("debug", "Why is this an infinite loop?", "name is never re-assigned inside the loop, so the condition never changes.", 'name = ""\nwhile name == "":\n    print("Enter your name!")'),
        Card("concept", "What is a sentinel value?", "A special input (like q) that tells a loop to stop."),
        Card("apply", "Write the loop condition for 'keep asking while the number is outside 1–10'.", "while num < 1 or num > 10:"),
        Card("explain", "Why ask for input once BEFORE the validation loop?", "The loop condition needs a value to test. The first ask provides it; the loop only runs if that value is invalid."),
    ],
    exercises=[
        E("beginner", "Non-empty name",
          objective="Re-prompt until valid input.",
          prompt="Ask for a name. While it's empty, print `You did not enter your name` and ask again. Then print `Hello <name>`.",
          example_in="\n\nBro", example_out="You did not enter your name\nYou did not enter your name\nHello Bro",
          starter='name = input("Enter your name: ")\n', hints=['while name == "":', "Ask again inside the loop.", 'print(f"Hello {name}") after the loop'],
          tests=[T(stdin=["", "", "Bro"], expect=["You did not enter your name", "You did not enter your name", "Hello Bro"]),
                 T(stdin=["Ada"], expect=["Hello Ada"], absent=["did not"])],
          solution='name = input("Enter your name: ")\nwhile name == "":\n    print("You did not enter your name")\n    name = input("Enter your name: ")\nprint(f"Hello {name}")',
          explain="If the first answer is valid, the loop body never runs. Each time it does run, it asks again so the condition can change."),
        E("intermediate", "Number in range",
          objective="Use or in a validation loop.",
          prompt="Ask for a number between 1 and 10. While it's out of range print `<n> is not valid` and ask again. Then print `Your number is <n>`.",
          example_in="0\n100\n5", example_out="0 is not valid\n100 is not valid\nYour number is 5",
          starter="", hints=["Out of range = too small OR too big.", "while num < 1 or num > 10:", "Convert each answer with int()."],
          tests=[T(stdin=["0", "100", "5"], expect=["0 is not valid", "100 is not valid", "Your number is 5"]), T(stdin=["10"], expect=["Your number is 10"], absent=["not valid"]),
                 T(stdin=["-3", "1"], expect=["-3 is not valid", "Your number is 1"])],
          solution='num = int(input("Enter a # between 1 - 10: "))\nwhile num < 1 or num > 10:\n    print(f"{num} is not valid")\n    num = int(input("Enter a # between 1 - 10: "))\nprint(f"Your number is {num}")',
          explain="Boundary tests (1 and 10) make sure valid edge values are accepted on the first try."),
        E("problem", "Running total",
          objective="Accumulate values until a sentinel.",
          prompt="Ask for numbers one at a time until the user types `q`. Then print `Total: <sum>` and `Count: <how many numbers>`.",
          example_in="5\n10\n2.5\nq", example_out="Total: 17.5\nCount: 3",
          starter="", hints=["Keep total = 0 and count = 0 before the loop.", "Read as text first so you can compare with q, then float() it inside the loop.", "while entry != \"q\": total += float(entry); count += 1; entry = input(...)"],
          tests=[T(stdin=["5", "10", "2.5", "q"], expect=["Total: 17.5", "Count: 3"]), T(stdin=["q"], expect=["Total: 0", "Count: 0"])],
          solution='total = 0\ncount = 0\nentry = input("Number (q to quit): ")\nwhile entry != "q":\n    total += float(entry)\n    count += 1\n    entry = input("Number (q to quit): ")\nprint(f"Total: {total}")\nprint(f"Count: {count}")',
          explain="The input stays a string until you know it isn't the sentinel; only then is it converted and added. Accumulator variables start at 0 before the loop."),
        E("challenge", "Doubling until a target",
          objective="Use a while loop whose number of iterations is computed, not typed.",
          prompt="""
              Ask for a starting amount and a target (floats). Each year the amount doubles.
              Print `Years: <n>` — how many doublings are needed to reach at least the target.
              If start >= target, the answer is 0.
          """,
          example_in="100\n1000", example_out="Years: 4",
          starter="", hints=["Loop while amount < target.", "Inside: amount *= 2 and years += 1.", "100 → 200 → 400 → 800 → 1600: four doublings."],
          tests=[T(stdin=["100", "1000"], expect=["Years: 4"]), T(stdin=["5", "5"], expect=["Years: 0"]), T(stdin=["1", "1024"], expect=["Years: 10"])],
          solution='amount = float(input("Start: "))\ntarget = float(input("Target: "))\nyears = 0\nwhile amount < target:\n    amount *= 2\n    years += 1\nprint(f"Years: {years}")',
          explain="The loop count isn't known in advance — it depends on the numbers — which is precisely when while beats for."),
    ],
)

# ---------------------------------------------------------------- 017
lesson(
    17,
    summary="""
        Compound interest calculator: validate principal, rate and time with while loops
        (re-prompting while <= 0), compute total = principal * pow(1 + rate / 100, time) and print
        it with :.2f. Then a variant that allows zeros: starting variables at 0 means `while x < 0`
        never runs, so the video switches to `while True:` with an if/else that `break`s.
    """,
    objectives=[
        "Validate several inputs with while loops",
        "Use while True with break",
        "Apply the compound-interest formula",
        "Explain why a while condition that's False at the start never runs",
    ],
    why="""
        Money calculations need clean input. This project shows two styles of validation loop and
        the subtle bug where a loop never starts because of how variables are initialised.
    """,
    concepts=[
        C("Compound interest", "total = principal × (1 + rate/100) ^ years."),
        C("Pre-test loop", "while principal <= 0: runs only if the condition is True at the start — initialising principal = 0 makes it run."),
        C("while True + break", "Loop forever and explicitly break out when the input is valid; the condition can't be False 'too early'."),
        C("break", "Immediately exits the innermost loop."),
    ],
    examples=[
        X("Compound interest with while True", '''
            while True:
                principal = float(input("Enter the principal amount: "))
                if principal < 0:
                    print("Principal can't be less than zero")
                else:
                    break
            while True:
                rate = float(input("Enter the interest rate: "))
                if rate < 0:
                    print("Interest rate can't be less than zero")
                else:
                    break
            while True:
                time = int(input("Enter the time in years: "))
                if time < 0:
                    print("Time can't be less than zero")
                else:
                    break
            total = principal * pow((1 + rate / 100), time)
            print(f"Balance after {time} year/s: ${total:.2f}")
        ''', "1000, 10, 1 → $1100.00. Zeros are allowed in this version.", stdin=["-5", "1000", "10", "1"]),
    ],
    syntax=[S("while True:\\n    ...\\n    break", "Loop until explicitly broken"), S("pow(1 + r / 100, t)", "Growth factor over t years")],
    mistakes=[
        M("Initialising principal = 0 and using `while principal < 0:`.", "The condition is False immediately, so the user is never asked. Use while True + break, or ask before the loop."),
        M("Forgetting break in while True.", "Without a break (or return) the loop runs forever."),
        M("Using the rate as 10 instead of 0.10.", "Divide a percentage by 100 inside the formula."),
    ],
    guided=[G("Loop until the user types a positive number, then print it.", 'while True:\n    n = float(input("Positive number: "))\n    if n > 0:\n        ___\n    print("Try again")\nprint(n)',
              'while True:\n    n = float(input("Positive number: "))\n    if n > 0:\n        break\n    print("Try again")\nprint(n)', "Which keyword leaves the loop?", stdin=["-1", "3"])],
    check=[
        Q("predict", "How many times is 'ask' printed?", "0 — the condition 0 < 0 is False at the start.", 'x = 0\nwhile x < 0:\n    print("ask")'),
        Q("predict", "What is printed?", "1100.00", 'print(f"{1000 * pow(1 + 10 / 100, 1):.2f}")'),
        Q("concept", "Why might you prefer while True + break for input validation?", "You don't need a 'fake' starting value, and the exit point is explicit right where the input is checked."),
    ],
    takeaways=["Compound interest: P × (1 + r/100)^t.", "A while loop whose condition starts False never runs.", "while True + break = validate, then leave."],
    cards=[
        Card("predict", "What is printed?", "Nothing — the loop body never runs because 0 < 0 is False.", 'principal = 0\nwhile principal < 0:\n    principal = float(input("P: "))\nprint("x" * principal)'),
        Card("concept", "What does break do?", "Immediately exits the innermost loop; execution continues after it."),
        Card("syntax", "Compound interest formula in Python.", "total = principal * pow(1 + rate / 100, years)"),
        Card("debug", "This loop never ends. Why?", "There's no break when the input is valid.", 'while True:\n    n = int(input())\n    if n < 0:\n        print("negative")'),
        Card("apply", "You want to allow 0 but reject negatives. Which condition do you re-prompt on?", "while value < 0 (or in while True: if value < 0: complain; else: break)."),
    ],
    exercises=[
        E("beginner", "Compound interest",
          objective="Implement the formula with validated inputs.",
          prompt="""
              Ask for principal, rate (%) and years. Re-prompt each one while it is <= 0, printing
              `Must be greater than zero`. Then print `Balance after <t> year/s: $<total:.2f>`.
          """,
          example_in="1000\n10\n1", example_out="Balance after 1 year/s: $1100.00",
          starter="", hints=["Ask first, then while value <= 0: complain and ask again.", "Years is an int.", "total = principal * pow(1 + rate / 100, years)"],
          tests=[T(stdin=["1000", "10", "1"], expect=["Balance after 1 year/s: $1100.00"]),
                 T(stdin=["-5", "500", "0", "7", "2"], expect=["Must be greater than zero", "Must be greater than zero", "Balance after 2 year/s: $572.45"])],
          solution='principal = float(input("Principal: "))\nwhile principal <= 0:\n    print("Must be greater than zero")\n    principal = float(input("Principal: "))\nrate = float(input("Rate: "))\nwhile rate <= 0:\n    print("Must be greater than zero")\n    rate = float(input("Rate: "))\nyears = int(input("Years: "))\nwhile years <= 0:\n    print("Must be greater than zero")\n    years = int(input("Years: "))\ntotal = principal * pow(1 + rate / 100, years)\nprint(f"Balance after {years} year/s: ${total:.2f}")',
          explain="Each input has its own validation loop. Dividing rate by 100 turns 7 into 0.07; pow applies it once per year."),
        E("intermediate", "Zero allowed",
          objective="Use while True + break so 0 is accepted.",
          prompt="Same program, but 0 is allowed; only negatives are rejected with `Can't be negative`. Use while True and break.",
          example_in="0\n5\n3", example_out="Balance after 3 year/s: $0.00",
          starter="", hints=["while True:\n    value = ...\n    if value < 0: print(...)\n    else: break", "Three such loops.", "Same formula."],
          tests=[T(stdin=["0", "5", "3"], expect=["Balance after 3 year/s: $0.00"]), T(stdin=["1000", "-1", "0", "4"], expect=["Can't be negative", "Balance after 4 year/s: $1000.00"])],
          solution='while True:\n    principal = float(input("Principal: "))\n    if principal < 0:\n        print("Can\'t be negative")\n    else:\n        break\nwhile True:\n    rate = float(input("Rate: "))\n    if rate < 0:\n        print("Can\'t be negative")\n    else:\n        break\nwhile True:\n    years = int(input("Years: "))\n    if years < 0:\n        print("Can\'t be negative")\n    else:\n        break\ntotal = principal * pow(1 + rate / 100, years)\nprint(f"Balance after {years} year/s: ${total:.2f}")',
          explain="while True can't fail its condition early, so every input is always asked at least once; break is the only exit, placed exactly where the value is known to be valid."),
        E("problem", "Year-by-year table",
          objective="Use a loop to show intermediate results.",
          prompt="""
              Ask for principal, rate and years (assume valid). Print the balance at the end of
              each year: `Year 1: $<x:.2f>` … then `Final: $<x:.2f>`.
          """,
          example_in="1000\n10\n3", example_out="Year 1: $1100.00\nYear 2: $1210.00\nYear 3: $1331.00\nFinal: $1331.00",
          starter="", hints=["Keep a balance variable and a year counter.", "while year < years: balance *= 1 + rate / 100", "Print inside the loop after updating."],
          tests=[T(stdin=["1000", "10", "3"], expect=["Year 1: $1100.00", "Year 2: $1210.00", "Year 3: $1331.00", "Final: $1331.00"]),
                 T(stdin=["200", "5", "1"], expect=["Year 1: $210.00", "Final: $210.00"])],
          solution='balance = float(input("Principal: "))\nrate = float(input("Rate: "))\nyears = int(input("Years: "))\nyear = 0\nwhile year < years:\n    balance *= 1 + rate / 100\n    year += 1\n    print(f"Year {year}: ${balance:.2f}")\nprint(f"Final: ${balance:.2f}")',
          explain="Multiplying once per iteration is exactly what pow(1 + r, t) does in one step — the loop just lets you see each step."),
        E("challenge", "Savings goal",
          objective="Invert the formula with a loop instead of algebra.",
          prompt="""
              Ask for principal, rate (%) and a goal amount. Print `Years needed: <n>` — the
              smallest whole number of years for the balance to reach at least the goal.
          """,
          example_in="1000\n10\n2000", example_out="Years needed: 8",
          starter="", hints=["Like the doubling challenge from lesson 16.", "while balance < goal: grow one year, count it.", "1000 × 1.1^7 ≈ 1948.7 (not enough), ×1.1^8 ≈ 2143.6"],
          tests=[T(stdin=["1000", "10", "2000"], expect=["Years needed: 8"]), T(stdin=["500", "5", "500"], expect=["Years needed: 0"]), T(stdin=["100", "100", "800"], expect=["Years needed: 3"])],
          solution='balance = float(input("Principal: "))\nrate = float(input("Rate: "))\ngoal = float(input("Goal: "))\nyears = 0\nwhile balance < goal:\n    balance *= 1 + rate / 100\n    years += 1\nprint(f"Years needed: {years}")',
          explain="Solving for t algebraically needs logarithms; a loop that simulates year by year gets the same answer with tools you already know."),
    ],
)
