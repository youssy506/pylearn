from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 063
lesson(
    63,
    summary="""
        A lambda function is a small anonymous function for one-time use: it takes any number of arguments
        but has only one expression, written `lambda parameters: expression`. Lambdas keep the namespace
        clean (no need to invent a name for a throwaway function) and are mostly used with higher-order
        functions such as sort, map, filter and reduce, which come in later videos. This video focuses on the
        syntax by assigning lambdas to variables: `double = lambda x: x * 2`, `add = lambda x, y: x + y`,
        `max_value = lambda x, y: x if x > y else y` (and the matching min_value), `full_name = lambda first,
        last: first + " " + last` ("SpongeBob SquarePants"), `is_even = lambda x: x % 2 == 0` and
        `age_check = lambda age: True if age >= 18 else False`.
    """,
    objectives=[
        "Write a lambda with the form lambda parameters: expression",
        "Call a lambda that has been assigned to a variable",
        "Use a conditional expression (x if condition else y) inside a lambda",
        "Explain when a lambda is a good fit and when a def is better",
    ],
    why="""
        Many Python tools take a function as an argument: sorted(key=...), map, filter, max(key=...).
        Lambdas let you write that small function right where it's needed, which you'll do constantly in
        the next videos.
    """,
    terms=["lambda", "anonymous function", "expression", "higher-order function", "conditional expression"],
    concepts=[
        C("Anonymous function", "A lambda has no name of its own (its __name__ is '<lambda>'). It's meant to be used once, often passed straight into another function."),
        C("One expression only", "The body is a single expression whose value is returned automatically. No return keyword, no statements, no multiple lines."),
        C("Any number of arguments", "`lambda x: ...` takes one, `lambda x, y: ...` takes two, and so on. Call it with the same number of arguments."),
        C("Conditional expressions", "`x if x > y else y` picks a value in one expression, which is why it fits inside a lambda (like in list comprehensions)."),
        C("Higher-order functions", "Functions that accept other functions: sort, map, filter, reduce. That's where lambdas really shine; here we only practise the syntax."),
    ],
    examples=[
        X("The video's lambdas", r'''
            double = lambda x: x * 2
            add = lambda x, y: x + y
            max_value = lambda x, y: x if x > y else y
            min_value = lambda x, y: x if x < y else y
            full_name = lambda first, last: first + " " + last
            is_even = lambda x: x % 2 == 0
            age_check = lambda age: True if age >= 18 else False

            print(double(2))
            print(add(2, 3))
            print(max_value(4, 5))
            print(min_value(8, 7))
            print(full_name("SpongeBob", "SquarePants"))
            print(is_even(4), is_even(5))
            print(age_check(21), age_check(12))
        ''', "Each variable holds a function, so you call it with parentheses and arguments."),
        X("A lambda is just a function", r'''
            def double_def(x):
                return x * 2

            double = lambda x: x * 2

            print(double_def(5), double(5))
            print(double_def.__name__)
            print(double.__name__)
        ''', "Both behave the same. The lambda's name is '<lambda>' because it's anonymous."),
    ],
    syntax=[
        S("lambda x: x * 2", "One parameter, returns x * 2"),
        S("lambda x, y: x + y", "Two parameters"),
        S("lambda x, y: x if x > y else y", "Conditional expression inside a lambda"),
        S("name = lambda ...; name(args)", "Assign a lambda to a variable, then call it"),
    ],
    mistakes=[
        M("Writing return inside a lambda.", "A lambda returns its expression automatically. `lambda x: return x * 2` is a SyntaxError.",
          'double = lambda x: return x * 2'),
        M("Trying to put several statements in a lambda.", "Only one expression is allowed. If you need several steps, write a normal def function."),
        M("Printing the lambda instead of calling it.", "`print(double)` shows <function <lambda> ...>. Call it: `print(double(2))`."),
        M("Passing the wrong number of arguments.", "`add = lambda x, y: x + y` needs exactly two: add(2, 3). add(2) raises TypeError."),
    ],
    accuracy=[
        "Assigning a lambda to a variable is fine for learning the syntax, but style guides (PEP 8) prefer def when you want a named function. Lambdas are best passed directly into other functions.",
        "`True if age >= 18 else False` works, but `age >= 18` already is True or False, so `lambda age: age >= 18` is the shorter version.",
    ],
    guided=[
        G("Complete the lambda that returns the greater of two numbers. Expected output: `5` then `6`.",
          "max_value = lambda x, y: ___\n\nprint(max_value(4, 5))\nprint(max_value(6, 5))",
          "max_value = lambda x, y: x if x > y else y\n\nprint(max_value(4, 5))\nprint(max_value(6, 5))",
          "Use a conditional expression: value_if_true if condition else value_if_false."),
    ],
    check=[
        Q("predict", "What is printed?", "8\n5", 'double = lambda x: x * 2\nadd = lambda x, y: x + y\nprint(double(4))\nprint(add(2, 3))'),
        Q("predict", "What is printed?", "True\nFalse", 'is_even = lambda x: x % 2 == 0\nprint(is_even(4))\nprint(is_even(5))'),
        Q("concept", "What are the two main restrictions of a lambda compared to a def function?", "It has no name of its own (anonymous) and its body is a single expression (no statements, no return keyword, no multiple lines)."),
    ],
    takeaways=[
        "lambda parameters: expression is a tiny anonymous function.",
        "Any number of arguments, but exactly one expression, returned automatically.",
        "Conditional expressions (a if cond else b) fit inside lambdas.",
        "Lambdas are mainly used with higher-order functions like sort, map, filter and reduce.",
    ],
    cards=[
        Card("concept", "What is a lambda function?", "A small anonymous function for one-time use: any number of arguments, but only one expression, whose value is returned."),
        Card("syntax", "Write a lambda that adds x and y.", "lambda x, y: x + y"),
        Card("predict", "What is printed?", "7", 'min_value = lambda x, y: x if x < y else y\nprint(min_value(8, 7))'),
        Card("predict", "What is printed?", "SpongeBob SquarePants", 'full_name = lambda first, last: first + " " + last\nprint(full_name("SpongeBob", "SquarePants"))'),
        Card("debug", "Why is this a SyntaxError?", "A lambda body is an expression, not a statement. Drop return: lambda x: x * 2", 'double = lambda x: return x * 2'),
        Card("explain", "Why do lambdas help keep the namespace clean?", "You don't have to invent and store a unique name for a function you only use once, especially in big programs."),
        Card("apply", "You need a function that tells whether someone is an adult (18+). Write it as a lambda.", "age_check = lambda age: age >= 18  (the video writes True if age >= 18 else False)"),
    ],
    exercises=[
        E("beginner", "From def to lambda",
          objective="Rewrite simple functions as lambdas.",
          prompt="""
              Rewrite `double`, `add` and `full_name` as lambdas assigned to the same names. The prints at the
              bottom must keep working.
          """,
          example_in="(no input)", example_out="8\n5\nSpongeBob SquarePants",
          starter=r'''
              def double(x):
                  return x * 2


              def add(x, y):
                  return x + y


              def full_name(first, last):
                  return first + " " + last


              print(double(4))
              print(add(2, 3))
              print(full_name("SpongeBob", "SquarePants"))
          ''',
          hints=["double = lambda x: x * 2",
                 "Two parameters are separated by a comma: lambda x, y: ...",
                 'full_name = lambda first, last: first + " " + last'],
          tests=[T(expect=["8", "5", "SpongeBob SquarePants"]),
                 T(check="all(f.__name__ == '<lambda>' for f in (double, add, full_name))", name="all three are lambdas"),
                 T(check="add(10, -3) == 7 and full_name('Patrick', 'Star') == 'Patrick Star'")],
          solution=r'''
              double = lambda x: x * 2
              add = lambda x, y: x + y
              full_name = lambda first, last: first + " " + last

              print(double(4))
              print(add(2, 3))
              print(full_name("SpongeBob", "SquarePants"))
          ''',
          explain="Each def with a single return line becomes lambda parameters: returned_expression."),
        E("intermediate", "Greater and smaller",
          objective="Use a conditional expression inside a lambda.",
          prompt="""
              Write two lambdas:
              - `max_value(x, y)` returns the greater number
              - `min_value(x, y)` returns the smaller number
          """,
          example_in="max_value(4, 5)", example_out="5",
          starter=r'''
              max_value = None  # replace with a lambda
              min_value = None  # replace with a lambda

              print(max_value(4, 5))
              print(min_value(8, 7))
          ''',
          hints=["Conditional expression: x if x > y else y",
                 "For the minimum, flip the comparison."],
          tests=[T(expect=["5", "7"]),
                 T(check="max_value(6, 5) == 6 and max_value(-1, -4) == -1"),
                 T(check="min_value(6, 7) == 6 and min_value(3, 3) == 3"),
                 T(check="max_value.__name__ == min_value.__name__ == '<lambda>'", name="both are lambdas")],
          solution=r'''
              max_value = lambda x, y: x if x > y else y
              min_value = lambda x, y: x if x < y else y

              print(max_value(4, 5))
              print(min_value(8, 7))
          ''',
          explain="The conditional expression chooses x or y in a single expression, so it fits in a lambda."),
        E("problem", "Age check at the door",
          objective="Use lambdas that return booleans inside a real program.",
          prompt="""
              Write `is_even(x)` (True if x divides by 2 with no remainder) and `age_check(age)` (True if age is
              18 or more) as lambdas. Then ask `Enter your age: ` and print `Access granted` or
              `Access denied` using age_check.
          """,
          example_in="21", example_out="Access granted",
          starter=r'''
              is_even = None
              age_check = None

              age = int(input("Enter your age: "))
              # print Access granted or Access denied
          ''',
          hints=["is_even = lambda x: x % 2 == 0",
                 "age_check = lambda age: age >= 18",
                 'if age_check(age): print("Access granted") else: print("Access denied")'],
          tests=[T(stdin=["21"], expect=["Access granted"]),
                 T(stdin=["12"], expect=["Access denied"], absent=["granted"]),
                 T(stdin=["18"], expect=["Access granted"], name="18 counts as an adult"),
                 T(stdin=["5"], check="is_even(4) is True and is_even(5) is False and is_even.__name__ == '<lambda>'")],
          solution=r'''
              is_even = lambda x: x % 2 == 0
              age_check = lambda age: True if age >= 18 else False

              age = int(input("Enter your age: "))
              if age_check(age):
                  print("Access granted")
              else:
                  print("Access denied")
          ''',
          explain="% 2 gives the remainder of dividing by 2, so == 0 means even. age_check returns a boolean the if statement can use directly."),
        E("challenge", "Lambda calculator",
          objective="Store lambdas in a dictionary and pick one at runtime.",
          prompt="""
              Build a dictionary `operations` that maps "+", "-", "*" and "/" to lambdas of two numbers. Ask for
              `Enter a number: `, `Enter an operator: ` and `Enter a number: `, then print the result of the
              chosen lambda. If the operator isn't in the dictionary, print `Invalid operator`.
          """,
          example_in="6\n*\n7", example_out="42.0",
          starter=r'''
              operations = {}

              num1 = float(input("Enter a number: "))
              operator = input("Enter an operator: ")
              num2 = float(input("Enter a number: "))
          ''',
          hints=['operations = {"+": lambda x, y: x + y, ...}',
                 "Check `if operator in operations:` before using it.",
                 "operations[operator] is a function, so call it: operations[operator](num1, num2)"],
          tests=[T(stdin=["6", "*", "7"], expect=["42"],
                   check="len(operations) == 4 and all(f.__name__ == '<lambda>' for f in operations.values())"),
                 T(stdin=["10", "/", "4"], expect=["2.5"]),
                 T(stdin=["9", "-", "12"], expect=["-3"]),
                 T(stdin=["1", "%", "2"], expect=["Invalid operator"])],
          solution=r'''
              operations = {
                  "+": lambda x, y: x + y,
                  "-": lambda x, y: x - y,
                  "*": lambda x, y: x * y,
                  "/": lambda x, y: x / y,
              }

              num1 = float(input("Enter a number: "))
              operator = input("Enter an operator: ")
              num2 = float(input("Enter a number: "))

              if operator in operations:
                  print(operations[operator](num1, num2))
              else:
                  print("Invalid operator")
          ''',
          explain="Functions are values, so lambdas can live in a dictionary. Looking one up by the operator replaces a long if/elif chain."),
    ],
)

# ---------------------------------------------------------------- 064
lesson(
    64,
    summary="""
        Two ways to sort: the list `sort()` method and the `sorted()` function. Lists: `fruits.sort()` sorts
        in place (alphabetical for strings, ascending for numbers); `sort(reverse=True)` reverses. Tuples have
        no sort method (AttributeError), so use `sorted(fruits)`, which returns a list; wrap it in `tuple()`
        to keep a tuple, and pass `reverse=True` for reverse order. Dictionaries (fruit name -> calories per
        serving): `sorted(fruits)` keeps only the keys, so use `dict(sorted(fruits.items()))`; with
        `key=lambda item: item[0]` you sort by key and with `key=lambda item: item[1]` by value, plus
        `reverse=True`. Objects: a Fruit class with name, calories and `__repr__`; sort a list of Fruit objects
        with `sorted(fruits, key=lambda fruit: fruit.name)` or `fruit.calories`, optionally reversed.
    """,
    objectives=[
        "Sort a list in place with sort() and reverse it with reverse=True",
        "Sort a tuple with sorted() and turn the result back into a tuple",
        "Sort a dictionary by key or by value with sorted(d.items(), key=lambda ...)",
        "Sort a list of objects by an attribute with a key function",
    ],
    why="""
        Leaderboards, price lists, search results and file listings are all sorted data. The key= trick
        with a lambda is how you sort anything by anything in Python.
    """,
    terms=["sort()", "sorted()", "reverse", "key function", "items()", "in place", "__repr__"],
    concepts=[
        C("sort() vs sorted()", "`list.sort()` changes the list itself and returns None. `sorted(iterable)` works on any iterable (tuples, dicts...) and returns a new list."),
        C("reverse=True", "Both sort() and sorted() accept reverse=True for descending / reverse-alphabetical order."),
        C("Sorting a tuple", "Tuples are immutable and have no sort method. `tuple(sorted(fruits))` sorts and converts back to a tuple."),
        C("Sorting a dictionary", "`fruits.items()` gives (key, value) tuples. Sort those, then wrap with dict() to get a dictionary again. item[0] is the key, item[1] the value."),
        C("The key argument", "key= takes a function that is called on each element. Sorting is done by whatever it returns: item[1], fruit.name, fruit.calories..."),
    ],
    examples=[
        X("Lists and tuples", r'''
            fruits = ["banana", "orange", "apple", "coconut"]
            fruits.sort()
            print(fruits)
            fruits.sort(reverse=True)
            print(fruits)

            numbers = [3, 1, 5, 2, 4]
            numbers.sort()
            print(numbers)

            fruit_tuple = ("banana", "orange", "apple", "coconut")
            print(sorted(fruit_tuple))
            print(tuple(sorted(fruit_tuple, reverse=True)))
        ''', "sort() changes the list. sorted() returns a new list, which tuple() converts back."),
        X("Dictionaries by key and by value", r'''
            fruits = {"banana": 105, "orange": 73, "apple": 72, "coconut": 354}

            print(sorted(fruits))                     # only the keys!
            print(dict(sorted(fruits.items())))
            print(dict(sorted(fruits.items(), key=lambda item: item[0], reverse=True)))
            print(dict(sorted(fruits.items(), key=lambda item: item[1])))
            print(dict(sorted(fruits.items(), key=lambda item: item[1], reverse=True)))
        ''', "items() gives (key, value) pairs. item[0] sorts by name, item[1] by calories."),
        X("Objects", r'''
            class Fruit:
                def __init__(self, name, calories):
                    self.name = name
                    self.calories = calories

                def __repr__(self):
                    return f"{self.name}: {self.calories}"


            fruits = [Fruit("banana", 105),
                      Fruit("apple", 72),
                      Fruit("orange", 73),
                      Fruit("coconut", 354)]

            print(sorted(fruits, key=lambda fruit: fruit.name))
            print(sorted(fruits, key=lambda fruit: fruit.calories))
            print(sorted(fruits, key=lambda fruit: fruit.calories, reverse=True))
        ''', "The lambda receives one Fruit at a time and returns the attribute to sort by."),
    ],
    syntax=[
        S("my_list.sort()", "Sort a list in place"),
        S("my_list.sort(reverse=True)", "Sort in reverse order"),
        S("tuple(sorted(my_tuple))", "Sort a tuple and keep it a tuple"),
        S("dict(sorted(d.items(), key=lambda item: item[1]))", "Sort a dictionary by value"),
        S("sorted(objects, key=lambda obj: obj.attr)", "Sort objects by an attribute"),
    ],
    mistakes=[
        M("Calling .sort() on a tuple.", "Tuples have no sort method (AttributeError). Use sorted(), and tuple() if you need a tuple back.",
          'fruits = ("banana", "apple")\nfruits.sort()'),
        M("Writing fruits = fruits.sort().", "sort() returns None, so you lose the list. Either call fruits.sort() on its own line or use fruits = sorted(fruits)."),
        M("Sorting a dictionary with sorted(fruits).", "That returns only the sorted keys; the values are lost. Use dict(sorted(fruits.items(), ...))."),
        M("Mixing up item[0] and item[1].", "In a (key, value) pair, index 0 is the key and index 1 is the value."),
    ],
    accuracy=[
        "Since Python 3.7, dictionaries keep insertion order, which is why dict(sorted(...)) stays sorted.",
        "Uppercase letters sort before lowercase ones ('Zebra' < 'apple'). Use key=str.lower for case-insensitive sorting.",
        "sorted() can also sort a list without changing the original, which is often safer than sort().",
    ],
    guided=[
        G("Sort the dictionary by calories, lowest first. Expected: `{'apple': 72, 'orange': 73, 'banana': 105, 'coconut': 354}`.",
          'fruits = {"banana": 105, "orange": 73, "apple": 72, "coconut": 354}\nfruits = dict(sorted(fruits.items(), key=lambda item: item[___]))\nprint(fruits)',
          'fruits = {"banana": 105, "orange": 73, "apple": 72, "coconut": 354}\nfruits = dict(sorted(fruits.items(), key=lambda item: item[1]))\nprint(fruits)',
          "Each item is a (name, calories) tuple. Which index holds the calories?"),
    ],
    check=[
        Q("predict", "What is printed?", "[1, 2, 3, 4, 5]", 'numbers = [3, 1, 5, 2, 4]\nnumbers.sort()\nprint(numbers)'),
        Q("predict", "What is printed?", "['apple', 'banana', 'coconut', 'orange']",
          'fruits = {"banana": 105, "orange": 73, "apple": 72, "coconut": 354}\nprint(sorted(fruits))'),
        Q("debug", "This raises AttributeError: 'tuple' object has no attribute 'sort'. Fix it.", 'fruits = tuple(sorted(fruits))',
          'fruits = ("banana", "orange", "apple")\nfruits.sort()'),
    ],
    takeaways=[
        "Lists: my_list.sort() (in place). Everything else: sorted() (returns a new list).",
        "reverse=True flips the order for both.",
        "Dictionaries: dict(sorted(d.items(), key=lambda item: item[0 or 1])).",
        "Objects: sorted(objects, key=lambda obj: obj.attribute).",
    ],
    cards=[
        Card("concept", "Difference between list.sort() and sorted()?", "sort() is a list method that sorts in place and returns None. sorted() works on any iterable and returns a new list."),
        Card("syntax", "Sort the dictionary prices by value, highest first.", "dict(sorted(prices.items(), key=lambda item: item[1], reverse=True))"),
        Card("predict", "What is printed?", "('orange', 'coconut', 'banana', 'apple')", 'fruits = ("banana", "orange", "apple", "coconut")\nprint(tuple(sorted(fruits, reverse=True)))'),
        Card("predict", "What is printed?", "None", 'fruits = ["banana", "apple"]\nfruits = fruits.sort()\nprint(fruits)'),
        Card("debug", "Why did the calories disappear?", "sorted(fruits) on a dict sorts only the keys. Use dict(sorted(fruits.items())).", 'fruits = {"banana": 105, "apple": 72}\nfruits = sorted(fruits)'),
        Card("explain", "What does key=lambda fruit: fruit.calories do in sorted()?", "For each Fruit object, sorted() calls the lambda and compares the returned calories, so the objects are ordered by calories."),
        Card("apply", "Sort a list of Student objects by gpa, best first.", "sorted(students, key=lambda student: student.gpa, reverse=True)"),
    ],
    exercises=[
        E("beginner", "Sort the fruit list",
          objective="Use sort() and reverse=True on a list.",
          prompt="""
              Sort `fruits` alphabetically and print it. Then sort it in reverse alphabetical order and print
              it again.
          """,
          example_in="(no input)", example_out="['apple', 'banana', 'coconut', 'orange']\n['orange', 'coconut', 'banana', 'apple']",
          starter=r'''
              fruits = ["banana", "orange", "apple", "coconut"]

              print(fruits)
          ''',
          hints=["fruits.sort() sorts the list itself.",
                 "fruits.sort(reverse=True) for reverse order."],
          tests=[T(expect=["['apple', 'banana', 'coconut', 'orange']", "['orange', 'coconut', 'banana', 'apple']"]),
                 T(check="fruits == ['orange', 'coconut', 'banana', 'apple']", name="the list itself ends reversed")],
          solution=r'''
              fruits = ["banana", "orange", "apple", "coconut"]

              fruits.sort()
              print(fruits)
              fruits.sort(reverse=True)
              print(fruits)
          ''',
          explain="sort() rearranges the existing list. reverse=True gives descending order."),
        E("intermediate", "Sort a tuple",
          objective="Use sorted() on a tuple and keep it a tuple.",
          prompt="""
              The starter crashes with AttributeError. Make `fruits` a tuple in reverse alphabetical order and
              print it.
          """,
          example_in="(no input)", example_out="('orange', 'coconut', 'banana', 'apple')",
          starter=r'''
              fruits = ("banana", "orange", "apple", "coconut")
              fruits.sort(reverse=True)
              print(fruits)
          ''',
          hints=["Tuples have no sort method: use sorted(fruits, reverse=True).",
                 "sorted() returns a list. Wrap it in tuple(...)."],
          tests=[T(expect=["('orange', 'coconut', 'banana', 'apple')"]),
                 T(check="isinstance(fruits, tuple)", name="still a tuple")],
          solution=r'''
              fruits = ("banana", "orange", "apple", "coconut")
              fruits = tuple(sorted(fruits, reverse=True))
              print(fruits)
          ''',
          explain="sorted() works on any iterable and returns a list; tuple() casts it back."),
        E("problem", "Calorie chart",
          objective="Sort a dictionary by key and by value without losing the values.",
          prompt="""
              From `fruits`, build two new dictionaries:
              - `by_name`: sorted alphabetically by fruit name
              - `by_calories`: sorted by calories, highest first
              Print both.
          """,
          example_in="(no input)", example_out="{'apple': 72, 'banana': 105, 'coconut': 354, 'orange': 73}\n{'coconut': 354, 'banana': 105, 'orange': 73, 'apple': 72}",
          starter=r'''
              fruits = {"banana": 105, "orange": 73, "apple": 72, "coconut": 354}

              by_name = sorted(fruits)
              by_calories = fruits

              print(by_name)
              print(by_calories)
          ''',
          hints=["sorted(fruits) keeps only the keys. Sort fruits.items() instead.",
                 "dict(sorted(fruits.items())) sorts by key.",
                 "key=lambda item: item[1], reverse=True sorts by value, highest first."],
          tests=[T(check="isinstance(by_name, dict) and list(by_name) == ['apple', 'banana', 'coconut', 'orange'] and by_name['coconut'] == 354"),
                 T(check="isinstance(by_calories, dict) and list(by_calories) == ['coconut', 'banana', 'orange', 'apple']"),
                 T(expect=["{'apple': 72, 'banana': 105, 'coconut': 354, 'orange': 73}", "{'coconut': 354, 'banana': 105, 'orange': 73, 'apple': 72}"])],
          solution=r'''
              fruits = {"banana": 105, "orange": 73, "apple": 72, "coconut": 354}

              by_name = dict(sorted(fruits.items(), key=lambda item: item[0]))
              by_calories = dict(sorted(fruits.items(), key=lambda item: item[1], reverse=True))

              print(by_name)
              print(by_calories)
          ''',
          explain="items() gives (name, calories) tuples. Index 0 sorts by name, index 1 by calories, and dict() rebuilds the dictionary."),
        E("challenge", "Fruit rankings",
          objective="Sort objects with a key function without changing the original list.",
          prompt="""
              Using the Fruit class, write:
              - `lightest_first(fruits)`: a **new** list sorted by calories, lowest first. Fruits with the same
                calories are ordered by name.
              - `top(fruits, n)`: a list of the **names** of the n fruits with the most calories.
              Don't change the original list.
          """,
          example_in="top(fruits, 2)", example_out="['coconut', 'banana']",
          starter=r'''
              class Fruit:
                  def __init__(self, name, calories):
                      self.name = name
                      self.calories = calories

                  def __repr__(self):
                      return f"{self.name}: {self.calories}"


              fruits = [Fruit("banana", 105), Fruit("plum", 30), Fruit("apple", 72),
                        Fruit("fig", 30), Fruit("coconut", 354)]


              def lightest_first(fruits):
                  pass


              def top(fruits, n):
                  pass
          ''',
          hints=["sorted(..., key=lambda fruit: fruit.calories) returns a new list.",
                 "For ties, the key can return a tuple: (fruit.calories, fruit.name).",
                 "top: sort by calories with reverse=True, take the first n with slicing [:n], then collect the names."],
          tests=[T(check="[f.name for f in lightest_first(fruits)] == ['fig', 'plum', 'apple', 'banana', 'coconut']"),
                 T(check="top(fruits, 2) == ['coconut', 'banana'] and top(fruits, 1) == ['coconut']"),
                 T(check="(lightest_first(fruits), top(fruits, 3))[0] is not fruits and fruits[0].name == 'banana'", name="original list unchanged")],
          solution=r'''
              class Fruit:
                  def __init__(self, name, calories):
                      self.name = name
                      self.calories = calories

                  def __repr__(self):
                      return f"{self.name}: {self.calories}"


              fruits = [Fruit("banana", 105), Fruit("plum", 30), Fruit("apple", 72),
                        Fruit("fig", 30), Fruit("coconut", 354)]


              def lightest_first(fruits):
                  return sorted(fruits, key=lambda fruit: (fruit.calories, fruit.name))


              def top(fruits, n):
                  ranked = sorted(fruits, key=lambda fruit: fruit.calories, reverse=True)
                  return [fruit.name for fruit in ranked[:n]]
          ''',
          explain="sorted() never changes its input. A tuple key compares calories first and only looks at the name when calories are equal (going beyond the video)."),
    ],
)

# ---------------------------------------------------------------- 065
lesson(
    65,
    summary="""
        The zip() function combines multiple iterables (lists, tuples, sets, dictionaries) into a single
        iterator, which makes managing multiple indices easier. With a list of names (Spongebob, Patrick,
        Squidward) and a list of ages (30, 35, 50), `data = zip(names, ages)` gives a zip object whose
        elements are tuples like ("Spongebob", 30). You can typecast it with list() (a 2D list of tuples),
        set(), tuple() or dict(). Usually you loop through it and unpack each tuple:
        `for name, age in data: print(f"{name} is {age} years old")`. You can zip more than two iterables:
        adding a jobs list (cook, unemployed, cashier) gives "Spongebob is a 30 year old cook".
    """,
    objectives=[
        "Combine parallel lists with zip()",
        "Unpack zipped tuples in a for loop",
        "Typecast a zip object to a list, tuple, set or dict",
        "Zip three or more iterables together",
    ],
    why="""
        Data often arrives as parallel columns: names and scores, items and prices, x and y values. zip()
        walks them together without fiddly index variables.
    """,
    terms=["zip()", "iterable", "iterator", "zip object", "unpacking", "typecasting"],
    concepts=[
        C("zip()", "zip(a, b) pairs the first element of a with the first of b, the second with the second, and so on. Each pair is a tuple."),
        C("Zip object", "zip() returns a lazy zip object. Printing it shows something like <zip object at 0x...>, not the pairs."),
        C("Typecasting", "list(zip(...)) gives a list of tuples, tuple(...) a tuple of tuples, set(...) a set of tuples, and dict(zip(keys, values)) a dictionary."),
        C("Unpacking in a loop", "`for name, age in zip(names, ages):` puts each tuple's two values straight into two variables."),
        C("More than two", "zip(names, ages, jobs) gives 3-tuples; unpack with `for name, age, job in ...`."),
    ],
    examples=[
        X("Two lists, one loop", r'''
            names = ["Spongebob", "Patrick", "Squidward"]
            ages = [30, 35, 50]

            for name, age in zip(names, ages):
                print(f"{name} is {age} years old")
        ''', "No index variable needed: zip pairs the elements for you."),
        X("Typecasting the zip object", r'''
            names = ["Spongebob", "Patrick", "Squidward"]
            ages = [30, 35, 50]

            print(list(zip(names, ages)))
            print(tuple(zip(names, ages)))
            print(dict(zip(names, ages)))
        ''', "The same pairs as a list, a tuple and a dictionary (names become keys)."),
        X("Three iterables", r'''
            names = ["Spongebob", "Patrick", "Squidward"]
            ages = [30, 35, 50]
            jobs = ["cook", "unemployed", "cashier"]

            for name, age, job in zip(names, ages, jobs):
                print(f"{name} is a {age} year old {job}")
        ''', "Each element is now a 3-tuple."),
    ],
    syntax=[
        S("zip(a, b)", "Pair up elements of two iterables"),
        S("for x, y in zip(a, b):", "Loop and unpack each pair"),
        S("list(zip(a, b))", "List of tuples"),
        S("dict(zip(keys, values))", "Build a dictionary"),
        S("zip(a, b, c)", "Three (or more) iterables"),
    ],
    mistakes=[
        M("Printing the zip object and expecting the pairs.", "You'll see <zip object at ...>. Loop over it or typecast it with list()."),
        M("Looping over the same zip object twice.", "A zip object is an iterator: it's used up after one pass. Call zip() again or store list(zip(...))."),
        M("Unpacking into the wrong number of variables.", "zip(names, ages, jobs) gives 3 values per tuple, so `for name, age in ...` raises ValueError."),
    ],
    accuracy=[
        "If the iterables have different lengths, zip() stops at the shortest one and silently ignores the rest.",
        "The zip object being used up after one loop is why the video re-creates it or typecasts it.",
    ],
    guided=[
        G("Zip the lists and unpack each pair. Expected first line: `Spongebob is 30 years old`.",
          'names = ["Spongebob", "Patrick", "Squidward"]\nages = [30, 35, 50]\n\nfor name, age in ___(names, ages):\n    print(f"{name} is {age} years old")',
          'names = ["Spongebob", "Patrick", "Squidward"]\nages = [30, 35, 50]\n\nfor name, age in zip(names, ages):\n    print(f"{name} is {age} years old")',
          "The function that pairs up elements has a 3-letter name."),
    ],
    check=[
        Q("predict", "What is printed?", "[('a', 1), ('b', 2)]", "print(list(zip(['a', 'b'], [1, 2])))"),
        Q("predict", "What is printed?", "{'Spongebob': 30, 'Patrick': 35}", 'print(dict(zip(["Spongebob", "Patrick"], [30, 35])))'),
        Q("concept", "What type is each element of a zip object made from two lists?", "A tuple, such as ('Spongebob', 30)."),
    ],
    takeaways=[
        "zip() combines iterables into one iterator of tuples.",
        "Unpack in the loop: for a, b in zip(x, y).",
        "Typecast with list(), tuple(), set() or dict().",
        "Works with any number of iterables.",
    ],
    cards=[
        Card("concept", "What does zip() do?", "Combines multiple iterables into a single iterator of tuples: first with first, second with second, and so on."),
        Card("syntax", "Make a dictionary from the lists keys and values.", "dict(zip(keys, values))"),
        Card("predict", "What is printed?", "Patrick 35", 'names = ["Spongebob", "Patrick"]\nages = [30, 35]\nfor name, age in zip(names, ages):\n    if age > 30:\n        print(name, age)'),
        Card("predict", "What is printed?", "2", 'print(len(list(zip([1, 2, 3], ["a", "b"]))))'),
        Card("debug", "Why does the second loop print nothing?", "A zip object is an iterator and is used up by the first loop. Recreate it or store list(zip(...)).",
             'data = zip(["a", "b"], [1, 2])\nfor pair in data:\n    print(pair)\nfor pair in data:\n    print(pair)'),
        Card("explain", "Why is zip() nicer than looping with an index over two lists?", "You don't manage index variables (names[i], ages[i]); the elements arrive already paired and can be unpacked into readable names."),
        Card("apply", "You have lists items and prices. Print 'item: price' for each.", 'for item, price in zip(items, prices):\n    print(f"{item}: {price}")'),
    ],
    exercises=[
        E("beginner", "Who is how old?",
          objective="Loop over two lists together with zip().",
          prompt="""
              Print `Spongebob is 30 years old`, `Patrick is 35 years old` and `Squidward is 50 years old`
              using zip() and unpacking.
          """,
          example_in="(no input)", example_out="Spongebob is 30 years old\nPatrick is 35 years old\nSquidward is 50 years old",
          starter=r'''
              names = ["Spongebob", "Patrick", "Squidward"]
              ages = [30, 35, 50]

              for name in names:
                  print(f"{name} is ??? years old")
          ''',
          hints=["for name, age in zip(names, ages):", 'print(f"{name} is {age} years old")'],
          tests=[T(expect=["Spongebob is 30 years old", "Patrick is 35 years old", "Squidward is 50 years old"], absent=["???"])],
          solution=r'''
              names = ["Spongebob", "Patrick", "Squidward"]
              ages = [30, 35, 50]

              for name, age in zip(names, ages):
                  print(f"{name} is {age} years old")
          ''',
          explain="zip pairs each name with the age in the same position, and the loop unpacks each pair."),
        E("intermediate", "Typecast the zip",
          objective="Turn zipped data into a list and a dictionary.",
          prompt="""
              Create `pairs` (a list of (name, age) tuples) and `people` (a dictionary name -> age) using zip().
          """,
          example_in="(no input)", example_out="people['Patrick'] == 35",
          starter=r'''
              names = ["Spongebob", "Patrick", "Squidward"]
              ages = [30, 35, 50]

              pairs = zip(names, ages)
              people = {}

              print(pairs)
              print(people)
          ''',
          hints=["print(zip(...)) only shows the object. Wrap it in list().",
                 "dict(zip(names, ages)) builds the dictionary."],
          tests=[T(check="pairs == [('Spongebob', 30), ('Patrick', 35), ('Squidward', 50)]"),
                 T(check="people == {'Spongebob': 30, 'Patrick': 35, 'Squidward': 50}")],
          solution=r'''
              names = ["Spongebob", "Patrick", "Squidward"]
              ages = [30, 35, 50]

              pairs = list(zip(names, ages))
              people = dict(zip(names, ages))

              print(pairs)
              print(people)
          ''',
          explain="Each zip object is used once, so create a fresh one for the dict. dict() treats each 2-tuple as key, value."),
        E("problem", "Three columns",
          objective="Zip three iterables and unpack three values.",
          prompt="""
              Add the jobs to the loop so it prints `Spongebob is a 30 year old cook`,
              `Patrick is a 35 year old unemployed` and `Squidward is a 50 year old cashier`.
          """,
          example_in="(no input)", example_out="Spongebob is a 30 year old cook\n...",
          starter=r'''
              names = ["Spongebob", "Patrick", "Squidward"]
              ages = [30, 35, 50]
              jobs = ["cook", "unemployed", "cashier"]

              for name, age in zip(names, ages):
                  print(f"{name} is {age} years old")
          ''',
          hints=["zip(names, ages, jobs)", "for name, age, job in ..."],
          tests=[T(expect=["Spongebob is a 30 year old cook", "Patrick is a 35 year old unemployed", "Squidward is a 50 year old cashier"])],
          solution=r'''
              names = ["Spongebob", "Patrick", "Squidward"]
              ages = [30, 35, 50]
              jobs = ["cook", "unemployed", "cashier"]

              for name, age, job in zip(names, ages, jobs):
                  print(f"{name} is a {age} year old {job}")
          ''',
          explain="Three iterables give 3-tuples, unpacked into three loop variables."),
        E("challenge", "Receipt and leaderboard",
          objective="Combine zip() with calculations and sorting.",
          prompt="""
              Write two functions:
              - `receipt(items, prices, quantities)` prints one line per item like `Pizza x2 = $17.98` and
                returns the total as a float (rounded to 2 decimals)
              - `leaderboard(names, scores)` returns a list of (name, score) tuples, highest score first
          """,
          example_in='receipt(["Pizza"], [8.99], [2])', example_out="Pizza x2 = $17.98\n(returns 17.98)",
          starter=r'''
              def receipt(items, prices, quantities):
                  total = 0
                  return total


              def leaderboard(names, scores):
                  return []


              total = receipt(["Pizza", "Soda"], [8.99, 1.50], [2, 3])
              print(f"Total: ${total:.2f}")
              print(leaderboard(["Spongebob", "Patrick", "Sandy"], [80, 55, 97]))
          ''',
          hints=["for item, price, quantity in zip(items, prices, quantities):",
                 'Line: f"{item} x{quantity} = ${price * quantity:.2f}"; add price * quantity to total.',
                 "leaderboard: sorted(zip(names, scores), key=lambda pair: pair[1], reverse=True)"],
          tests=[T(expect=["Pizza x2 = $17.98", "Soda x3 = $4.50", "Total: $22.48"]),
                 T(check="receipt(['a', 'b'], [1.0, 2.5], [3, 2]) == 8.0"),
                 T(check="leaderboard(['Spongebob', 'Patrick', 'Sandy'], [80, 55, 97]) == [('Sandy', 97), ('Spongebob', 80), ('Patrick', 55)]")],
          solution=r'''
              def receipt(items, prices, quantities):
                  total = 0
                  for item, price, quantity in zip(items, prices, quantities):
                      cost = price * quantity
                      print(f"{item} x{quantity} = ${cost:.2f}")
                      total += cost
                  return round(total, 2)


              def leaderboard(names, scores):
                  return sorted(zip(names, scores), key=lambda pair: pair[1], reverse=True)


              total = receipt(["Pizza", "Soda"], [8.99, 1.50], [2, 3])
              print(f"Total: ${total:.2f}")
              print(leaderboard(["Spongebob", "Patrick", "Sandy"], [80, 55, 97]))
          ''',
          explain="zip keeps parallel lists in step. sorted() with a lambda key (lesson 64) ranks the zipped pairs by score."),
    ],
)

# ---------------------------------------------------------------- 066
lesson(
    66,
    summary="""
        Recursion is a function that calls itself from within. It breaks a complex problem into repeatable
        basic steps, which can be solved either iteratively (for/while loops) or recursively. Walking is
        taking a single step many times: the iterative walk(steps) uses a for loop; the recursive version
        calls walk(steps - 1). Without a base condition it raises RecursionError (maximum recursion depth
        exceeded), so `if steps == 0: return` stops it, and printing after the recursive call makes the
        steps count up. Each call adds a frame to the call stack; the frames are resolved from the top once
        the base condition is met, and too many frames (walk(1000)) exceed the limit. Recursion tends to be
        slower but can be simpler to write: factorial iteratively (result *= y in a loop) versus recursively
        (if x == 1 return 1, else return x * factorial(x - 1)); factorial(10) = 3628800.
    """,
    objectives=[
        "Explain recursion as a function that calls itself",
        "Write a base condition that stops the recursion",
        "Describe how the call stack grows and unwinds",
        "Solve the same problem iteratively and recursively and compare them",
    ],
    why="""
        Trees, folders inside folders, divide-and-conquer sorting and many interview problems are naturally
        recursive. The video notes that in data structures and algorithms recursion becomes your best friend.
    """,
    terms=["recursion", "base condition", "recursive case", "call stack", "frame", "RecursionError", "iterative"],
    concepts=[
        C("Recursive function", "A function that calls itself with a smaller version of the problem, e.g. walk(steps - 1)."),
        C("Base condition", "The case that stops the recursion (if steps == 0: return). Without it the calls never end."),
        C("Call stack", "Each call adds a frame on top of a stack. When the base condition is reached, frames are resolved from the top down, like taking CDs off a stack."),
        C("RecursionError", "Python limits how many frames can be on the call stack (about 1000 by default). Too deep: maximum recursion depth exceeded."),
        C("Iterative vs recursive", "Loops are usually faster and don't hit the depth limit; recursion can be shorter and clearer for problems like factorial or trees."),
    ],
    examples=[
        X("Walking: iterative and recursive", r'''
            def walk_iterative(steps):
                for step in range(1, steps + 1):
                    print(f"You take step #{step}")


            def walk_recursive(steps):
                if steps == 0:
                    return
                walk_recursive(steps - 1)
                print(f"You take step #{steps}")


            walk_iterative(3)
            walk_recursive(3)
        ''', "Printing after the recursive call means step 1 prints first, as the stack unwinds."),
        X("Factorial both ways", r'''
            def factorial_iterative(x):
                result = 1
                if x > 0:
                    for y in range(1, x + 1):
                        result *= y
                return result


            def factorial_recursive(x):
                if x == 1:
                    return 1
                else:
                    return x * factorial_recursive(x - 1)


            print(factorial_iterative(10))
            print(factorial_recursive(10))
        ''', "factorial(10) = 10 * 9 * ... * 1 = 3628800 either way."),
        X("Watching the call stack", r'''
            def countdown(n, depth=0):
                print("  " * depth + f"call countdown({n})")
                if n == 0:
                    print("  " * depth + "base condition reached")
                    return
                countdown(n - 1, depth + 1)
                print("  " * depth + f"back in countdown({n})")


            countdown(3)
        ''', "Indentation shows the stack growing, then unwinding from the top."),
    ],
    syntax=[
        S("def f(n):\n    if n == 0:\n        return\n    f(n - 1)", "Base condition first, then the recursive call"),
        S("return x * factorial(x - 1)", "Recursive case that builds a result"),
        S("RecursionError", "Raised when the call stack gets too deep"),
    ],
    mistakes=[
        M("Forgetting the base condition.", "The function calls itself forever until RecursionError. Always decide first: when do I stop?",
          'def walk(steps):\n    print(steps)\n    walk(steps - 1)'),
        M("Not moving toward the base condition.", "Calling walk(steps) instead of walk(steps - 1) never gets smaller, so it never stops."),
        M("Forgetting to return the recursive result.", "`x * factorial(x - 1)` must be returned; without return the function gives None."),
        M("Using recursion for very deep problems.", "walk(1000) hits the recursion limit. Use a loop for long, simple repetition."),
    ],
    accuracy=[
        "The video's recursive factorial uses `if x == 1`. factorial(0) (which is 1 by definition) would then recurse past 0 forever; `if x <= 1: return 1` handles 0 too.",
        "The default recursion limit is about 1000 frames (sys.getrecursionlimit()). Raising it is possible but rarely the right fix.",
    ],
    guided=[
        G("Add the base condition so the recursion stops. Expected output: `3`, `2`, `1`.",
          "def countdown(n):\n    if n == ___:\n        return\n    print(n)\n    countdown(n - 1)\n\ncountdown(3)",
          "def countdown(n):\n    if n == 0:\n        return\n    print(n)\n    countdown(n - 1)\n\ncountdown(3)",
          "Stop when there's nothing left to count."),
    ],
    check=[
        Q("predict", "What is printed?", "1\n2\n3", 'def walk(steps):\n    if steps == 0:\n        return\n    walk(steps - 1)\n    print(steps)\n\nwalk(3)'),
        Q("predict", "What is printed?", "120", 'def factorial(x):\n    if x == 1:\n        return 1\n    return x * factorial(x - 1)\n\nprint(factorial(5))'),
        Q("concept", "What happens if a recursive function has no base condition?", "It keeps calling itself, adding frames to the call stack, until Python raises RecursionError: maximum recursion depth exceeded."),
    ],
    takeaways=[
        "Recursion = a function calling itself on a smaller problem.",
        "Every recursive function needs a base condition.",
        "Each call is a frame on the call stack; too many frames -> RecursionError.",
        "Loops are usually faster; recursion can be simpler to write.",
    ],
    cards=[
        Card("concept", "What is recursion?", "A function that calls itself from within, breaking a problem into repeatable basic steps."),
        Card("concept", "What is a base condition?", "The case where a recursive function stops calling itself and returns, e.g. if steps == 0: return."),
        Card("predict", "What is printed?", "3\n2\n1", 'def walk(steps):\n    if steps == 0:\n        return\n    print(steps)\n    walk(steps - 1)\n\nwalk(3)'),
        Card("syntax", "Write the recursive case of factorial(x).", "return x * factorial(x - 1)"),
        Card("debug", "Why does this crash with RecursionError?", "There's no base condition, so walk keeps calling itself (and goes negative) until the call stack is full.",
             'def walk(steps):\n    walk(steps - 1)\n    print(steps)'),
        Card("explain", "Why might you choose a loop instead of recursion for walking 1000 steps?", "Recursion is usually slower and 1000 calls exceed Python's recursion limit; a loop has neither problem."),
        Card("apply", "Write a recursive sum_to(n) that returns 1 + 2 + ... + n.", "def sum_to(n):\n    if n == 0:\n        return 0\n    return n + sum_to(n - 1)"),
    ],
    exercises=[
        E("beginner", "Walk recursively",
          objective="Turn a loop into a recursive function with a base condition.",
          prompt="""
              Rewrite `walk(steps)` so it calls itself instead of using a loop. It must still print
              `You take step #1` up to `You take step #5`, counting up.
          """,
          example_in="walk(5)", example_out="You take step #1\n...\nYou take step #5",
          starter=r'''
              def walk(steps):
                  for step in range(1, steps + 1):
                      print(f"You take step #{step}")


              walk(5)
          ''',
          hints=["Base condition: if steps == 0: return",
                 "Call walk(steps - 1) first, then print step #steps, so the steps count up."],
          tests=[T(expect=["You take step #1", "You take step #2", "You take step #5"], absent=["#0", "#6", "#-"]),
                 T(check="'walk' in walk.__code__.co_names", name="walk calls itself")],
          solution=r'''
              def walk(steps):
                  if steps == 0:
                      return
                  walk(steps - 1)
                  print(f"You take step #{steps}")


              walk(5)
          ''',
          explain="walk(5) waits for walk(4) ... down to walk(0), which returns. Then each frame prints as the stack unwinds: 1, 2, 3, 4, 5."),
        E("intermediate", "Recursive factorial",
          objective="Return a value built from recursive calls.",
          prompt="""
              Rewrite `factorial(x)` recursively. factorial(0) is 1 by definition, so make your base condition
              handle both 0 and 1.
          """,
          example_in="factorial(10)", example_out="3628800",
          starter=r'''
              def factorial(x):
                  result = 1
                  for y in range(1, x + 1):
                      result *= y
                  return result


              print(factorial(10))
          ''',
          hints=["Base condition: if x <= 1: return 1",
                 "Recursive case: return x * factorial(x - 1)"],
          tests=[T(expect=["3628800"]),
                 T(check="factorial(1) == 1 and factorial(0) == 1 and factorial(5) == 120"),
                 T(check="'factorial' in factorial.__code__.co_names", name="factorial calls itself")],
          solution=r'''
              def factorial(x):
                  if x <= 1:
                      return 1
                  return x * factorial(x - 1)


              print(factorial(10))
          ''',
          explain="factorial(10) = 10 * factorial(9) = ... = 10 * 9 * ... * 1. The base condition returns 1 and the products are built on the way back up."),
        E("problem", "Fix the endless countdown",
          objective="Find and add a missing base condition.",
          prompt="""
              This countdown crashes with RecursionError. Fix it so countdown(3) prints `3`, `2`, `1` and then
              `Liftoff!` (printed by the base condition), and never prints 0 or negative numbers.
          """,
          example_in="countdown(3)", example_out="3\n2\n1\nLiftoff!",
          starter=r'''
              def countdown(n):
                  print(n)
                  countdown(n - 1)


              countdown(3)
          ''',
          hints=["At the top: if n == 0:", 'Inside it: print("Liftoff!") and return.'],
          tests=[T(expect=["3", "2", "1", "Liftoff!"], absent=["0", "-1"]),
                 T(check="'countdown' in countdown.__code__.co_names", name="still recursive")],
          solution=r'''
              def countdown(n):
                  if n == 0:
                      print("Liftoff!")
                      return
                  print(n)
                  countdown(n - 1)


              countdown(3)
          ''',
          explain="The base condition stops the chain at 0 and prints the final message instead of a number."),
        E("challenge", "Recursive toolkit",
          objective="Design recursive functions for numbers and strings.",
          prompt="""
              Write these recursively (each must call itself; no loops):
              - `sum_digits(n)`: sum of the digits of a non-negative int, e.g. 1234 -> 10
              - `reverse(text)`: the string backwards, e.g. "pizza" -> "azzip"
              - `is_palindrome(text)`: True if text reads the same backwards (you may use reverse)
          """,
          example_in='reverse("pizza")', example_out="'azzip'",
          starter=r'''
              def sum_digits(n):
                  pass


              def reverse(text):
                  pass


              def is_palindrome(text):
                  pass
          ''',
          hints=["sum_digits: base condition n < 10 -> return n; otherwise n % 10 + sum_digits(n // 10).",
                 'reverse: base condition text == "" -> return ""; otherwise reverse(text[1:]) + text[0].',
                 "is_palindrome can simply return text == reverse(text)."],
          tests=[T(check="sum_digits(1234) == 10 and sum_digits(7) == 7 and sum_digits(0) == 0"),
                 T(check="reverse('pizza') == 'azzip' and reverse('') == '' and reverse('a') == 'a'"),
                 T(check="is_palindrome('racecar') and not is_palindrome('pizza')"),
                 T(check="'sum_digits' in sum_digits.__code__.co_names and 'reverse' in reverse.__code__.co_names", name="both are recursive")],
          solution=r'''
              def sum_digits(n):
                  if n < 10:
                      return n
                  return n % 10 + sum_digits(n // 10)


              def reverse(text):
                  if text == "":
                      return ""
                  return reverse(text[1:]) + text[0]


              def is_palindrome(text):
                  return text == reverse(text)
          ''',
          explain="Each call handles one piece (the last digit, the first character) and hands a smaller problem to the next call until the base condition."),
    ],
)

# ---------------------------------------------------------------- 067
lesson(
    67,
    summary="""
        An exception is an event that interrupts the normal flow of a program. Examples: ZeroDivisionError
        (1 / 0), TypeError (an operation on the wrong data type, like 1 + "1") and ValueError (typecasting
        the wrong kind of value, like int("pizza")). To handle them gracefully: put dangerous code (anything
        using user input) in a `try` block; add `except ZeroDivisionError:` and `except ValueError:` blocks
        (they can be chained) with alternative code. Catching everything with `except Exception:` is too
        broad and considered bad practice, because you should tell the user exactly what went wrong; use it
        only as a last resort after the specific blocks. The `finally` block always executes, exception or
        not, and is used for cleanup such as closing files.
    """,
    objectives=[
        "Recognise ZeroDivisionError, TypeError and ValueError",
        "Wrap dangerous code in try and handle specific exceptions with except",
        "Chain several except blocks and add a last-resort except Exception",
        "Use finally for code that must always run",
    ],
    why="""
        Users type anything, files go missing and networks fail. Exception handling is what keeps a program
        running and lets it tell the user exactly what went wrong instead of crashing.
    """,
    terms=["exception", "try", "except", "finally", "ZeroDivisionError", "TypeError", "ValueError", "Exception"],
    concepts=[
        C("Exception", "An event that interrupts the normal flow of a program. Unhandled, it stops the program with a traceback."),
        C("try", "Put dangerous code here (e.g. anything using user input). If an exception happens, Python jumps to a matching except block."),
        C("except", "`except ValueError:` runs only for that exception type. You can chain several except blocks; the first match wins."),
        C("except Exception", "Catches (almost) all exceptions. Too broad as your only handler; use it as a last resort after the specific ones."),
        C("finally", "Always executes, whether an exception happened or not. Used for cleanup, like closing a file."),
    ],
    examples=[
        X("Three common exceptions", r'''
            try:
                1 / 0
            except ZeroDivisionError as error:
                print("ZeroDivisionError:", error)

            try:
                1 + "1"
            except TypeError as error:
                print("TypeError:", error)

            try:
                int("pizza")
            except ValueError as error:
                print("ValueError:", error)
        ''', "Each one would normally crash the program. `as error` lets you see Python's message."),
        X("The video's program", r'''
            try:
                number = int(input("Enter a number: "))
                print(1 / number)
            except ZeroDivisionError:
                print("You can't divide by zero!")
            except ValueError:
                print("Enter only numbers please!")
            except Exception:
                print("Something went wrong!")
            finally:
                print("Do some cleanup here")
        ''', "Try entering 0, pizza and 4. The finally line prints every time.", stdin=["0"]),
    ],
    syntax=[
        S("try:\n    ...\nexcept ValueError:\n    ...", "Handle one exception type"),
        S("except ZeroDivisionError:", "Chain another except block"),
        S("except Exception:", "Last-resort catch-all"),
        S("finally:", "Always runs"),
        S("except ValueError as error:", "Get the exception object"),
    ],
    mistakes=[
        M("Only catching `except Exception:`.", "The user just sees 'Something went wrong'. Catch specific exceptions first so you can say exactly what happened."),
        M("Putting except Exception before the specific blocks.", "The first matching block wins, so the specific ones never run. Put the catch-all last."),
        M("Putting cleanup at the end of the try block.", "It's skipped when an exception happens. Put it in finally."),
        M("Wrapping the whole program in one try.", "Keep only the dangerous lines in try so you know what can fail."),
    ],
    accuracy=[
        "A bare `except:` (no type) catches even KeyboardInterrupt and SystemExit, which is worse than except Exception.",
        "The official Python documentation lists all built-in exceptions under 'Built-in Exceptions'.",
    ],
    guided=[
        G("Handle the ValueError. With input `pizza` the program should print `Enter only numbers please!`.",
          'try:\n    number = int(input("Enter a number: "))\n    print(1 / number)\nexcept ___:\n    print("Enter only numbers please!")',
          'try:\n    number = int(input("Enter a number: "))\n    print(1 / number)\nexcept ValueError:\n    print("Enter only numbers please!")',
          "int('pizza') raises which exception?", stdin=["pizza"]),
    ],
    check=[
        Q("predict", "What is printed?", "You can't divide by zero!\nDone", 'try:\n    print(1 / 0)\nexcept ZeroDivisionError:\n    print("You can\'t divide by zero!")\nfinally:\n    print("Done")'),
        Q("predict", "What is printed?", "TypeError", 'try:\n    print(1 + "1")\nexcept ValueError:\n    print("ValueError")\nexcept TypeError:\n    print("TypeError")'),
        Q("concept", "Why is catching only `except Exception` considered bad practice?", "It's too broad: you can't tell the user what went wrong exactly, and it can hide bugs. Catch specific exceptions first and use Exception only as a last resort."),
    ],
    takeaways=[
        "Dangerous code (user input!) goes in try.",
        "Catch specific exceptions with chained except blocks.",
        "except Exception is a last resort, placed last.",
        "finally always runs: use it for cleanup.",
    ],
    cards=[
        Card("concept", "What is an exception?", "An event that interrupts the normal flow of a program, like ZeroDivisionError, TypeError or ValueError."),
        Card("concept", "When does a finally block run?", "Always, whether or not an exception happened. It's used for cleanup."),
        Card("predict", "What is printed?", "Enter only numbers please!", 'try:\n    number = int("pizza")\nexcept ZeroDivisionError:\n    print("You can\'t divide by zero!")\nexcept ValueError:\n    print("Enter only numbers please!")'),
        Card("syntax", "Which exception does 1 + \"1\" raise?", "TypeError (unsupported operand types for +: 'int' and 'str')."),
        Card("debug", "Why does the ZeroDivisionError message never print for input 0?", "except Exception comes first and catches it. Put specific except blocks before the catch-all.",
             'try:\n    print(1 / int(input()))\nexcept Exception:\n    print("Something went wrong")\nexcept ZeroDivisionError:\n    print("You can\'t divide by zero!")'),
        Card("explain", "Why does the video call user input 'dangerous code'?", "A user can type anything (0, words, nothing), and converting or dividing it can raise exceptions."),
        Card("apply", "You open a file in a try block. Where should closing it go?", "In a finally block, so it's closed even if an exception happens."),
    ],
    exercises=[
        E("beginner", "Safe division",
          objective="Handle ZeroDivisionError and ValueError.",
          prompt="""
              The program crashes on `0` and on `pizza`. Add try/except so it prints
              `You can't divide by zero!` for 0 and `Enter only numbers please!` for non-numbers.
          """,
          example_in="0", example_out="You can't divide by zero!",
          starter=r'''
              number = int(input("Enter a number: "))
              print(1 / number)
          ''',
          hints=["Indent both lines under try:",
                 "Add except ZeroDivisionError: and except ValueError: blocks."],
          tests=[T(stdin=["0"], expect=["You can't divide by zero!"]),
                 T(stdin=["pizza"], expect=["Enter only numbers please!"]),
                 T(stdin=["4"], expect=["0.25"], absent=["divide by zero", "numbers"])],
          solution=r'''
              try:
                  number = int(input("Enter a number: "))
                  print(1 / number)
              except ZeroDivisionError:
                  print("You can't divide by zero!")
              except ValueError:
                  print("Enter only numbers please!")
          ''',
          explain="int('pizza') raises ValueError and 1 / 0 raises ZeroDivisionError. Each except block handles its own type."),
        E("intermediate", "Always clean up",
          objective="Use finally for code that must always run.",
          prompt="""
              `Do some cleanup here` should print every time, but in the starter it only prints when nothing goes
              wrong. Fix it with a finally block.
          """,
          example_in="0", example_out="You can't divide by zero!\nDo some cleanup here",
          starter=r'''
              try:
                  number = int(input("Enter a number: "))
                  print(1 / number)
                  print("Do some cleanup here")
              except ZeroDivisionError:
                  print("You can't divide by zero!")
              except ValueError:
                  print("Enter only numbers please!")
          ''',
          hints=["Move the cleanup print out of try.", "Add `finally:` after the except blocks and put it there."],
          tests=[T(stdin=["0"], expect=["You can't divide by zero!", "Do some cleanup here"]),
                 T(stdin=["pizza"], expect=["Enter only numbers please!", "Do some cleanup here"]),
                 T(stdin=["2"], expect=["0.5", "Do some cleanup here"])],
          solution=r'''
              try:
                  number = int(input("Enter a number: "))
                  print(1 / number)
              except ZeroDivisionError:
                  print("You can't divide by zero!")
              except ValueError:
                  print("Enter only numbers please!")
              finally:
                  print("Do some cleanup here")
          ''',
          explain="finally runs whether the try block finished or an except block handled an error."),
        E("problem", "A safe_divide function",
          objective="Catch specific exceptions and a last-resort catch-all inside a function.",
          prompt="""
              Write `safe_divide(a, b)` that returns `a / b`, except:
              - ZeroDivisionError -> return `"You can't divide by zero!"`
              - TypeError (e.g. a string) -> return `"Numbers only, please!"`
              - any other exception -> return `"Something went wrong"`
          """,
          example_in='safe_divide(1, "1")', example_out="'Numbers only, please!'",
          starter=r'''
              def safe_divide(a, b):
                  return a / b
          ''',
          hints=["return a / b inside try:",
                 "Chain except ZeroDivisionError: and except TypeError:",
                 "except Exception: goes last."],
          tests=[T(check="safe_divide(10, 4) == 2.5"),
                 T(check="safe_divide(1, 0) == \"You can't divide by zero!\""),
                 T(check="safe_divide(1, '1') == 'Numbers only, please!'"),
                 T(check="safe_divide(10 ** 400, 1) == 'Something went wrong'", name="unexpected errors hit the catch-all")],
          solution=r'''
              def safe_divide(a, b):
                  try:
                      return a / b
                  except ZeroDivisionError:
                      return "You can't divide by zero!"
                  except TypeError:
                      return "Numbers only, please!"
                  except Exception:
                      return "Something went wrong"
          ''',
          explain="Specific handlers come first so the message is precise. 10 ** 400 / 1 is too big for a float (OverflowError), which only the catch-all handles."),
        E("challenge", "Ask until it works",
          objective="Combine exception handling with a loop.",
          prompt="""
              Keep asking `Enter a number: ` until the user enters a valid, non-zero number. Print the right
              message for each bad attempt, then print `1 / N = result` and `Attempts: K`.
          """,
          example_in="pizza\n0\n4", example_out="Enter only numbers please!\nYou can't divide by zero!\n1 / 4 = 0.25\nAttempts: 3",
          starter=r'''
              attempts = 0
              try:
                  attempts += 1
                  number = int(input("Enter a number: "))
                  print(f"1 / {number} = {1 / number}")
              except ZeroDivisionError:
                  print("You can't divide by zero!")
              except ValueError:
                  print("Enter only numbers please!")
          ''',
          hints=["Wrap everything in `while True:`.",
                 "After the successful print, use break to leave the loop.",
                 "Print Attempts after the loop."],
          tests=[T(stdin=["pizza", "0", "4"], expect=["Enter only numbers please!", "You can't divide by zero!", "1 / 4 = 0.25", "Attempts: 3"]),
                 T(stdin=["8"], expect=["1 / 8 = 0.125", "Attempts: 1"], absent=["Enter only", "divide by zero"]),
                 T(stdin=["x", "y", "-2"], expect=["1 / -2 = -0.5", "Attempts: 3"])],
          solution=r'''
              attempts = 0
              while True:
                  try:
                      attempts += 1
                      number = int(input("Enter a number: "))
                      print(f"1 / {number} = {1 / number}")
                      break
                  except ZeroDivisionError:
                      print("You can't divide by zero!")
                  except ValueError:
                      print("Enter only numbers please!")
              print(f"Attempts: {attempts}")
          ''',
          explain="When an exception happens, break is skipped and the loop asks again. Only a successful division reaches break."),
    ],
)

# ---------------------------------------------------------------- 068
lesson(
    68,
    summary="""
        File detection is the first step of a mini-series on file handling. Import the `os` (operating
        system) module, which lets Python interact with the operating system. With a `file_path` string you
        can use a relative path (relative to your Python file: "test.txt", or "stuff/test.txt" if the file is
        inside a stuff folder) or an absolute path (the full location, e.g. on the desktop).
        `os.path.exists(file_path)` returns True or False; the file extension must be correct (test.pdf
        doesn't exist if the file is test.txt). In absolute Windows paths a backslash starts an escape
        sequence, so use double backslashes or forward slashes. `os.path.isfile()` checks that the location is
        a file, and `os.path.isdir()` checks that it is a directory (folder).
    """,
    objectives=[
        "Import os and check whether a path exists with os.path.exists",
        "Tell relative and absolute file paths apart",
        "Distinguish files from directories with isfile and isdir",
        "Avoid backslash escape problems in Windows paths",
    ],
    why="""
        Before reading or writing a file you should know whether it's there. Scripts that process
        downloads, logs or configs check paths all the time.
    """,
    terms=["os module", "file path", "relative path", "absolute path", "os.path.exists", "os.path.isfile", "os.path.isdir", "escape sequence"],
    concepts=[
        C("os module", "`import os` gives access to operating-system features. os.path contains functions for working with paths."),
        C("Relative path", "A path starting from the folder your program runs in: 'test.txt' (right next to it) or 'stuff/test.txt' (inside a stuff folder)."),
        C("Absolute path", "The full location from the top of the drive, e.g. 'C:/Users/you/Desktop/test.txt'."),
        C("exists / isfile / isdir", "os.path.exists(p) is True if anything is at p. isfile(p) is True only for files; isdir(p) only for directories (folders)."),
        C("Backslashes", "In a normal string '\\t' is a tab and '\\n' a newline. In Windows paths use '\\\\' (double backslash) or forward slashes '/'."),
    ],
    examples=[
        X("Does it exist?", r'''
            import os

            open("test.txt", "w").close()   # setup: creates an empty file (writing files is the next lesson)

            file_path = "test.txt"
            if os.path.exists(file_path):
                print(f"The location '{file_path}' exists")
            else:
                print("That location doesn't exist")

            print(os.path.exists("test.pdf"))
        ''', "The extension matters: test.pdf is a different (missing) file."),
        X("File or directory?", r'''
            import os

            os.makedirs("stuff", exist_ok=True)        # setup: a folder
            open("stuff/test.txt", "w").close()       # setup: a file inside it

            for file_path in ["stuff/test.txt", "stuff", "stuff/nothing.txt"]:
                if os.path.exists(file_path):
                    print(f"The location '{file_path}' exists")
                    if os.path.isfile(file_path):
                        print("That is a file")
                    elif os.path.isdir(file_path):
                        print("That is a directory")
                else:
                    print(f"'{file_path}' doesn't exist")
        ''', "A nested if checks what kind of thing is at the path."),
        X("The backslash trap", r'''
            bad = "C:\new\test.txt"
            print(bad)                         # \n and \t became a newline and a tab!
            print("C:\\new\\test.txt")         # double backslashes
            print("C:/new/test.txt")           # forward slashes also work
        ''', "Escape sequences change the string. Double the backslashes or use forward slashes."),
    ],
    syntax=[
        S("import os", "Import the operating-system module"),
        S("os.path.exists(path)", "True if anything is at path"),
        S("os.path.isfile(path)", "True if path is a file"),
        S("os.path.isdir(path)", "True if path is a directory"),
        S('"stuff/test.txt"', "Relative path into a folder"),
        S('"C:\\\\Users\\\\you\\\\Desktop\\\\test.txt"', "Absolute Windows path with escaped backslashes"),
    ],
    mistakes=[
        M("Getting the extension wrong.", "test.pdf and test.txt are different files. Check the real extension (Properties on Windows)."),
        M("Forgetting the folder in a relative path.", "If test.txt moved into stuff/, the path must be 'stuff/test.txt'."),
        M("Single backslashes in a Windows path.", "'\\t' becomes a tab. Use '\\\\' or '/'.", 'file_path = "C:\\Desktop\\test.txt"'),
        M("Using exists() when you need a file.", "exists() is True for folders too. Use isfile() before treating the path as a file."),
    ],
    accuracy=[
        "Relative paths are relative to the current working directory, which is usually (not always) the folder of your Python file. In an IDE it's normally the project folder.",
        "A path like \"C:\\Users\\...\" is actually a SyntaxError in Python 3, because \\U starts a unicode escape. Raw strings (r\"C:\\Users\\test.txt\") are another common fix.",
    ],
    guided=[
        G("Complete the check so the program prints `The location 'test.txt' exists`.",
          'import os\n\nopen("test.txt", "w").close()   # setup\n\nfile_path = "test.txt"\nif os.path.___(file_path):\n    print(f"The location \'{file_path}\' exists")\nelse:\n    print("That location doesn\'t exist")',
          'import os\n\nopen("test.txt", "w").close()   # setup\n\nfile_path = "test.txt"\nif os.path.exists(file_path):\n    print(f"The location \'{file_path}\' exists")\nelse:\n    print("That location doesn\'t exist")',
          "The method's name says whether the location is there."),
    ],
    check=[
        Q("predict", "What is printed?", "False", 'import os\nprint(os.path.exists("definitely_missing_file.pdf"))'),
        Q("predict", "What is printed? (\".\" means the current folder.)", "True\nFalse", 'import os\nprint(os.path.isdir("."))\nprint(os.path.isfile("."))'),
        Q("concept", "What's the difference between a relative and an absolute file path?", "A relative path starts from the current folder (e.g. stuff/test.txt); an absolute path is the full location from the root of the drive (e.g. C:/Users/you/Desktop/test.txt)."),
    ],
    takeaways=[
        "import os, then use os.path.exists / isfile / isdir.",
        "Relative paths start from your program's folder; absolute paths are complete.",
        "Extensions matter.",
        "In Windows paths, use \\\\ or / instead of single backslashes.",
    ],
    cards=[
        Card("concept", "What does os.path.exists(path) return?", "True if a file or directory exists at path, otherwise False."),
        Card("syntax", "Check whether path is a directory.", "os.path.isdir(path)"),
        Card("predict", "What is printed?", "10", 'print(len("C:\\test.txt"))'),
        Card("predict", "What is printed?", "False", 'import os\nprint(os.path.isfile("no_such_folder/test.txt"))'),
        Card("debug", "This path is meant to point at test.txt on the desktop. What's wrong?", "\\t is a tab escape sequence (and \\U is an error). Use double backslashes or forward slashes.",
             'file_path = "C:\\Desktop\\test.txt"'),
        Card("explain", "test.txt was moved into a folder called stuff. Why does os.path.exists('test.txt') now return False?", "The relative path is checked from the program's folder, where the file no longer is. Use 'stuff/test.txt'."),
        Card("apply", "Print 'That is a file' only if path exists and is a file.", 'if os.path.isfile(path):\n    print("That is a file")'),
    ],
    exercises=[
        E("beginner", "Is test.txt there?",
          objective="Use os.path.exists with an if/else.",
          prompt="""
              The setup line creates test.txt. Write an if/else that prints `The location 'test.txt' exists`
              if the path exists, otherwise `That location doesn't exist`.
          """,
          example_in="(no input)", example_out="The location 'test.txt' exists",
          starter=r'''
              import os

              open("test.txt", "w").close()   # setup: creates an empty file

              file_path = "test.txt"
              # write the if/else here
          ''',
          hints=["if os.path.exists(file_path):",
                 "print(f\"The location '{file_path}' exists\")"],
          tests=[T(expect=["The location 'test.txt' exists"], absent=["doesn't exist"])],
          solution=r'''
              import os

              open("test.txt", "w").close()   # setup: creates an empty file

              file_path = "test.txt"
              if os.path.exists(file_path):
                  print(f"The location '{file_path}' exists")
              else:
                  print("That location doesn't exist")
          ''',
          explain="exists() returns a boolean, so it can go straight into the if statement."),
        E("intermediate", "It moved into a folder",
          objective="Write a relative path into a subfolder.",
          prompt="""
              The setup puts notes.txt inside a folder called stuff. The program says it doesn't exist. Fix
              `file_path` so it prints `The location 'stuff/notes.txt' exists`.
          """,
          example_in="(no input)", example_out="The location 'stuff/notes.txt' exists",
          starter=r'''
              import os

              os.makedirs("stuff", exist_ok=True)      # setup: a folder
              open("stuff/notes.txt", "w").close()    # setup: a file inside it

              file_path = "notes.txt"
              if os.path.exists(file_path):
                  print(f"The location '{file_path}' exists")
              else:
                  print("That location doesn't exist")
          ''',
          hints=["The path has to go through the folder first.", 'file_path = "stuff/notes.txt"'],
          tests=[T(expect=["The location 'stuff/notes.txt' exists"], absent=["doesn't exist"])],
          solution=r'''
              import os

              os.makedirs("stuff", exist_ok=True)      # setup: a folder
              open("stuff/notes.txt", "w").close()    # setup: a file inside it

              file_path = "stuff/notes.txt"
              if os.path.exists(file_path):
                  print(f"The location '{file_path}' exists")
              else:
                  print("That location doesn't exist")
          ''',
          explain="A relative path starts in the current folder, so it must include the stuff/ folder."),
        E("problem", "File, folder or nothing?",
          objective="Combine exists, isfile and isdir.",
          prompt="""
              Write `describe(path)` that returns `"That is a file"`, `"That is a directory"` or
              `"That location doesn't exist"`.
          """,
          example_in='describe("reports")', example_out="'That is a directory'",
          starter=r'''
              import os

              os.makedirs("reports", exist_ok=True)      # setup
              open("reports/jan.txt", "w").close()      # setup


              def describe(path):
                  if os.path.exists(path):
                      return "That is a file"
                  return "That location doesn't exist"


              print(describe("reports/jan.txt"))
              print(describe("reports"))
              print(describe("reports/feb.txt"))
          ''',
          hints=["Check isfile first, then isdir.",
                 "Anything else doesn't exist (for files and folders)."],
          tests=[T(check="describe('reports/jan.txt') == 'That is a file'"),
                 T(check="describe('reports') == 'That is a directory'"),
                 T(check="describe('reports/feb.txt') == \"That location doesn't exist\""),
                 T(expect=["That is a file", "That is a directory", "That location doesn't exist"])],
          solution=r'''
              import os

              os.makedirs("reports", exist_ok=True)      # setup
              open("reports/jan.txt", "w").close()      # setup


              def describe(path):
                  if os.path.isfile(path):
                      return "That is a file"
                  elif os.path.isdir(path):
                      return "That is a directory"
                  return "That location doesn't exist"


              print(describe("reports/jan.txt"))
              print(describe("reports"))
              print(describe("reports/feb.txt"))
          ''',
          explain="exists() can't tell files from folders. isfile and isdir can, and both are False for a missing path."),
        E("challenge", "Find the config file",
          objective="Search candidate paths and count what kinds of locations they are.",
          prompt="""
              Write:
              - `find_first_file(paths)`: the first path in the list that is a **file**, or None
              - `count_kinds(paths)`: a dict `{"files": ..., "dirs": ..., "missing": ...}`
          """,
          example_in='find_first_file(["settings", "settings/app.cfg"])', example_out="'settings/app.cfg'",
          starter=r'''
              import os

              os.makedirs("settings", exist_ok=True)       # setup
              open("settings/app.cfg", "w").close()       # setup
              open("backup.cfg", "w").close()             # setup


              def find_first_file(paths):
                  pass


              def count_kinds(paths):
                  pass


              candidates = ["app.cfg", "settings", "settings/app.cfg", "backup.cfg"]
              print(find_first_file(candidates))
              print(count_kinds(candidates))
          ''',
          hints=["Loop over paths and return the first one where os.path.isfile(path) is True; return None after the loop.",
                 'Start counts at {"files": 0, "dirs": 0, "missing": 0} and add 1 to the right key.'],
          tests=[T(check="find_first_file(['app.cfg', 'settings', 'settings/app.cfg', 'backup.cfg']) == 'settings/app.cfg'"),
                 T(check="find_first_file(['settings', 'nope.cfg']) is None"),
                 T(check="count_kinds(['app.cfg', 'settings', 'settings/app.cfg', 'backup.cfg']) == {'files': 2, 'dirs': 1, 'missing': 1}"),
                 T(check="count_kinds([]) == {'files': 0, 'dirs': 0, 'missing': 0}")],
          solution=r'''
              import os

              os.makedirs("settings", exist_ok=True)       # setup
              open("settings/app.cfg", "w").close()       # setup
              open("backup.cfg", "w").close()             # setup


              def find_first_file(paths):
                  for path in paths:
                      if os.path.isfile(path):
                          return path
                  return None


              def count_kinds(paths):
                  counts = {"files": 0, "dirs": 0, "missing": 0}
                  for path in paths:
                      if os.path.isfile(path):
                          counts["files"] += 1
                      elif os.path.isdir(path):
                          counts["dirs"] += 1
                      else:
                          counts["missing"] += 1
                  return counts


              candidates = ["app.cfg", "settings", "settings/app.cfg", "backup.cfg"]
              print(find_first_file(candidates))
              print(count_kinds(candidates))
          ''',
          explain="The folder 'settings' exists but isn't a file, so find_first_file skips it. That's why isfile beats exists here."),
    ],
)
