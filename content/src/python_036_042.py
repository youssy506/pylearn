from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 036
lesson(
    36,
    summary="""
        An iterable is any object or collection that can return its elements one at a time, so it can be
        looped over. The video loops over a list (with a descriptive loop variable), walks it backwards with
        reversed(), changes print's line ending with end=, then iterates a tuple, a set (and shows that
        reversed() on a set raises TypeError), the characters of a string, and a dictionary: plain iteration
        gives the keys, .values() gives the values and .items() gives key/value pairs.
    """,
    objectives=[
        "Define an iterable and name the built-in ones: list, tuple, set, string, dict",
        "Loop over each kind of iterable with a descriptive loop variable",
        "Use reversed() and know that sets can't be reversed",
        "Control line endings with print(..., end=...)",
        "Choose between iterating a dict directly, .values() and .items()",
    ],
    why="""
        Almost every program processes collections: lines of a file, rows of data, letters of a word.
        Knowing that one `for` loop works on *all* iterables, and what each one hands you (a dict
        gives keys!), saves you from a whole class of bugs.
    """,
    terms=["iterable", "iterate", "reversed()", "end=", "keys()", "values()", "items()"],
    concepts=[
        C("Iterable", "Any object that can give you its elements one at a time. If you can write `for x in thing:`, thing is iterable."),
        C("Loop variable", "The temporary name each element gets during the loop. Name it for what it holds: `for number in numbers`, `for fruit in fruits`, not `blah`."),
        C("reversed(iterable)", "Walks a sequence from the end. Works on lists, tuples and strings. Sets have no order, so `reversed(a_set)` raises TypeError."),
        C("print(..., end=...)", "print() normally ends with a newline. `end=\" \"` (or \"-\", or \" - \") puts something else there, so values stay on one line."),
        C("Iterating a dict", "`for key in d` gives the **keys** only. `d.values()` gives the values. `d.items()` gives (key, value) pairs you unpack: `for key, value in d.items()`."),
    ],
    examples=[
        X("Lists, reversed() and end=", '''
            numbers = [1, 2, 3, 4, 5]

            for number in numbers:
                print(number, end=" ")
            print()

            for number in reversed(numbers):
                print(number, end=" - ")
        ''', "The first loop prints `1 2 3 4 5 ` on one line. `print()` with nothing moves to a new line. The second loop counts down with ` - ` after each number."),
        X("Strings are iterable too", '''
            name = "Bro Code"

            for character in name:
                print(character, end=" ")
        ''', "A string hands you one character at a time, including the space."),
        X("Three ways to loop over a dictionary", '''
            my_dictionary = {"A": 1, "B": 2, "C": 3}

            for key in my_dictionary:
                print(key)

            for value in my_dictionary.values():
                print(value)

            for key, value in my_dictionary.items():
                print(f"{key} = {value}")
        ''', "Plain iteration gives keys (A B C), `.values()` gives 1 2 3, and `.items()` gives both, which we unpack into two loop variables separated by a comma."),
    ],
    syntax=[
        S("for item in iterable:", "Run the body once per element"),
        S("reversed(sequence)", "Iterate a list/tuple/string backwards"),
        S('print(x, end=" ")', "Print without moving to a new line"),
        S("for key in d:", "Loop over a dict's keys"),
        S("for value in d.values():", "Loop over a dict's values"),
        S("for key, value in d.items():", "Loop over key/value pairs"),
    ],
    mistakes=[
        M("Expecting a dictionary loop to give values.", "Looping over a dict gives its keys. Use .values() or .items().",
          'grades = {"Sandy": "A"}\nfor grade in grades:\n    print(grade)   # prints Sandy, not A'),
        M("Calling reversed() on a set.", "Sets are unordered, so there is no 'backwards'. Convert first, e.g. sorted(my_set, reverse=True).",
          'fruits = {"apple", "banana"}\nfor fruit in reversed(fruits):   # TypeError\n    print(fruit)'),
        M("Using .items() with only one loop variable.", "Each item is a (key, value) pair. Unpack both: `for key, value in d.items():`.",
          'for pair in d.items():\n    print(pair)   # prints tuples like (\'A\', 1)'),
        M("Meaningless loop variable names.", "`for blah in numbers` works but hides intent. Use the singular of the collection: number, fruit, student."),
    ],
    accuracy=[
        "The order you see when looping over a set of strings can change between runs of the program, because sets don't keep any order. Lists, tuples, strings and dicts (Python 3.7+) keep their order.",
        "`.items()` returns (key, value) tuples. `for key, value in ...` is tuple unpacking, the same as `key, value = ('A', 1)`.",
    ],
    guided=[
        G("Print each key and value of `prices` as `apple costs 0.5`, one per line.",
          'prices = {"apple": 0.5, "banana": 0.25}\n\nfor ___, ___ in prices.___():\n    print(f"{item} costs {price}")',
          'prices = {"apple": 0.5, "banana": 0.25}\n\nfor item, price in prices.items():\n    print(f"{item} costs {price}")',
          "You need both the key and the value, so use the method that returns pairs, and two loop variables named item and price."),
    ],
    check=[
        Q("predict", "What is printed?", "c b a", 'for letter in reversed("abc"):\n    print(letter, end=" ")'),
        Q("predict", "What is printed?", "x\ny", 'd = {"x": 10, "y": 20}\nfor k in d:\n    print(k)'),
        Q("debug", "This raises TypeError. Why, and how could you fix it?",
          "Sets have no order so they can't be reversed. Use sorted(nums, reverse=True), or convert to a list first.",
          "nums = {3, 1, 2}\nfor n in reversed(nums):\n    print(n)"),
    ],
    takeaways=[
        "An iterable gives its elements one at a time; `for` works on all of them.",
        "reversed() works on lists, tuples and strings, but not sets.",
        "`end=` replaces print's newline.",
        "Dicts: plain loop → keys, `.values()` → values, `.items()` → (key, value) pairs.",
    ],
    cards=[
        Card("concept", "What makes an object 'iterable'?", "It can return its elements one at a time, so you can loop over it with `for`."),
        Card("predict", "What is printed?", "1-2-3-", 'for n in [1, 2, 3]:\n    print(n, end="-")'),
        Card("predict", "What is printed?", "A = 1\nB = 2", 'd = {"A": 1, "B": 2}\nfor key, value in d.items():\n    print(f"{key} = {value}")'),
        Card("debug", "Why does this print the names instead of the grades?", "Looping over a dict gives its keys. Use grades.values() for the grades (or .items() for both).",
             'grades = {"Sandy": "A", "Patrick": "D"}\nfor grade in grades:\n    print(grade)'),
        Card("explain", "Why can't you call reversed() on a set?", "A set has no defined order, so 'backwards' has no meaning. reversed() needs a sequence with positions (list, tuple, string)."),
        Card("apply", "You want to print every character of a word on one line separated by spaces. What do you write?",
             'for character in word:\n    print(character, end=" ")'),
    ],
    exercises=[
        E("beginner", "Countdown on one line",
          objective="Use reversed() and end= together.",
          prompt="""
              Given `numbers = [1, 2, 3, 4, 5]`, print the numbers backwards on ONE line separated by spaces:

                  5 4 3 2 1
          """,
          example_in="(no input)", example_out="5 4 3 2 1",
          starter="numbers = [1, 2, 3, 4, 5]\n\nfor number in numbers:\n    print(number)\n",
          hints=["Two changes: the order and the line ending.",
                 "Wrap the list in reversed(...) and give print an end= argument.",
                 'for number in reversed(numbers):\n    print(number, end=" ")'],
          tests=[T(expect=["5 4 3 2 1"], name="prints 5 4 3 2 1 on one line")],
          solution='numbers = [1, 2, 3, 4, 5]\n\nfor number in reversed(numbers):\n    print(number, end=" ")',
          explain="reversed() hands the loop the elements from last to first, and end=\" \" replaces each newline with a space so everything stays on one line."),
        E("intermediate", "Spell it out",
          objective="Iterate over a string read from the user.",
          prompt="""
              Ask for a word and print its letters on one line separated by spaces.
          """,
          example_in="Python", example_out="P y t h o n",
          starter='word = input("Enter a word: ")\n',
          hints=["A string is iterable: `for letter in word:`.",
                 'Use print(letter, end=" ").'],
          tests=[T(stdin=["Python"], expect=["P y t h o n"]), T(stdin=["Bro"], expect=["B r o"], absent=["Bro"])],
          solution='word = input("Enter a word: ")\n\nfor letter in word:\n    print(letter, end=" ")',
          explain="Looping over a string gives one character per iteration; end=\" \" puts a space after each instead of a newline."),
        E("problem", "Grade report",
          objective="Use .items() and .values() on a dictionary.",
          prompt="""
              Using the `grades` dictionary in the starter:

              1. print each student and grade as `Sandy: 90`, one per line
              2. then print the average grade as `Average: 77.5`

              Use .items() for step 1 and .values() for step 2.
          """,
          example_in="(no input)", example_out="Sandy: 90\nSquidward: 80\nSpongeBob: 75\nPatrick: 65\nAverage: 77.5",
          starter='grades = {"Sandy": 90, "Squidward": 80, "SpongeBob": 75, "Patrick": 65}\n',
          hints=["`for student, grade in grades.items():` gives you both parts.",
                 "Add up the values in a second loop over grades.values(), then divide by len(grades).",
                 'total = 0\nfor grade in grades.values():\n    total += grade\nprint(f"Average: {total / len(grades)}")'],
          tests=[T(expect=["Sandy: 90", "Squidward: 80", "SpongeBob: 75", "Patrick: 65", "Average: 77.5"]),
                 T(check="len(grades) == 4", name="grades dictionary unchanged")],
          solution='grades = {"Sandy": 90, "Squidward": 80, "SpongeBob": 75, "Patrick": 65}\n\nfor student, grade in grades.items():\n    print(f"{student}: {grade}")\n\ntotal = 0\nfor grade in grades.values():\n    total += grade\nprint(f"Average: {total / len(grades)}")',
          explain=".items() yields (key, value) pairs we unpack into student and grade. .values() gives just the numbers to add up; len() of a dict counts its keys. (sum(grades.values()) is a shortcut you'll meet later.)"),
        E("challenge", "Reverse anything",
          objective="Handle the one built-in iterable that reversed() rejects.",
          prompt="""
              Write a function `reverse_items(collection)` that returns a **list** of the items in reverse order.

              - lists, tuples and strings: simply reverse them
              - sets have no order, so for a set return its items sorted from largest to smallest

              `reverse_items([1, 2, 3])` → `[3, 2, 1]`, `reverse_items("abc")` → `['c', 'b', 'a']`,
              `reverse_items({3, 1, 2})` → `[3, 2, 1]`
          """,
          example_in="reverse_items((1, 2))", example_out="[2, 1]",
          starter="def reverse_items(collection):\n    return list(reversed(collection))\n",
          hints=["The starter works for everything except sets. What error does a set give?",
                 "Check the type first: `if type(collection) == set:` (or isinstance(collection, set)).",
                 "For a set: `return sorted(collection, reverse=True)`."],
          tests=[T(check="reverse_items([1, 2, 3]) == [3, 2, 1]", name="list"),
                 T(check="reverse_items('abc') == ['c', 'b', 'a']", name="string"),
                 T(check="reverse_items((1, 2)) == [2, 1]", name="tuple"),
                 T(check="reverse_items({3, 1, 2}) == [3, 2, 1]", name="set")],
          solution="def reverse_items(collection):\n    if isinstance(collection, set):\n        return sorted(collection, reverse=True)\n    return list(reversed(collection))",
          explain="reversed() needs positions, which sets don't have, so it raises TypeError. Sorting gives the set an order we can control; reverse=True sorts from largest to smallest. list() turns the reversed iterator into a real list."),
    ],
)

# ---------------------------------------------------------------- 037
lesson(
    37,
    summary="""
        The membership operators `in` and `not in` test whether a value is found in a sequence (string, list,
        tuple, set or dictionary) and return True or False. Examples: guessing a letter of a secret word
        ("APPLE"; the check is case-sensitive), searching a set of students, looking up a student's grade in a
        dictionary (`in` checks the keys, then grades[student] gets the value), and a simple email check
        that needs both "@" and "." in the string.
    """,
    objectives=[
        "Use `in` and `not in` to get a Boolean",
        "Apply membership tests to strings, lists, tuples, sets and dictionaries",
        "Know that `in` on a dictionary checks keys, not values",
        "Combine membership tests with `and`/`or`",
    ],
    why="""
        "Is this thing in that collection?" is one of the most common questions a program asks:
        is the letter in the word, is the username taken, is the item in the cart. `in` answers it
        in one readable expression.
    """,
    terms=["membership operator", "in", "not in", "case-sensitive"],
    concepts=[
        C("in", "`value in sequence` is True if value is found in the sequence, otherwise False."),
        C("not in", "The opposite: True when the value is NOT found. `x not in s` reads better than `not x in s`."),
        C("Strings", "`\"A\" in \"APPLE\"` checks for a substring. It's case-sensitive: `\"a\" in \"APPLE\"` is False."),
        C("Dictionaries", "`key in my_dict` checks the **keys**. To check values use `value in my_dict.values()`. Once you know a key exists, `my_dict[key]` gets its value."),
    ],
    examples=[
        X("Guess a letter", '''
            word = "APPLE"
            letter = input("Guess a letter in the secret word: ")

            if letter in word:
                print(f"There is a {letter}")
            else:
                print(f"{letter} was not found")
        ''', "Try A and then a lowercase a: membership tests are case-sensitive.", stdin=["A"]),
        X("Look up a grade only if the student exists", '''
            grades = {"Sandy": "A", "Squidward": "B", "SpongeBob": "C", "Patrick": "D"}
            student = input("Enter the name of a student: ")

            if student in grades:
                print(f"{student}'s grade is {grades[student]}")
            else:
                print(f"{student} was not found")
        ''', "`in` checks the keys. Checking first avoids a KeyError for unknown names like Larry.", stdin=["Patrick"]),
        X("Two conditions at once", '''
            email = "brocode@gmail.com"

            if "@" in email and "." in email:
                print("Valid email")
            else:
                print("Invalid email")
        ''', "Both membership tests must be True. (Real email validation is much more complicated; this is just a sanity check.)"),
    ],
    syntax=[
        S("x in sequence", "True if x is found"),
        S("x not in sequence", "True if x is NOT found"),
        S("key in my_dict", "Checks the dictionary's keys"),
        S("value in my_dict.values()", "Checks the dictionary's values"),
    ],
    mistakes=[
        M("Forgetting that string checks are case-sensitive.", "Normalise first, e.g. letter.upper() in word.",
          'word = "APPLE"\nprint("a" in word)   # False'),
        M("Expecting `in` on a dict to search values.", "It searches keys. Use .values() to search values.",
          'grades = {"Sandy": "A"}\nprint("A" in grades)   # False: "A" is a value, not a key'),
        M("Writing `if letter in word == True`.", "`in` already gives a Boolean; comparing chains oddly. Write `if letter in word:`."),
    ],
    accuracy=[
        "`x in a_list` checks items one by one (slower for big lists); `x in a_set` or `x in a_dict` uses hashing and stays fast however big the collection is.",
        "Checking `\"@\" in email and \".\" in email` is only a rough check; real email validation needs much more.",
    ],
    guided=[
        G("Print `Squidward is a student` if the typed name is in `students`, otherwise `Squidward was not found`.",
          'students = ["SpongeBob", "Patrick", "Sandy"]\nstudent = input("Enter the name of a student: ")\n\nif student ___ students:\n    print(f"{student} is a student")\nelse:\n    print(f"{student} was not found")',
          'students = ["SpongeBob", "Patrick", "Sandy"]\nstudent = input("Enter the name of a student: ")\n\nif student in students:\n    print(f"{student} is a student")\nelse:\n    print(f"{student} was not found")',
          "Which operator tests membership?", stdin=["Squidward"]),
    ],
    check=[
        Q("predict", "What is printed?", "True\nFalse", 'print("P" in "APPLE")\nprint("p" in "APPLE")'),
        Q("predict", "What is printed?", "False\nTrue", 'd = {"Sandy": "A"}\nprint("A" in d)\nprint("A" in d.values())'),
        Q("concept", "When would you prefer `not in` over `in`?", "When the interesting case is absence, e.g. `if username not in taken: register()`. It avoids an empty if-branch or a confusing `not (x in y)`."),
    ],
    takeaways=[
        "`in` / `not in` return True or False.",
        "They work on strings, lists, tuples, sets and dicts.",
        "On a dict, `in` checks keys.",
        "String checks are case-sensitive.",
    ],
    cards=[
        Card("syntax", "Test whether the variable name is NOT in the list banned.", "if name not in banned:"),
        Card("predict", "What is printed?", "True", 'print("ell" in "Hello")'),
        Card("predict", "What is printed?", "False", 'print(3 in {"a": 3})'),
        Card("debug", "Why does guessing 'e' say not found?", 'The word is uppercase and `in` is case-sensitive. Use letter.upper() in word.', 'word = "APPLE"\nletter = "e"\nprint(letter in word)'),
        Card("explain", "Why check `if student in grades:` before using grades[student]?", "If the key doesn't exist, grades[student] raises KeyError. The membership test lets you handle unknown names gracefully."),
        Card("apply", "How do you check that a password contains at least one '!' and no spaces?", 'if "!" in password and " " not in password:'),
    ],
    exercises=[
        E("beginner", "Secret letter",
          objective="Use `in` on a string.",
          prompt="""
              The secret word is `APPLE`. Ask the user to guess a letter. Print `There is a A` if the letter is
              in the word, otherwise `Z was not found` (using the letter they typed).
          """,
          example_in="A", example_out="There is a A",
          starter='word = "APPLE"\nletter = input("Guess a letter: ")\n',
          hints=["`if letter in word:` is True when the letter is found.",
                 'Use f-strings: f"There is a {letter}" and f"{letter} was not found".'],
          tests=[T(stdin=["A"], expect=["There is a A"], absent=["not found"]),
                 T(stdin=["Z"], expect=["Z was not found"], absent=["There is"]),
                 T(stdin=["P"], expect=["There is a P"])],
          solution='word = "APPLE"\nletter = input("Guess a letter: ")\n\nif letter in word:\n    print(f"There is a {letter}")\nelse:\n    print(f"{letter} was not found")',
          explain="`letter in word` checks whether the one-character string appears anywhere in word and gives True or False for the if statement."),
        E("intermediate", "Grade book lookup",
          objective="Use `in` on a dictionary, then read the value.",
          prompt="""
              Using the `grades` dictionary, ask for a student's name. If the student exists print
              `Sandy's grade is A`, otherwise print `Larry was not found`.
          """,
          example_in="Sandy", example_out="Sandy's grade is A",
          starter='grades = {"Sandy": "A", "Squidward": "B", "SpongeBob": "C", "Patrick": "D"}\nstudent = input("Enter the name of a student: ")\n\nprint(f"{student}\'s grade is {grades[student]}")\n',
          hints=["The starter crashes with KeyError for unknown students. Check first.",
                 "`if student in grades:` checks the keys.",
                 "Put the existing print inside the if, and add an else that prints the 'not found' message."],
          tests=[T(stdin=["Sandy"], expect=["Sandy's grade is A"]),
                 T(stdin=["Patrick"], expect=["Patrick's grade is D"]),
                 T(stdin=["Larry"], expect=["Larry was not found"])],
          solution='grades = {"Sandy": "A", "Squidward": "B", "SpongeBob": "C", "Patrick": "D"}\nstudent = input("Enter the name of a student: ")\n\nif student in grades:\n    print(f"{student}\'s grade is {grades[student]}")\nelse:\n    print(f"{student} was not found")',
          explain="`student in grades` asks whether the name is one of the dictionary's keys. Only then is grades[student] safe; otherwise we print a friendly message instead of crashing."),
        E("problem", "Better email check",
          objective="Combine several membership tests.",
          prompt="""
              Ask for an email address. Print `Valid email` only if it contains `@`, contains `.`, and does
              **not** contain a space. Otherwise print `Invalid email`.
          """,
          example_in="bro code@gmail.com", example_out="Invalid email",
          starter='email = input("Enter your email: ")\n\nif "@" in email:\n    print("Valid email")\nelse:\n    print("Invalid email")\n',
          hints=["You need three conditions joined with `and`.",
                 'The third uses `not in`: " " not in email.',
                 'if "@" in email and "." in email and " " not in email:'],
          tests=[T(stdin=["brocode@gmail.com"], expect=["Valid email"]),
                 T(stdin=["brocode@gmailcom"], expect=["Invalid email"]),
                 T(stdin=["bro code@gmail.com"], expect=["Invalid email"]),
                 T(stdin=["brocode.gmail.com"], expect=["Invalid email"])],
          solution='email = input("Enter your email: ")\n\nif "@" in email and "." in email and " " not in email:\n    print("Valid email")\nelse:\n    print("Invalid email")',
          explain="Each membership test produces a Boolean; `and` requires all three to be True. `not in` expresses the 'no spaces allowed' rule directly."),
        E("challenge", "Letters still to find",
          objective="Use `not in` inside a loop to build a result (hangman preparation).",
          prompt="""
              Write `missing_letters(word, guesses)` that returns a **sorted list** of the different letters in
              `word` that are not in `guesses`.

              `missing_letters("APPLE", {"A", "P"})` → `['E', 'L']`
          """,
          example_in='missing_letters("BANANA", {"A"})', example_out="['B', 'N']",
          starter="def missing_letters(word, guesses):\n    missing = []\n    return missing\n",
          hints=["Loop over each letter in word.",
                 "Add the letter if it's `not in guesses` and also `not in missing` (no duplicates).",
                 "Return sorted(missing)."],
          tests=[T(check="missing_letters('APPLE', {'A', 'P'}) == ['E', 'L']"),
                 T(check="missing_letters('BANANA', {'A'}) == ['B', 'N']"),
                 T(check="missing_letters('HI', {'H', 'I'}) == []", name="all guessed")],
          solution="def missing_letters(word, guesses):\n    missing = []\n    for letter in word:\n        if letter not in guesses and letter not in missing:\n            missing.append(letter)\n    return sorted(missing)",
          explain="Two `not in` checks: one against the guesses (still hidden) and one against our own result (avoid duplicates such as the second P). sorted() returns a new list in alphabetical order."),
    ],
)

# ---------------------------------------------------------------- 038
lesson(
    38,
    summary="""
        A list comprehension is a concise way to create a list: `[expression for value in iterable if condition]`.
        The video first doubles 1–10 with a normal loop and append(), then rewrites it as
        `[x * 2 for x in range(1, 11)]`. It continues with triples and squares, upper-casing strings and taking
        each fruit's first letter (`fruit[0]`), then filters with conditions: positive, negative, even
        (`num % 2 == 0`) and odd numbers, and passing grades (`grade >= 60`).
    """,
    objectives=[
        "Rewrite a for-loop-plus-append as a list comprehension",
        "Read the formula: expression · for value in iterable · optional if condition",
        "Transform items (x * 2, fruit.upper(), fruit[0])",
        "Filter items with a condition",
    ],
    why="""
        Building a new list from an old one, transformed or filtered, is something you'll do constantly.
        Comprehensions say it in one readable line and are what other Python programmers expect to see.
    """,
    terms=["list comprehension", "expression", "filter", "modulus %"],
    concepts=[
        C("The formula", "`[expression for value in iterable if condition]`: for every value, if the condition holds, put expression in the new list."),
        C("Expression", "What goes into the new list: `x * 2`, `fruit.upper()`, `fruit[0]`, or just `num` if you only filter."),
        C("Condition (optional)", "`if num >= 0` keeps only the values that pass. Values that fail are skipped, not replaced."),
        C("Equivalent loop", "`result = []` / `for x in it:` / `if cond:` / `result.append(expr)`, the same thing in four lines."),
    ],
    examples=[
        X("Loop vs comprehension", '''
            doubles = []
            for x in range(1, 11):
                doubles.append(x * 2)
            print(doubles)

            doubles = [x * 2 for x in range(1, 11)]
            print(doubles)
        ''', "Both build [2, 4, ..., 20]. range(1, 11) stops before 11."),
        X("Transforming strings", '''
            fruits = ["apple", "orange", "banana", "coconut"]
            fruits = [fruit.upper() for fruit in fruits]
            print(fruits)

            fruit_chars = [fruit[0] for fruit in fruits]
            print(fruit_chars)
        ''', "The expression can call methods or index into each item."),
        X("Filtering with a condition", '''
            numbers = [1, -2, 3, -4, 5, -6, 8, -7]
            positive_nums = [num for num in numbers if num >= 0]
            even_nums = [num for num in numbers if num % 2 == 0]
            print(positive_nums)
            print(even_nums)

            grades = [85, 42, 79, 90, 56, 61, 30]
            passing_grades = [grade for grade in grades if grade >= 60]
            print(passing_grades)
        ''', "When you only filter, the expression is just the value itself (num, grade)."),
    ],
    syntax=[
        S("[expr for x in iterable]", "Transform every item"),
        S("[x for x in iterable if cond]", "Keep only items that pass"),
        S("[expr for x in iterable if cond]", "Filter, then transform"),
        S("num % 2 == 0", "Even-number test"),
    ],
    mistakes=[
        M("Putting the condition before `for`.", "The filtering `if` goes at the end: `[x for x in nums if x > 0]`.", "[x if x > 0 for x in nums]   # SyntaxError"),
        M("Off-by-one with range.", "range(1, 10) stops at 9. For 1–10 write range(1, 11)."),
        M("Forgetting to store the result.", "A comprehension creates a NEW list; assign it: `doubles = [...]`."),
    ],
    accuracy=[
        "`[a if cond else b for x in it]` (a conditional expression at the front) is different from filtering: it keeps every item but chooses what to put in. The video only uses the filtering form.",
        "Use a normal loop when the logic needs several steps; comprehensions are for simple transform/filter jobs.",
    ],
    guided=[
        G("Create `squares` containing the squares of 1 to 5 using a comprehension, then print it.",
          "squares = [___ for z in range(1, ___)]\nprint(squares)",
          "squares = [z * z for z in range(1, 6)]\nprint(squares)",
          "The expression multiplies z by itself; range must stop one past 5."),
    ],
    check=[
        Q("predict", "What is printed?", "[1, 9, 25]", "print([n * n for n in [1, 2, 3, 4, 5] if n % 2 == 1])"),
        Q("predict", "What is printed?", "['A', 'B']", 'print([w[0] for w in ["Apple", "Banana"]])'),
        Q("concept", "Rewrite as a loop: `evens = [n for n in nums if n % 2 == 0]`",
          "evens = []\nfor n in nums:\n    if n % 2 == 0:\n        evens.append(n)"),
    ],
    takeaways=[
        "[expression for value in iterable if condition]",
        "The expression transforms; the if filters.",
        "A comprehension builds a new list; assign it to a name.",
    ],
    cards=[
        Card("syntax", "Write a comprehension of the numbers 1–10 tripled.", "[y * 3 for y in range(1, 11)]"),
        Card("predict", "What is printed?", "[2, 4]", "print([n for n in [1, 2, 3, 4] if n % 2 == 0])"),
        Card("predict", "What is printed?", "['HI', 'YO']", 'print([s.upper() for s in ["hi", "yo"]])'),
        Card("debug", "Fix the syntax error.", "The filter goes at the end: [x for x in nums if x > 0]", "positives = [x if x > 0 for x in nums]"),
        Card("explain", "In `[grade for grade in grades if grade >= 60]`, why is the expression just `grade`?", "We aren't changing the values, only choosing which to keep, so each kept grade goes in unchanged."),
        Card("apply", "From a list of words, make a list of only the words longer than 3 letters.", "[word for word in words if len(word) > 3]"),
    ],
    exercises=[
        E("beginner", "Squares 1–10",
          objective="Write your first comprehension.",
          prompt="Use a list comprehension to build the squares of 1 to 10 and print the list.",
          example_in="(no input)", example_out="[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]",
          starter="squares = []\nprint(squares)\n",
          hints=["The iterable is range(1, 11).", "The expression is n * n (or n ** 2).", "squares = [n * n for n in range(1, 11)]"],
          tests=[T(expect=["[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]"]),
                 T(check="squares == [n * n for n in range(1, 11)]", name="list stored in squares")],
          solution="squares = [n * n for n in range(1, 11)]\nprint(squares)",
          explain="For each n from 1 to 10 the expression n * n is placed in the new list."),
        E("intermediate", "Passing grades",
          objective="Filter with a condition.",
          prompt="""
              From `grades = [85, 42, 79, 90, 56, 61, 30]` build `passing_grades` (60 or above) with a
              comprehension and print it.
          """,
          example_in="(no input)", example_out="[85, 79, 90, 61]",
          starter="grades = [85, 42, 79, 90, 56, 61, 30]\n",
          hints=["The condition goes at the end: `if grade >= 60`.", "passing_grades = [grade for grade in grades if grade >= 60]"],
          tests=[T(expect=["[85, 79, 90, 61]"]), T(check="passing_grades == [85, 79, 90, 61]")],
          solution="grades = [85, 42, 79, 90, 56, 61, 30]\npassing_grades = [grade for grade in grades if grade >= 60]\nprint(passing_grades)",
          explain="Only grades for which `grade >= 60` is True are kept; the expression `grade` keeps them unchanged."),
        E("problem", "Split evens and odds",
          objective="Use two comprehensions inside a function.",
          prompt="""
              Write `evens_and_odds(nums)` that returns a tuple `(evens, odds)` of two lists, keeping the original order.

              `evens_and_odds([1, -2, 3, -4, 8, -7])` → `([-2, -4, 8], [1, 3, -7])`
          """,
          example_in="evens_and_odds([1, 2, 3])", example_out="([2], [1, 3])",
          starter="def evens_and_odds(nums):\n    evens = []\n    odds = []\n    return evens, odds\n",
          hints=["Even: num % 2 == 0. Odd: num % 2 == 1 (also True for negative odd numbers in Python, or use != 0).",
                 "evens = [num for num in nums if num % 2 == 0]"],
          tests=[T(check="evens_and_odds([1, -2, 3, -4, 8, -7]) == ([-2, -4, 8], [1, 3, -7])"),
                 T(check="evens_and_odds([]) == ([], [])", name="empty list")],
          solution="def evens_and_odds(nums):\n    evens = [num for num in nums if num % 2 == 0]\n    odds = [num for num in nums if num % 2 != 0]\n    return evens, odds",
          explain="Each comprehension filters the same list with the opposite condition. Returning `evens, odds` returns a tuple of the two lists."),
        E("challenge", "Initials of long words",
          objective="Filter and transform in one comprehension.",
          prompt="""
              Ask for a sentence. Print a list of the **uppercase first letters** of every word longer than 3 letters.

              `the quick brown fox jumps` → `['Q', 'B', 'J']`

              Hint: `sentence.split()` turns a sentence into a list of words.
          """,
          example_in="the quick brown fox jumps", example_out="['Q', 'B', 'J']",
          starter='sentence = input("Enter a sentence: ")\nwords = sentence.split()\n',
          hints=["The iterable is words; the condition is len(word) > 3.",
                 "The expression takes the first letter and makes it uppercase: word[0].upper().",
                 "print([word[0].upper() for word in words if len(word) > 3])"],
          tests=[T(stdin=["the quick brown fox jumps"], expect=["['Q', 'B', 'J']"]),
                 T(stdin=["a big elephant"], expect=["['E']"]),
                 T(stdin=["no way"], expect=["[]"])],
          solution='sentence = input("Enter a sentence: ")\nwords = sentence.split()\nprint([word[0].upper() for word in words if len(word) > 3])',
          explain="The condition filters out short words; the expression then transforms each remaining word into its capitalised first letter."),
    ],
)

# ---------------------------------------------------------------- 039
lesson(
    39,
    summary="""
        A match-case statement (called a switch in other languages) is a cleaner alternative to a long chain of
        elif statements: `match day:` then `case 1: return "Sunday"` and so on, with `case _:` as the wildcard
        that runs when nothing else matches (like else). A second function, is_weekend(day), matches strings and
        then shortens repeated cases with the or-pattern `|`: `case "Saturday" | "Sunday": return True`.
    """,
    objectives=[
        "Replace an if/elif chain with match-case",
        "Use `case _:` as the catch-all",
        "Match numbers and strings",
        "Combine cases with `|`",
    ],
    why="""
        When one value decides between many fixed options (menu choices, commands, status codes), match-case
        lists the options in a way that's easy to scan and hard to get wrong.
    """,
    terms=["match", "case", "wildcard _", "or-pattern |", "switch"],
    concepts=[
        C("match value:", "Starts the statement; each `case` below is compared with value, top to bottom. The first match runs, then the match statement ends."),
        C("case _:", "The wildcard. Matches anything, so it must come last; it plays the role of else."),
        C("case A | B:", "The or-pattern: matches if the value equals A or B. Groups cases with the same result."),
        C("No fall-through", "Unlike switch in C or Java, only one case runs and you don't need `break`."),
    ],
    examples=[
        X("Day number → name", '''
            def day_of_week(day):
                match day:
                    case 1:
                        return "It is Sunday"
                    case 2:
                        return "It is Monday"
                    case 7:
                        return "It is Saturday"
                    case _:
                        return "Not a valid day"

            print(day_of_week(1))
            print(day_of_week("pizza"))
        ''', "The video lists all seven days; three are enough to see the pattern. 'pizza' matches nothing, so the wildcard runs."),
        X("Grouping cases with |", '''
            def is_weekend(day):
                match day:
                    case "Saturday" | "Sunday":
                        return True
                    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
                        return False
                    case _:
                        return False

            print(is_weekend("Sunday"))
            print(is_weekend("Friday"))
        ''', "Seven cases shrink to two (plus the wildcard) thanks to the or-pattern."),
    ],
    syntax=[
        S("match value:", "Start a match statement"),
        S("case 1:", "Run if value == 1"),
        S('case "Sat" | "Sun":', "Run if value equals either"),
        S("case _:", "Catch-all (else)"),
    ],
    mistakes=[
        M("Putting `case _:` first.", "The wildcard matches everything, so cases after it never run (Python reports an error). Keep it last."),
        M("Using `or` instead of `|`.", "Inside a case pattern use `|`. `case \"Sat\" or \"Sun\":` is a syntax error."),
        M("Expecting it to work on Python older than 3.10.", "match-case was added in Python 3.10. Check with `python --version`."),
        M("Trying `case x > 5:`.", "Cases match values/patterns, not comparisons. Use if/elif for ranges (or a guard: `case x if x > 5:`)."),
    ],
    accuracy=[
        "match-case needs Python 3.10 or newer.",
        "A bare name in a case (e.g. `case day_name:`) is a *capture pattern*: it matches anything and assigns the value to that name. To compare against a constant, use literals like 1 or \"Monday\" (or dotted names).",
    ],
    guided=[
        G("Complete `size_name(code)`: S → Small, M → Medium, L → Large, anything else → Unknown.",
          'def size_name(code):\n    match code:\n        case "S":\n            return "Small"\n        case "M":\n            return "Medium"\n        case ___:\n            return "Large"\n        case ___:\n            return "Unknown"\n\nprint(size_name("L"))\nprint(size_name("XL"))',
          'def size_name(code):\n    match code:\n        case "S":\n            return "Small"\n        case "M":\n            return "Medium"\n        case "L":\n            return "Large"\n        case _:\n            return "Unknown"\n\nprint(size_name("L"))\nprint(size_name("XL"))',
          "The third case matches the string \"L\"; the last one is the wildcard."),
    ],
    check=[
        Q("predict", "What is printed?", "medium", 'size = 2\nmatch size:\n    case 1:\n        print("small")\n    case 2 | 3:\n        print("medium")\n    case _:\n        print("other")'),
        Q("concept", "What does `case _:` do and where must it go?", "It's the wildcard that matches anything (like else). It must be the last case."),
        Q("debug", "Why is this a SyntaxError?", "Use the or-pattern `|`, not the keyword `or`: case \"Saturday\" | \"Sunday\":", 'match day:\n    case "Saturday" or "Sunday":\n        print("weekend")'),
    ],
    takeaways=[
        "match-case replaces long if/elif chains that compare one value.",
        "`case _:` is the else; put it last.",
        "`|` combines several values into one case.",
        "Only the first matching case runs; no break needed.",
    ],
    cards=[
        Card("syntax", "What is the wildcard case in a match statement?", "case _:"),
        Card("predict", "What is printed?", "no match", 'x = 5\nmatch x:\n    case 1 | 2:\n        print("small")\n    case _:\n        print("no match")'),
        Card("debug", "Why does this never print 'two'?", "case _ matches everything and comes first. Move it to the end.",
             'match n:\n    case _:\n        print("other")\n    case 2:\n        print("two")'),
        Card("explain", "Why can match-case be clearer than if/elif?", "Each option is listed as a simple value next to its action, without repeating `day ==` every line, so the choices are easy to scan."),
        Card("apply", "Write a case that handles both 'q' and 'quit'.", 'case "q" | "quit":'),
        Card("concept", "Which Python version introduced match-case?", "Python 3.10."),
    ],
    exercises=[
        E("beginner", "Day of the week",
          objective="Write a match statement with a wildcard.",
          prompt="""
              Write `day_of_week(day)` that returns `"Sunday"` for 1, `"Monday"` for 2 … `"Saturday"` for 7,
              and `"Not a valid day"` for anything else. Use match-case.
          """,
          example_in="day_of_week(3)", example_out='"Tuesday"',
          starter='def day_of_week(day):\n    if day == 1:\n        return "Sunday"\n    return "Not a valid day"\n',
          hints=["Start with `match day:` and one `case` per number.",
                 "The last case is `case _:`."],
          tests=[T(check="day_of_week(1) == 'Sunday'"), T(check="day_of_week(3) == 'Tuesday'"),
                 T(check="day_of_week(7) == 'Saturday'"), T(check="day_of_week('pizza') == 'Not a valid day'"),
                 T(check="day_of_week(8) == 'Not a valid day'")],
          solution='def day_of_week(day):\n    match day:\n        case 1:\n            return "Sunday"\n        case 2:\n            return "Monday"\n        case 3:\n            return "Tuesday"\n        case 4:\n            return "Wednesday"\n        case 5:\n            return "Thursday"\n        case 6:\n            return "Friday"\n        case 7:\n            return "Saturday"\n        case _:\n            return "Not a valid day"',
          explain="Each case compares day with one number; the first match returns its name. Anything else, including 'pizza' or 8, falls through to the wildcard."),
        E("intermediate", "Weekend checker",
          objective="Use the or-pattern `|`.",
          prompt="""
              Write `is_weekend(day)` that returns True for "Saturday" or "Sunday" and False for every other
              value. Use at most three cases.
          """,
          example_in='is_weekend("Sunday")', example_out="True",
          starter="def is_weekend(day):\n    pass\n",
          hints=['case "Saturday" | "Sunday": return True', "Everything else can be handled by `case _:`."],
          tests=[T(check="is_weekend('Saturday') is True"), T(check="is_weekend('Sunday') is True"),
                 T(check="is_weekend('Monday') is False"), T(check="is_weekend('pizza') is False")],
          solution='def is_weekend(day):\n    match day:\n        case "Saturday" | "Sunday":\n            return True\n        case _:\n            return False',
          explain="The or-pattern matches either weekend day; the wildcard handles all weekdays and invalid input together because they share the same result."),
        E("problem", "Match calculator",
          objective="Use match-case to pick an operation from user input.",
          prompt="""
              Ask for an operator (+ - * /), then two numbers. Print the result rounded to 2 decimals.
              For any other operator print `Invalid operator`.
          """,
          example_in="*\n2.5\n4", example_out="10.0",
          starter='operator = input("Enter an operator (+ - * /): ")\nnum1 = float(input("Enter the 1st number: "))\nnum2 = float(input("Enter the 2nd number: "))\n',
          hints=["`match operator:` with a case for each symbol string, e.g. `case \"+\":`.",
                 "Each case prints round(num1 ? num2, 2).",
                 'case _:\n    print("Invalid operator")'],
          tests=[T(stdin=["+", "1.5", "2"], expect=["3.5"]), T(stdin=["*", "2.5", "4"], expect=["10.0"]),
                 T(stdin=["/", "10", "3"], expect=["3.33"]), T(stdin=["-", "5", "8"], expect=["-3.0"]),
                 T(stdin=["%", "1", "2"], expect=["Invalid operator"])],
          solution='operator = input("Enter an operator (+ - * /): ")\nnum1 = float(input("Enter the 1st number: "))\nnum2 = float(input("Enter the 2nd number: "))\n\nmatch operator:\n    case "+":\n        print(round(num1 + num2, 2))\n    case "-":\n        print(round(num1 - num2, 2))\n    case "*":\n        print(round(num1 * num2, 2))\n    case "/":\n        print(round(num1 / num2, 2))\n    case _:\n        print("Invalid operator")',
          explain="This is the lesson 7 calculator with the if/elif chain replaced by match-case: one case per operator string and the wildcard for anything else."),
        E("challenge", "HTTP status messages",
          objective="Group several values per case.",
          prompt="""
              Write `status_message(code)`:

              - 200 → `"OK"`
              - 404 → `"Not Found"`
              - 401 or 403 → `"Access denied"`
              - 500, 502 or 503 → `"Server error"`
              - anything else → `"Unknown status"`
          """,
          example_in="status_message(403)", example_out='"Access denied"',
          starter="def status_message(code):\n    pass\n",
          hints=["You need five cases including the wildcard.", "case 500 | 502 | 503:"],
          tests=[T(check="status_message(200) == 'OK'"), T(check="status_message(404) == 'Not Found'"),
                 T(check="status_message(401) == status_message(403) == 'Access denied'"),
                 T(check="status_message(502) == 'Server error'"), T(check="status_message(418) == 'Unknown status'")],
          solution='def status_message(code):\n    match code:\n        case 200:\n            return "OK"\n        case 404:\n            return "Not Found"\n        case 401 | 403:\n            return "Access denied"\n        case 500 | 502 | 503:\n            return "Server error"\n        case _:\n            return "Unknown status"',
          explain="Or-patterns keep related codes together, which reads like documentation. You'll meet these HTTP codes again in the requests/API lesson and in web security."),
    ],
)

# ---------------------------------------------------------------- 040
lesson(
    40,
    summary="""
        A module is just a Python file containing code you want to include in your program; you include it
        with import. help("modules") lists the standard library (math, string, time, pickle…) and help(math)
        lists a module's contents. Three import styles: `import math` (then math.pi), `import math as m`
        (an alias), and `from math import pi`. The video warns that from-imports can cause name conflicts:
        after `from math import e`, creating your own variable e silently replaces it. Finally it creates its
        own module, example.py, with pi, square, cube, circumference and area, and uses it with `import example`.
    """,
    objectives=[
        "Explain what a module is and why programs are split into files",
        "Use `import x`, `import x as y` and `from x import name`",
        "Avoid name conflicts by prefixing names with the module",
        "Create and import your own module",
        "Discover what a module contains with help() and dir()",
    ],
    why="""
        Nobody writes everything from scratch: modules give you tested tools (math, random, datetime) and let you
        split your own program into files that are easier to understand and reuse.
    """,
    terms=["module", "import", "alias", "namespace", "standard library"],
    concepts=[
        C("Module", "A .py file. Its variables and functions become available after you import it."),
        C("import math", "Gives you the name math; reach inside with a dot: math.pi, math.sqrt(16)."),
        C("import math as m", "Same module under a shorter alias: m.pi."),
        C("from math import pi", "Copies just pi into your program's names. Shorter, but a variable of your own called pi would replace it (a name conflict)."),
        C("Your own module", "Save functions in example.py next to main.py and write `import example` to use example.square(3)."),
    ],
    examples=[
        X("Three ways to import", '''
            import math
            print(math.pi)

            import math as m
            print(m.sqrt(16))

            from math import pi
            print(pi)
        ''', "All three work. The module prefix (math. or m.) makes it obvious where a name comes from."),
        X("The name-conflict trap", '''
            from math import e

            a = 1
            print(e ** a)

            e = 5          # oops: replaces math's e
            print(e ** a)
        ''', "The second print uses 5, not 2.718… Writing `import math` and `math.e` avoids this kind of silent bug."),
        X("A 'module' of your own", '''
            # imagine this part is in a file called example.py
            pi = 3.14159

            def square(x):
                return x ** 2

            def circumference(radius):
                return 2 * pi * radius

            # and this part is in main.py after `import example`
            print(square(3))
            print(round(circumference(3), 1))
        ''', "In a real project the functions live in example.py and main.py calls example.square(3). In the notebook and this runner everything is one file, so you call them directly."),
    ],
    syntax=[
        S("import math", "Import a whole module"),
        S("import math as m", "Import with an alias"),
        S("from math import pi", "Import one name"),
        S("math.pi / m.sqrt(x)", "Use something from a module"),
        S('help("modules")', "List available modules"),
        S("help(math) / dir(math)", "See what a module contains"),
    ],
    mistakes=[
        M("Naming your own file math.py or random.py.", "Your file shadows the real module and imports break mysteriously. Pick unique names like my_math.py."),
        M("Using a name without its module prefix.", "After `import math` you must write math.sqrt, not sqrt.", "import math\nprint(sqrt(9))   # NameError"),
        M("Overwriting a from-imported name.", "Prefer `import math` + math.e so your own variables can't clash."),
    ],
    accuracy=[
        "`from module import *` imports everything into your namespace; it makes name conflicts even more likely and is discouraged outside quick experiments.",
        "A module's top-level code runs the first time it's imported. Lesson 42 (`if __name__ == '__main__'`) shows how to stop code from running on import.",
    ],
    guided=[
        G("Import math with the alias m and print the square root of 49 and the value of pi rounded to 3 decimals.",
          "import math as ___\n\nprint(___.sqrt(49))\nprint(round(___.pi, 3))",
          "import math as m\n\nprint(m.sqrt(49))\nprint(round(m.pi, 3))",
          "After `as m`, the module is called m."),
    ],
    check=[
        Q("predict", "What is printed?", "5.0", "import math as m\nprint(m.sqrt(25))"),
        Q("debug", "Why does this fail?", "Only the name math was imported. Use math.sqrt(9), or `from math import sqrt`.", "import math\nprint(sqrt(9))"),
        Q("concept", "Why does the video prefer `import math` over `from math import e`?", "With the prefix, a variable you name e can't silently replace math.e; the code also shows where each name comes from."),
    ],
    takeaways=[
        "A module is a .py file; import it to use its code.",
        "import x / import x as y / from x import name.",
        "Prefixing with the module name avoids conflicts.",
        "Your own files can be modules too.",
    ],
    cards=[
        Card("syntax", "Import the random module under the alias r.", "import random as r"),
        Card("predict", "What is printed?", "3.14", "from math import pi\nprint(round(pi, 2))"),
        Card("debug", "Why do the results change after line 3?", "e = 5 replaced the e imported from math. Use import math and math.e.", "from math import e\nprint(e ** 1)\ne = 5\nprint(e ** 1)"),
        Card("concept", "What is a module?", "A Python file containing code (variables, functions, classes) that you can include in another program with import."),
        Card("explain", "Why split a large program into several modules?", "Smaller files are easier to read and test, and functions in a module can be reused by other programs."),
        Card("apply", "How do you see the list of functions in the math module?", "help(math) (or dir(math)) after import math."),
    ],
    exercises=[
        E("beginner", "Use the math module",
          objective="Import a module and use names from it.",
          prompt="""
              Import math, then print:

                  3.14
                  4.0

              (pi rounded to 2 decimals, and the square root of 16 using math.sqrt).
          """,
          example_in="(no input)", example_out="3.14\n4.0",
          starter="print(round(pi, 2))\nprint(sqrt(16))\n",
          hints=["The starter has no import, so pi and sqrt are unknown names.", "Add `import math` and prefix: math.pi, math.sqrt(16)."],
          tests=[T(expect=["3.14\n", "4.0"]), T(check="'math' in dir()", name="math was imported")],
          solution="import math\n\nprint(round(math.pi, 2))\nprint(math.sqrt(16))",
          explain="`import math` creates the name math; everything inside is reached with a dot. sqrt returns a float, hence 4.0."),
        E("intermediate", "Circle area with an alias",
          objective="Import with `as` and use it in a calculation.",
          prompt="""
              Import math as `m`. Ask for a radius and print the circle's area (pi · r²) rounded to 2 decimals.
          """,
          example_in="3", example_out="28.27",
          starter='radius = float(input("Enter the radius: "))\n',
          hints=["import math as m", "area = m.pi * radius ** 2", "print(round(area, 2))"],
          tests=[T(stdin=["3"], expect=["28.27"]), T(stdin=["1"], expect=["3.14"]), T(check="'m' in dir()", stdin=["1"], name="alias m exists")],
          solution='import math as m\n\nradius = float(input("Enter the radius: "))\narea = m.pi * radius ** 2\nprint(round(area, 2))',
          explain="The alias is just a shorter name for the same module object; m.pi is math.pi."),
        E("problem", "Write the example module",
          objective="Create the functions a module would export.",
          prompt="""
              Recreate the video's example module in this file: a variable `pi = 3.14159` and functions
              `square(x)`, `cube(x)`, `circumference(radius)` (2·pi·r) and `area(radius)` (pi·r²) that **return**
              their results, using your pi.
          """,
          example_in="square(3), cube(3), circumference(3), area(3)", example_out="9, 27, 18.84954, 28.27431",
          starter="pi = 3.14159\n",
          hints=["Each function is two lines: def … and return ….", "Use ** for powers: x ** 2, x ** 3.",
                 "def area(radius):\n    return pi * radius ** 2"],
          tests=[T(check="square(3) == 9 and cube(3) == 27"), T(check="round(circumference(3), 5) == 18.84954"),
                 T(check="round(area(3), 5) == 28.27431"), T(check="pi == 3.14159")],
          solution="pi = 3.14159\n\ndef square(x):\n    return x ** 2\n\ndef cube(x):\n    return x ** 3\n\ndef circumference(radius):\n    return 2 * pi * radius\n\ndef area(radius):\n    return pi * radius ** 2",
          explain="Saved as example.py, another file could `import example` and call example.area(3). Functions use the module-level pi because there's no local pi inside them (scope, next lesson)."),
        E("challenge", "Fix the name conflict",
          objective="Spot and fix a from-import name clash.",
          prompt="""
              The starter should print math.e raised to the powers a, b, c, d, and finally math.e to the power of
              the variable e (5). But it prints 5, 25, 125… Fix it so the output is:

                  2.72
                  7.39
                  20.09
                  54.6
                  148.41
          """,
          example_in="(no input)", example_out="2.72\n7.39\n20.09\n54.6\n148.41",
          starter="from math import e\n\na, b, c, d = 1, 2, 3, 4\ne = 5\n\nprint(round(e ** a, 2))\nprint(round(e ** b, 2))\nprint(round(e ** c, 2))\nprint(round(e ** d, 2))\nprint(round(e ** e, 2))\n",
          hints=["`e = 5` replaces the e you imported.", "Use `import math` and write math.e wherever you mean the constant.",
                 "The last line becomes math.e ** e."],
          tests=[T(expect=["2.72\n", "7.39\n", "20.09\n", "54.6\n", "148.41"]), T(check="e == 5", name="variable e is still 5")],
          solution="import math\n\na, b, c, d = 1, 2, 3, 4\ne = 5\n\nprint(round(math.e ** a, 2))\nprint(round(math.e ** b, 2))\nprint(round(math.e ** c, 2))\nprint(round(math.e ** d, 2))\nprint(round(math.e ** e, 2))",
          explain="With `import math` the constant lives at math.e, a different name from your variable e, so the two no longer collide. This is exactly why the video prefers the prefixed style."),
    ],
)

# ---------------------------------------------------------------- 041
lesson(
    41,
    summary="""
        Variable scope is where a variable is visible and accessible. A variable created inside a function is
        local to it: function one can't see function two's variables (NameError), like not seeing inside your
        neighbour's house, which is why we pass arguments. Because of this, two functions can each have their
        own x. When Python looks up a name it follows the LEGB order: Local, Enclosed (a function defined inside
        another), Global (outside all functions), Built-in (e.g. e from math in the video's demo). A global
        x = 3 is used only when there's no local or enclosed x.
    """,
    objectives=[
        "Define variable scope and local variables",
        "Explain why one function can't see another's variables",
        "Apply the LEGB lookup order",
        "Pass values as arguments instead of relying on outside variables",
    ],
    why="""
        Scope keeps functions independent: a variable inside one function can't be broken by another. Knowing
        LEGB explains confusing errors like NameError, and why the same name can mean different things in
        different places.
    """,
    terms=["scope", "local", "enclosed", "global", "built-in", "LEGB"],
    concepts=[
        C("Local scope", "Variables created inside a function exist only there, and only while it runs."),
        C("Functions can't see into each other", "Function two has no idea what function one's `a` is. To share a value, pass it as an argument or return it."),
        C("Enclosed scope", "A function defined inside another function can read the outer function's variables."),
        C("Global scope", "Variables created outside all functions. Functions can read them when there's no local variable of the same name."),
        C("LEGB", "Lookup order: Local → Enclosed → Global → Built-in. The first match wins."),
    ],
    examples=[
        X("Each function has its own x", '''
            def function1():
                x = 1
                print(x)

            def function2():
                x = 2
                print(x)

            function1()
            function2()
        ''', "Two separate local variables that happen to share a name."),
        X("Local beats global", '''
            x = 3

            def function1():
                x = 1
                print(x)

            def function2():
                print(x)

            function1()
            function2()
        ''', "function1 finds a local x (1). function2 has no local x, so it falls back to the global x (3)."),
        X("Enclosed scope", '''
            def function1():
                x = 1

                def function2():
                    print(x)

                function2()

            function1()
        ''', "function2 has no local x, so Python looks in the enclosing function1 and finds x = 1."),
    ],
    syntax=[
        S("def f():\n    x = 1", "x is local to f"),
        S("x = 3  (top level)", "x is global"),
        S("L → E → G → B", "Name lookup order"),
    ],
    mistakes=[
        M("Using another function's variable.", "Pass it in as an argument.", "def one():\n    a = 1\n\ndef two():\n    print(a)   # NameError"),
        M("Assigning to a global inside a function.", "Any assignment makes the name local for the whole function, so reading it first fails with UnboundLocalError. Return a new value instead.",
          "score = 0\ndef add_point():\n    score = score + 1   # UnboundLocalError"),
        M("Shadowing built-ins.", "Naming a variable list, sum or e (after importing it) hides the original. Choose different names."),
    ],
    accuracy=[
        "The video doesn't cover it, but assigning to a name anywhere in a function makes it local everywhere in that function. That's what causes UnboundLocalError in the 'score' example. The `global` keyword exists but usually signals a design problem; prefer parameters and return values.",
        "In the video's last demo, e comes from `from math import e`, so strictly speaking it's a global imported from a module. True built-ins are names like print, len and sum.",
    ],
    guided=[
        G("Fix the NameError by passing the value to `function2` as an argument.",
          "def function1():\n    a = 1\n    function2(___)\n\ndef function2(___):\n    print(a)\n\nfunction1()",
          "def function1():\n    a = 1\n    function2(a)\n\ndef function2(a):\n    print(a)\n\nfunction1()",
          "function2 needs a parameter, and function1 must pass its local a when calling it."),
    ],
    check=[
        Q("predict", "What is printed?", "1\n3", "x = 3\n\ndef f():\n    x = 1\n    print(x)\n\nf()\nprint(x)"),
        Q("predict", "What is printed?", "10", "def outer():\n    n = 10\n    def inner():\n        print(n)\n    inner()\n\nouter()"),
        Q("concept", "What does LEGB stand for, and what is it for?", "Local, Enclosed, Global, Built-in: the order Python searches for a name; the first one found is used."),
    ],
    takeaways=[
        "Scope = where a variable is visible.",
        "Function variables are local; functions can't see into each other.",
        "Lookup order: Local, Enclosed, Global, Built-in.",
        "Share data with arguments and return values.",
    ],
    cards=[
        Card("concept", "What is a local variable?", "A variable created inside a function; it's only visible inside that function."),
        Card("predict", "What is printed?", "2\n5", "x = 5\n\ndef f():\n    x = 2\n    print(x)\n\nf()\nprint(x)"),
        Card("debug", "Why NameError?", "b is local to two(); one() can't see it. Return it or pass it.", "def one():\n    print(b)\n\ndef two():\n    b = 2\n\ntwo()\none()"),
        Card("syntax", "In which order does Python look up a name?", "Local → Enclosed → Global → Built-in (LEGB)."),
        Card("explain", "Why is it useful that two functions can both have a variable called x?", "Each function is independent: you can write or change one without worrying about names inside another."),
        Card("apply", "Function show() needs a username that main() created. How do you give it access?", "Add a parameter: def show(username): … and call show(username) from main()."),
    ],
    exercises=[
        E("beginner", "Share by passing",
          objective="Fix a scope error with a parameter.",
          prompt="""
              The starter raises NameError. Fix it (without making `a` global) so it prints:

                  1
                  1
          """,
          example_in="(no input)", example_out="1\n1",
          starter="def function1():\n    a = 1\n    print(a)\n    function2()\n\ndef function2():\n    print(a)\n\nfunction1()\n",
          hints=["function2 can't see function1's a.", "Give function2 a parameter and pass a when calling it."],
          tests=[T(expect=["1\n1"]), T(check="'a' not in dir()", name="a is not a global variable")],
          solution="def function1():\n    a = 1\n    print(a)\n    function2(a)\n\ndef function2(a):\n    print(a)\n\nfunction1()",
          explain="Passing a as an argument hands the value to function2, where it arrives as its own local parameter a."),
        E("intermediate", "Local vs global",
          objective="Predict and produce LEGB behaviour.",
          prompt="""
              Create a global `x = 3`, a function `one()` that makes a local `x = 1` and prints x, and a function
              `two()` that just prints x. Call one(), then two(), then print x at the top level. Output:

                  1
                  3
                  3
          """,
          example_in="(no input)", example_out="1\n3\n3",
          starter="",
          hints=["Three pieces: the global x, two functions, three calls/prints.", "Inside two() don't create x; it will find the global one."],
          tests=[T(expect=["1\n3\n3"]), T(check="x == 3", name="global x is still 3")],
          solution="x = 3\n\ndef one():\n    x = 1\n    print(x)\n\ndef two():\n    print(x)\n\none()\ntwo()\nprint(x)",
          explain="one() finds its local x first. two() has no local x so it uses the global. The local x = 1 never touched the global one."),
        E("problem", "Fix the score counter",
          objective="Replace modifying a global with parameters and return values.",
          prompt="""
              The starter crashes with UnboundLocalError. Rewrite `add_point` so it takes the current score as a
              parameter and **returns** the new score. Use it three times and print `Score: 3`.
          """,
          example_in="(no input)", example_out="Score: 3",
          starter="score = 0\n\ndef add_point():\n    score = score + 1\n\nadd_point()\nadd_point()\nadd_point()\nprint(f\"Score: {score}\")\n",
          hints=["Assigning to score inside the function makes it local, so `score + 1` reads a local that doesn't exist yet.",
                 "def add_point(score):\n    return score + 1",
                 "Use the returned value: score = add_point(score)."],
          tests=[T(expect=["Score: 3"]), T(check="add_point(5) == 6", name="add_point(5) returns 6")],
          solution='score = 0\n\ndef add_point(score):\n    return score + 1\n\nscore = add_point(score)\nscore = add_point(score)\nscore = add_point(score)\nprint(f"Score: {score}")',
          explain="Data goes in through the parameter and comes out through return, so the function never needs to touch a global. This style is easier to test and reason about."),
        E("challenge", "Greeter factory",
          objective="Use the enclosed scope.",
          prompt="""
              Write `make_greeter(greeting)` that defines an inner function `greet(name)` returning
              `f"{greeting}, {name}!"`, and returns that inner function (without calling it).

              `make_greeter("Hi")("Bro")` → `"Hi, Bro!"`
          """,
          example_in='hello = make_greeter("Hello")\nhello("Sandy")', example_out='"Hello, Sandy!"',
          starter="def make_greeter(greeting):\n    pass\n",
          hints=["Define greet inside make_greeter.", "greet uses greeting from the enclosing scope.", "End with `return greet` (no parentheses)."],
          tests=[T(check="make_greeter('Hi')('Bro') == 'Hi, Bro!'"),
                 T(check="make_greeter('Hello')('Sandy') == 'Hello, Sandy!'"),
                 T(check="callable(make_greeter('Yo'))", name="returns a function")],
          solution='def make_greeter(greeting):\n    def greet(name):\n        return f"{greeting}, {name}!"\n    return greet',
          explain="greet has no local greeting, so lookup moves to the Enclosed scope, make_greeter's parameter. The inner function remembers that value even after make_greeter returns (this is called a closure)."),
    ],
)

# ---------------------------------------------------------------- 042
lesson(
    42,
    summary="""
        `if __name__ == "__main__":` means a script can be run directly or imported. Every module has a special
        variable __name__ (dunder name): it is the string "__main__" in the file you run, and the module's own
        name (e.g. "script2") when it's imported. Using two scripts, the video shows that without the check,
        importing script1 also runs its main code (prints "This is script one", "Goodbye"). With the check,
        script2 can borrow favorite_food() from script1 without running it. The driving code goes in a main()
        function called from the if statement. It's good practice: more modular, more readable, no stray
        globals, no unintended execution.
    """,
    objectives=[
        "Explain what __name__ contains when a file is run vs imported",
        "Write the `if __name__ == \"__main__\":` guard with a main() function",
        "Make functions reusable without their file's main code running",
    ],
    why="""
        As soon as you split code into modules (lesson 40), you want to reuse functions from a file without
        running that file's whole program. The __main__ guard is the standard way to do that.
    """,
    terms=["__name__", "dunder", "__main__", "main()", "entry point"],
    concepts=[
        C("__name__", "A variable Python sets in every module. Run the file directly → \"__main__\". Import it → the module's name, e.g. \"script1\"."),
        C("The guard", "`if __name__ == \"__main__\": main()` runs main() only when the file is the one being run."),
        C("main()", "By convention, the code that drives the program lives in a function called main, so nothing runs just by importing."),
        C("Run vs import", "Importing a module executes its top-level code once. Anything not inside a function or the guard runs on import."),
    ],
    examples=[
        X("What's in __name__?", '''
            print(__name__)
        ''', "Run directly, this prints __main__. If another file imported this one, it would print the module's name instead."),
        X("Script one with a guard", '''
            def favorite_food(food):
                print(f"Your favorite food is {food}")

            def main():
                print("This is script one")
                favorite_food("pizza")
                print("Goodbye")

            if __name__ == "__main__":
                main()
        ''', "Run directly: all three lines print. If script2 does `from script1 import *`, nothing prints, but script2 can still call favorite_food(\"sushi\")."),
    ],
    syntax=[
        S('if __name__ == "__main__":', "True only when this file is run directly"),
        S("def main():", "Conventional home of the program's driving code"),
        S("from script1 import favorite_food", "Borrow a function without running script1's main"),
    ],
    mistakes=[
        M("Misspelling the guard.", "Two underscores on each side, and \"__main__\" is a string: `if __name__ == \"__main__\":`.",
          'if name == "main":   # NameError: name is not defined'),
        M("Calling main() outside the guard as well.", "Then it runs on import anyway. Call main() only inside the if."),
        M("Leaving input() at the top level.", "Code that asks for input runs on import and blocks the importing program. Move it into main()."),
    ],
    accuracy=[
        "The video sets up separate PyCharm run configurations for script1 and script2. In VS Code or a terminal you simply run `python script1.py` or `python script2.py`.",
        "In this app's checker, your code runs as __main__. The tests also call `imported_output()`, which re-runs your code as if it were imported and returns what it printed.",
    ],
    guided=[
        G("Add the guard so main() only runs when the file is run directly.",
          'def main():\n    print("Hello from main")\n\nif ___ == ___:\n    main()',
          'def main():\n    print("Hello from main")\n\nif __name__ == "__main__":\n    main()',
          "Compare the special variable __name__ with the string \"__main__\"."),
    ],
    check=[
        Q("predict", "If you run this file directly, what is printed?", "__main__", "print(__name__)"),
        Q("concept", "script2 imports script1. What is __name__ inside script1 at that moment?", "\"script1\", the module's name, so script1's guarded main code does not run."),
        Q("debug", "Importing this module prints 'Starting…'. How do you stop that?", "Move the print (and the main() call) inside `if __name__ == \"__main__\":`.",
          'def helper():\n    return 42\n\nprint("Starting…")'),
    ],
    takeaways=[
        "__name__ is \"__main__\" when the file is run directly.",
        "When imported, __name__ is the module's name.",
        "Put driving code in main() and call it under the guard.",
        "Guarded files can be run AND imported safely.",
    ],
    cards=[
        Card("syntax", "Write the standard guard that calls main().", 'if __name__ == "__main__":\n    main()'),
        Card("concept", "What is __name__ when a file is imported?", "The module's own name (the file name without .py)."),
        Card("predict", "This file is run directly. What is printed?", "True", 'print(__name__ == "__main__")'),
        Card("explain", "Why might a library show a help page only when run directly?", "Users who import it want its functions, not text printed into their program. The guard runs the help page only for direct runs."),
        Card("debug", "Why does importing this module still print 'Goodbye'?", "main() is called at the top level, outside the guard.", 'def main():\n    print("Goodbye")\n\nmain()'),
        Card("apply", "You want to reuse calculate_tax() from billing.py without running billing's menu. What must billing.py contain?", "Its menu code inside main(), called only under if __name__ == \"__main__\":; then `from billing import calculate_tax`."),
    ],
    exercises=[
        E("beginner", "Your first guard",
          objective="Wrap driving code in main() and the guard.",
          prompt="""
              Write `main()` that prints `This is script one`, and call it only when the file is run directly.
              (The test also imports your code and expects it to print nothing then.)
          """,
          example_in="(run directly)", example_out="This is script one",
          starter='print("This is script one")\n',
          hints=["Move the print into def main():", 'if __name__ == "__main__":\n    main()'],
          tests=[T(expect=["This is script one"], name="runs when run directly"),
                 T(check="imported_output() == ''", name="prints nothing when imported")],
          solution='def main():\n    print("This is script one")\n\nif __name__ == "__main__":\n    main()',
          explain="Run directly, __name__ is \"__main__\" so main() runs. Imported, __name__ is the module name, the condition is False, and nothing prints."),
        E("intermediate", "Reusable favourite food",
          objective="Keep a helper function importable.",
          prompt="""
              Write `favorite_food(food)` that prints `Your favorite food is <food>`. In `main()`, print
              `This is script one`, call favorite_food("pizza"), then print `Goodbye`. Guard the call to main().
          """,
          example_in="(run directly)", example_out="This is script one\nYour favorite food is pizza\nGoodbye",
          starter='def favorite_food(food):\n    print(f"Your favorite food is {food}")\n\nprint("This is script one")\nfavorite_food("pizza")\nprint("Goodbye")\n',
          hints=["The three top-level lines belong inside main().", "Then add the guard at the bottom."],
          tests=[T(expect=["This is script one\n", "Your favorite food is pizza\n", "Goodbye"]),
                 T(check="imported_output() == ''", name="nothing runs on import"),
                 T(check="callable(favorite_food)", name="favorite_food is still importable")],
          solution='def favorite_food(food):\n    print(f"Your favorite food is {food}")\n\ndef main():\n    print("This is script one")\n    favorite_food("pizza")\n    print("Goodbye")\n\nif __name__ == "__main__":\n    main()',
          explain="Another script can now `from script1 import favorite_food` and call favorite_food(\"sushi\") without script1's messages appearing."),
        E("problem", "Library with a help page",
          objective="Show help only when run directly.",
          prompt="""
              Write a tiny conversion library:

              - `c_to_f(c)` returns c × 9/5 + 32
              - `f_to_c(f)` returns (f − 32) × 5/9

              When run directly, print a help page that starts with `Usage:` (anything after that is up to you).
              When imported, print nothing.
          """,
          example_in="(run directly)", example_out="Usage: from temps import c_to_f, f_to_c",
          starter="def c_to_f(c):\n    pass\n\ndef f_to_c(f):\n    pass\n",
          hints=["Both functions are one-line returns.", "Put the help print inside main() and add the guard."],
          tests=[T(expect=["Usage:"]), T(check="c_to_f(100) == 212 and c_to_f(0) == 32"),
                 T(check="round(f_to_c(212), 6) == 100"), T(check="imported_output() == ''", name="silent when imported")],
          solution='def c_to_f(c):\n    return c * 9 / 5 + 32\n\ndef f_to_c(f):\n    return (f - 32) * 5 / 9\n\ndef main():\n    print("Usage: from temps import c_to_f, f_to_c")\n    print("c_to_f(100) ->", c_to_f(100))\n\nif __name__ == "__main__":\n    main()',
          explain="This is the video's 'Python library' scenario: importing gives you the functions, running the file directly shows how to use them."),
        E("challenge", "Make it importable",
          objective="Refactor a script that asks for input at import time.",
          prompt="""
              The starter asks for a number and prints its square, but all at the top level, so importing it would
              block waiting for input. Refactor it:

              - a function `square(n)` that returns n²
              - a `main()` that asks for the number and prints the square
              - the guard

              Running it with input `4` must still print `16`.
          """,
          example_in="4", example_out="16",
          starter='number = int(input("Enter a number: "))\nprint(number * number)\n',
          hints=["Separate the calculation (square) from the input/output (main).",
                 "main(): number = int(input(...)); print(square(number))",
                 "Nothing may run at the top level except definitions and the guard."],
          tests=[T(stdin=["4"], expect=["16"]), T(stdin=["-3"], expect=["9"]),
                 T(check="square(5) == 25", stdin=["1"]), T(check="imported_output() == ''", stdin=["1"], name="no input() on import")],
          solution='def square(n):\n    return n * n\n\ndef main():\n    number = int(input("Enter a number: "))\n    print(square(number))\n\nif __name__ == "__main__":\n    main()',
          explain="Separating pure logic (square) from input/output (main) is the key design move. The logic becomes reusable and testable, and the program still works the same when run."),
    ],
)
