from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 077
lesson(
    77,
    summary="""
        A data class is a special kind of class designed mostly for holding data, without the boilerplate of a
        regular class. A normal Person class needs a hand-written __init__ (name, age, is_alive), __repr__ (a
        string representation used when you print the object) and __eq__ (to compare two objects). With
        `from dataclasses import dataclass` and the `@dataclass` decorator you only list the attributes with
        their types, e.g. `name: str`, `age: int`, `is_alive: bool = True` (a default value), and __init__,
        __repr__ and __eq__ are generated for you: printing shows `Person(name='Spongebob', age=30,
        is_alive=True)` and `person1 == person2` compares the attributes. A `__post_init__(self)` method runs
        right after the constructor, good for verification (raise ValueError("Age cannot be negative")).
        `@dataclass(frozen=True)` makes objects immutable (changing an attribute raises
        FrozenInstanceError). `password: str = field(repr=False)` (import field too) hides an attribute when
        the object is printed.
    """,
    objectives=[
        "Replace a boilerplate class with @dataclass and typed attributes",
        "Use default values and rely on the generated __init__, __repr__ and __eq__",
        "Validate attributes in __post_init__",
        "Make objects immutable with frozen=True and hide attributes with field(repr=False)",
    ],
    why="""
        Many classes exist just to carry data: a user, a product, a point, a settings record. Data classes let
        you declare them in a few readable lines and get correct printing and comparison for free.
    """,
    terms=["data class", "@dataclass", "boilerplate", "__repr__", "__eq__", "type annotation", "default value",
           "__post_init__", "frozen", "FrozenInstanceError", "field(repr=False)"],
    concepts=[
        C("@dataclass", "A decorator from the dataclasses module. It reads the annotated attributes (name: str, ...) and writes __init__, __repr__ and __eq__ for you."),
        C("Attributes with types", "Inside the class body write `name: str`, `age: int`. The types document what's expected; Python doesn't enforce them."),
        C("Default values", "`is_alive: bool = True` makes the argument optional. Attributes with defaults must come after those without."),
        C("__post_init__", "If defined, it's called automatically after the generated __init__. Use it to verify values (raise ValueError) or compute extra attributes."),
        C("frozen=True", "@dataclass(frozen=True) makes objects immutable: assigning to an attribute raises dataclasses.FrozenInstanceError."),
        C("field(repr=False)", "field() customises one attribute. repr=False keeps it out of the printed representation (e.g. a password)."),
    ],
    examples=[
        X("A regular class vs a data class", r'''
            from dataclasses import dataclass


            class PersonClassic:
                def __init__(self, name, age, is_alive=True):
                    self.name = name
                    self.age = age
                    self.is_alive = is_alive

                def __repr__(self):
                    return f"PersonClassic(name={self.name!r}, age={self.age}, is_alive={self.is_alive})"

                def __eq__(self, other):
                    return (self.name, self.age, self.is_alive) == (other.name, other.age, other.is_alive)


            @dataclass
            class Person:
                name: str
                age: int
                is_alive: bool = True


            person1 = Person("Spongebob", 30)
            person2 = Person("Patrick", 35)
            print(PersonClassic("Spongebob", 30))
            print(person1)
            print(person2)
            print(person1 == person2)
            print(person1 == Person("Spongebob", 30))
        ''', "Three lines of attributes replace all the boilerplate: printing and == work out of the box."),
        X("Verification with __post_init__", r'''
            from dataclasses import dataclass


            @dataclass
            class Person:
                name: str
                age: int
                is_alive: bool = True

                def __post_init__(self):
                    if self.age < 0:
                        raise ValueError("Age cannot be negative")


            print(Person("Patrick", 35))
            try:
                Person("Spongebob", -1)
            except ValueError as e:
                print(f"ValueError: {e}")
        ''', "__post_init__ runs right after the constructor, like a setter check."),
        X("frozen=True and a hidden password", r'''
            from dataclasses import dataclass, field, FrozenInstanceError


            @dataclass(frozen=True)
            class Person:
                name: str
                age: int
                password: str = field(repr=False)
                is_alive: bool = True


            person1 = Person("Spongebob", 30, "pineapple1")
            person2 = Person("Patrick", 35, "password")
            print(person1)
            print(person2)

            try:
                person1.age = -1
            except FrozenInstanceError as e:
                print(f"FrozenInstanceError: {e}")
        ''', "The password isn't shown when printing, and frozen objects can't be changed after creation."),
    ],
    syntax=[
        S("from dataclasses import dataclass, field", "Imports"),
        S("@dataclass\nclass Person:\n    name: str\n    age: int\n    is_alive: bool = True", "A data class with a default"),
        S("def __post_init__(self):", "Runs after the generated __init__"),
        S("@dataclass(frozen=True)", "Immutable objects"),
        S("password: str = field(repr=False)", "Hide an attribute when printing"),
    ],
    mistakes=[
        M("Forgetting the import.", "NameError: name 'dataclass' is not defined. Add `from dataclasses import dataclass` (and field if you use it)."),
        M("Putting an attribute without a default after one with a default.", "TypeError: non-default argument follows default argument. Put attributes with defaults last.",
          "@dataclass\nclass Person:\n    is_alive: bool = True\n    name: str"),
        M("Writing your own __init__ in a data class.", "It replaces the generated one, so you lose the benefit. Use __post_init__ for extra logic."),
        M("Expecting the types to be enforced.", "Person(\"Spongebob\", \"thirty\") is accepted. Validate in __post_init__ if it matters."),
        M("Trying to change a frozen object.", "Create a new object instead, e.g. dataclasses.replace(person, age=31) (beyond the video)."),
    ],
    accuracy=[
        "In the video the new attribute password is added before is_alive in the call; here it's declared before is_alive too, because an attribute without a default can't follow one with a default.",
        "field(repr=False) only hides the value when printing; it's still stored on the object and still used by ==.",
        "@dataclass(order=True) (beyond the video) also generates <, >, etc., so objects can be sorted.",
    ],
    guided=[
        G("Turn the class into a data class. Expected output: `Person(name='Sandy', age=27, is_alive=True)`.",
          "from dataclasses import ___\n\n\n@___\nclass Person:\n    name: str\n    age: int\n    is_alive: bool = True\n\n\nprint(Person(\"Sandy\", 27))",
          "from dataclasses import dataclass\n\n\n@dataclass\nclass Person:\n    name: str\n    age: int\n    is_alive: bool = True\n\n\nprint(Person(\"Sandy\", 27))",
          "Import the decorator and put it right above the class."),
    ],
    check=[
        Q("predict", "What is printed?", "Person(name='Patrick', age=35, is_alive=True)\nFalse", r'''
            from dataclasses import dataclass

            @dataclass
            class Person:
                name: str
                age: int
                is_alive: bool = True

            p = Person("Patrick", 35)
            print(p)
            print(p == Person("Patrick", 36))
        '''),
        Q("predict", "What is printed?", "Account(user='sandy')", r'''
            from dataclasses import dataclass, field

            @dataclass
            class Account:
                user: str
                password: str = field(repr=False, default="")

            print(Account("sandy", "acorns"))
        '''),
        Q("concept", "Which three special methods does @dataclass generate for you (as shown in the video)?", "__init__ (the constructor), __repr__ (the printed representation) and __eq__ (comparing two objects with ==)."),
    ],
    takeaways=[
        "@dataclass + typed attributes = __init__, __repr__ and __eq__ for free.",
        "Defaults go last: is_alive: bool = True.",
        "__post_init__ is the place for validation.",
        "frozen=True makes objects immutable; field(repr=False) hides an attribute when printing.",
    ],
    cards=[
        Card("concept", "What is a data class designed for?", "Holding data without writing the boilerplate (__init__, __repr__, __eq__) of a regular class."),
        Card("syntax", "Declare a data class Point with x: int and y: int (default 0).", "from dataclasses import dataclass\n\n@dataclass\nclass Point:\n    x: int\n    y: int = 0"),
        Card("predict", "What is printed?", "True", 'from dataclasses import dataclass\n\n@dataclass\nclass Point:\n    x: int\n    y: int\n\nprint(Point(1, 2) == Point(1, 2))'),
        Card("debug", "Why does this class definition raise TypeError?", "An attribute without a default (name) follows one with a default. Move is_alive last.",
             "@dataclass\nclass Person:\n    is_alive: bool = True\n    name: str"),
        Card("explain", "When does __post_init__ run, and what is it good for?", "Automatically, right after the generated __init__. It's good for validating values (raise ValueError) or computing extra attributes."),
        Card("apply", "Make Settings objects impossible to change after creation.", "@dataclass(frozen=True)\nclass Settings:\n    ..."),
        Card("syntax", "Hide api_key: str when the object is printed.", "api_key: str = field(repr=False)"),
    ],
    exercises=[
        E("beginner", "Goodbye boilerplate",
          objective="Rewrite a regular class as a data class.",
          prompt="""
              The starter's Person class has no __repr__ or __eq__, so printing shows a memory address and equal
              people compare as False. Turn it into a data class with `name: str`, `age: int` and
              `is_alive: bool = True`.
          """,
          example_in='print(Person("Spongebob", 30))', example_out="Person(name='Spongebob', age=30, is_alive=True)",
          starter=r'''
              class Person:
                  def __init__(self, name, age, is_alive=True):
                      self.name = name
                      self.age = age
                      self.is_alive = is_alive


              person1 = Person("Spongebob", 30)
              person2 = Person("Patrick", 35)
              print(person1)
              print(person2)
              print(person1 == Person("Spongebob", 30))
          ''',
          hints=["from dataclasses import dataclass, then put @dataclass above the class.",
                 "Replace __init__ with three annotated lines: name: str, age: int, is_alive: bool = True."],
          tests=[T(expect=["Person(name='Spongebob', age=30, is_alive=True)", "Person(name='Patrick', age=35, is_alive=True)", "True"]),
                 T(check="__import__('dataclasses').is_dataclass(Person)", name="Person is a data class"),
                 T(check="Person('Sandy', 27, False).is_alive is False and Person('Sandy', 27) == Person('Sandy', 27)")],
          solution=r'''
              from dataclasses import dataclass


              @dataclass
              class Person:
                  name: str
                  age: int
                  is_alive: bool = True


              person1 = Person("Spongebob", 30)
              person2 = Person("Patrick", 35)
              print(person1)
              print(person2)
              print(person1 == Person("Spongebob", 30))
          ''',
          explain="@dataclass generates __init__, __repr__ and __eq__ from the annotated attributes."),
        E("intermediate", "No negative ages",
          objective="Validate attributes with __post_init__.",
          prompt="""
              Add a `__post_init__` method that raises `ValueError("Age cannot be negative")` when age is below 0.
          """,
          example_in='Person("Spongebob", -1)', example_out="ValueError: Age cannot be negative",
          starter=r'''
              from dataclasses import dataclass


              @dataclass
              class Person:
                  name: str
                  age: int
                  is_alive: bool = True


              print(Person("Patrick", 35))
          ''',
          hints=["def __post_init__(self):", "if self.age < 0: raise ValueError(\"Age cannot be negative\")"],
          tests=[T(expect=["Person(name='Patrick', age=35, is_alive=True)"]),
                 T(check="raises(ValueError, Person, 'Spongebob', -1)", name="negative age rejected"),
                 T(check="Person('Baby', 0).age == 0", name="age 0 is allowed")],
          solution=r'''
              from dataclasses import dataclass


              @dataclass
              class Person:
                  name: str
                  age: int
                  is_alive: bool = True

                  def __post_init__(self):
                      if self.age < 0:
                          raise ValueError("Age cannot be negative")


              print(Person("Patrick", 35))
          ''',
          explain="The generated __init__ calls __post_init__ at the end, so every new Person is checked."),
        E("problem", "Locked accounts",
          objective="Use frozen=True and field(repr=False).",
          prompt="""
              Make `User` immutable and hide the password when printing. Keep the attribute order:
              `username: str`, `password: str`, `is_admin: bool = False`.
          """,
          example_in='print(User("spongebob", "pineapple1"))', example_out="User(username='spongebob', is_admin=False)",
          starter=r'''
              from dataclasses import dataclass


              @dataclass
              class User:
                  username: str
                  password: str
                  is_admin: bool = False


              user = User("spongebob", "pineapple1")
              print(user)
          ''',
          hints=["@dataclass(frozen=True)", "from dataclasses import dataclass, field  then  password: str = field(repr=False)",
                 "An attribute with field(repr=False) and no default still has no default, so the order stays valid."],
          tests=[T(expect=["User(username='spongebob', is_admin=False)"], absent=["pineapple1"]),
                 T(check="raises(__import__('dataclasses').FrozenInstanceError, setattr, User('a', 'b'), 'is_admin', True)", name="objects are frozen"),
                 T(check="User('a', 'secret').password == 'secret'", name="password still stored")],
          solution=r'''
              from dataclasses import dataclass, field


              @dataclass(frozen=True)
              class User:
                  username: str
                  password: str = field(repr=False)
                  is_admin: bool = False


              user = User("spongebob", "pineapple1")
              print(user)
          ''',
          explain="frozen=True blocks attribute assignment after creation; field(repr=False) keeps the value but leaves it out of the printed text."),
        E("challenge", "A small inventory",
          objective="Combine data classes, defaults, validation and methods.",
          prompt="""
              Create a data class `Product` with `name: str`, `price: float`, `quantity: int = 0`.
              - `__post_init__` raises `ValueError("Price cannot be negative")` if price < 0
              - method `total(self)` returns price * quantity
              Then write `inventory_value(products)` returning the sum of all totals rounded to 2 decimals.
          """,
          example_in='inventory_value([Product("Krabby Patty", 2.5, 4), Product("Kelp Shake", 1.25, 2)])', example_out="12.5",
          starter=r'''
              from dataclasses import dataclass


              class Product:
                  pass


              def inventory_value(products):
                  return 0


              stock = [Product("Krabby Patty", 2.5, 4), Product("Kelp Shake", 1.25, 2)]
              print(stock[0])
              print(inventory_value(stock))
          ''',
          hints=["@dataclass above class Product with the three annotated attributes.",
                 "def total(self): return self.price * self.quantity",
                 "return round(sum(p.total() for p in products), 2)"],
          tests=[T(expect=["Product(name='Krabby Patty', price=2.5, quantity=4)", "12.5"]),
                 T(check="Product('Coral Bits', 1.0).quantity == 0 and Product('Coral Bits', 1.0).total() == 0"),
                 T(check="raises(ValueError, Product, 'Free lunch', -1.0)", name="negative price rejected"),
                 T(check="inventory_value([Product('a', 0.1, 3), Product('b', 0.2, 1)]) == 0.5 and inventory_value([]) == 0")],
          solution=r'''
              from dataclasses import dataclass


              @dataclass
              class Product:
                  name: str
                  price: float
                  quantity: int = 0

                  def __post_init__(self):
                      if self.price < 0:
                          raise ValueError("Price cannot be negative")

                  def total(self):
                      return self.price * self.quantity


              def inventory_value(products):
                  return round(sum(p.total() for p in products), 2)


              stock = [Product("Krabby Patty", 2.5, 4), Product("Kelp Shake", 1.25, 2)]
              print(stock[0])
              print(inventory_value(stock))
          ''',
          explain="Data classes are still classes: you can add methods like total() next to the generated ones."),
    ],
)

# ---------------------------------------------------------------- 078
lesson(
    78,
    summary="""
        Multithreading performs multiple tasks concurrently, like multitasking (studying, listening to music and
        eating at once). It's good for I/O-bound tasks such as reading files or fetching data from an API, which
        take an unknown amount of time. Example chores: walk_dog (time.sleep(8)), take_out_trash (2 s) and
        get_mail (4 s). Called one by one on the main thread they finish in order and take 14 seconds. With
        `import threading`, `chore1 = threading.Thread(target=walk_dog)` and `chore1.start()` (likewise for the
        other chores) all three run at the same time: the trash finishes first, then the mail, then the dog.
        A final print("All chores are complete") appears too early unless you call `.join()` on each thread,
        which waits for it to finish. If the target takes parameters pass `args=` a tuple, e.g.
        `args=("Scooby",)`; a single-item tuple needs the trailing comma. Two parameters: `args=("Scooby",
        "Doo")`.
    """,
    objectives=[
        "Explain what multithreading is and why it suits I/O-bound tasks",
        "Create and start threads with threading.Thread(target=...)",
        "Wait for threads with join()",
        "Pass arguments to a thread's function with args=(...,)",
    ],
    why="""
        Programs often wait: for files, networks, APIs, users. Threads let those waits overlap so the total time
        is close to the longest task instead of the sum of all of them.
    """,
    terms=["thread", "main thread", "concurrency", "multithreading", "I/O-bound", "threading.Thread", "target",
           "start()", "join()", "args", "tuple"],
    concepts=[
        C("Thread", "An independent flow of execution inside your program. Your code normally runs on one: the main thread."),
        C("Concurrency", "Several tasks in progress at the same time. While one thread waits (sleep, network, disk), others keep going."),
        C("I/O-bound", "Tasks that mostly wait for input/output (files, APIs). Threads help a lot here. (Heavy number crunching is CPU-bound and gains little from threads in standard Python.)"),
        C("threading.Thread(target=f)", "Creates a thread that will run function f. Pass the function itself, without parentheses. Nothing happens until you call .start()."),
        C("join()", "thread.join() makes the current thread wait until that thread has finished. Use it before code that needs all the results."),
        C("args", "args=(a, b) passes arguments to the target. It must be a tuple: one argument needs a trailing comma, args=(\"Scooby\",)."),
    ],
    examples=[
        X("Chores one after another, then concurrently", r'''
            import threading
            import time


            def walk_dog(first, last):
                time.sleep(0.8)
                print(f"You finish walking {first} {last}")


            def take_out_trash():
                time.sleep(0.2)
                print("You take out the trash")


            def get_mail():
                time.sleep(0.4)
                print("You get the mail")


            start = time.perf_counter()
            walk_dog("Scooby", "Doo")
            take_out_trash()
            get_mail()
            print(f"One by one: {time.perf_counter() - start:.1f} s\n")

            start = time.perf_counter()
            chore1 = threading.Thread(target=walk_dog, args=("Scooby", "Doo"))
            chore1.start()
            chore2 = threading.Thread(target=take_out_trash)
            chore2.start()
            chore3 = threading.Thread(target=get_mail)
            chore3.start()

            chore1.join()
            chore2.join()
            chore3.join()
            print("All chores are complete")
            print(f"With threads: {time.perf_counter() - start:.1f} s")
        ''', "Sleeps are shortened to tenths of a second. In the notebook or on your computer the one-by-one version takes about 1.4 s, while the threaded one finishes trash, mail, dog in about 0.8 s (the longest chore). In this browser tab, sleeps are skipped and Python can't start real threads (PyLearn runs each thread's function when start() is called), so both timings show about 0.0 s and the order doesn't change."),
        X("Why join() matters", r'''
            import threading

            results = []


            def task(n):
                results.append(n * n)


            threads = [threading.Thread(target=task, args=(n,)) for n in range(5)]
            for t in threads:
                t.start()
            for t in threads:
                t.join()

            print(sorted(results))
            print("All tasks are complete")
        ''', "Without the join loop, the print could run before some threads have added their result. args=(n,) needs the comma."),
    ],
    syntax=[
        S("import threading", "Import the module"),
        S("t = threading.Thread(target=walk_dog)", "Create a thread (no parentheses after the function)"),
        S("t.start()", "Start running it"),
        S("t.join()", "Wait for it to finish"),
        S('threading.Thread(target=walk_dog, args=("Scooby",))', "One argument: note the comma"),
        S('threading.Thread(target=walk_dog, args=("Scooby", "Doo"))', "Several arguments"),
    ],
    mistakes=[
        M("Calling the function in target.", "target=walk_dog() runs it immediately on the main thread and passes its return value (None). Use target=walk_dog.",
          "chore1 = threading.Thread(target=walk_dog())"),
        M("args=(\"Scooby\") without a comma.", "That's just a string in parentheses, so each character becomes an argument and the thread crashes. Write args=(\"Scooby\",)."),
        M("Forgetting start().", "Creating the Thread object doesn't run anything."),
        M("Printing 'All chores are complete' without join().", "The main thread doesn't wait, so the message appears before the chores finish."),
        M("Expecting threads to speed up heavy calculations.", "Threads shine for waiting (I/O). For CPU-heavy work in standard Python, look at multiprocessing (beyond the video)."),
    ],
    accuracy=[
        "Threads finish in whatever order their work completes, not the order you started them.",
        "When several threads change the same data at once you can get race conditions; a threading.Lock protects shared data (beyond the video).",
        "Browser note: PyLearn runs Python in your browser with Pyodide, which can't start operating-system threads, so here start() runs the thread's function immediately. Everything works for real in the Jupyter notebook or on your computer.",
    ],
    guided=[
        G("Start a thread that walks Scooby. Expected output: `You finish walking Scooby`.",
          "import threading\n\n\ndef walk_dog(first):\n    print(f\"You finish walking {first}\")\n\n\nchore1 = threading.Thread(target=walk_dog, args=___)\nchore1.start()\nchore1.join()",
          "import threading\n\n\ndef walk_dog(first):\n    print(f\"You finish walking {first}\")\n\n\nchore1 = threading.Thread(target=walk_dog, args=(\"Scooby\",))\nchore1.start()\nchore1.join()",
          "args must be a tuple; a one-item tuple ends with a comma."),
    ],
    check=[
        Q("predict", "What is printed?", "<class 'str'>\n<class 'tuple'>", 'print(type(("Scooby")))\nprint(type(("Scooby",)))'),
        Q("concept", "Three chores take 8, 2 and 4 seconds. Roughly how long do they take one by one, and with one thread each?", "One by one about 14 seconds (the sum). With threads about 8 seconds (the longest one), because the waits overlap."),
        Q("concept", "What does thread.join() do?", "It makes the calling thread (e.g. the main program) wait until that thread has finished before continuing."),
    ],
    takeaways=[
        "Threads let I/O-bound tasks overlap.",
        "threading.Thread(target=func, args=(...,)) then .start().",
        ".join() waits for a thread to finish.",
        "One-item tuples need a comma: (\"Scooby\",).",
    ],
    cards=[
        Card("concept", "What kind of tasks is multithreading good for?", "I/O-bound tasks that spend time waiting, such as reading files or fetching data from an API."),
        Card("syntax", "Create and start a thread that runs get_mail.", "chore = threading.Thread(target=get_mail)\nchore.start()"),
        Card("syntax", "Pass the single argument \"Scooby\" to a thread's target.", 'threading.Thread(target=walk_dog, args=("Scooby",))'),
        Card("debug", "This thread crashes with TypeError: walk_dog() takes 1 positional argument but 6 were given. Why?", "args=(\"Scooby\") is a string, not a tuple, so each letter becomes an argument. Add a comma: args=(\"Scooby\",).",
             'threading.Thread(target=walk_dog, args=("Scooby"))'),
        Card("explain", "Why did the threaded chores finish trash, mail, dog instead of dog, trash, mail?", "They ran at the same time, so each finished when its own wait ended: 2 s, then 4 s, then 8 s."),
        Card("apply", "Make sure 'All chores are complete' prints only after chore1..chore3 are done.", "chore1.join()\nchore2.join()\nchore3.join()\nprint(\"All chores are complete\")"),
    ],
    exercises=[
        E("beginner", "Walk Scooby on a thread",
          objective="Create, start and join a thread with an argument.",
          prompt="""
              The starter crashes because args isn't a tuple. Fix it so the thread `chore1` walks "Scooby",
              then join it.
          """,
          example_in="(no input)", example_out="You finish walking Scooby",
          starter=r'''
              import threading
              import time


              def walk_dog(first):
                  time.sleep(8)
                  print(f"You finish walking {first}")


              chore1 = threading.Thread(target=walk_dog, args=("Scooby"))
              chore1.start()
          ''',
          hints=['A one-item tuple needs a trailing comma: ("Scooby",)', "Call chore1.join() after start() so the program waits for it."],
          tests=[T(expect=["You finish walking Scooby"]),
                 T(check="isinstance(chore1, threading.Thread) and 'walk_dog' in chore1.name", name="chore1 is a thread running walk_dog")],
          solution=r'''
              import threading
              import time


              def walk_dog(first):
                  time.sleep(8)
                  print(f"You finish walking {first}")


              chore1 = threading.Thread(target=walk_dog, args=("Scooby",))
              chore1.start()
              chore1.join()
          ''',
          explain="args must be a tuple; the comma turns (\"Scooby\",) into one. join() waits for the walk to finish. (time.sleep is skipped while testing.)"),
        E("intermediate", "All chores at once",
          objective="Run three functions on three threads and join them.",
          prompt="""
              Instead of calling the chores one by one, create threads `chore1`, `chore2`, `chore3` for walk_dog,
              take_out_trash and get_mail, start them all, join them all, then print `All chores are complete`.
          """,
          example_in="(no input)", example_out="You take out the trash\nYou get the mail\nYou finish walking the dog\nAll chores are complete",
          starter=r'''
              import threading
              import time


              def walk_dog():
                  time.sleep(8)
                  print("You finish walking the dog")


              def take_out_trash():
                  time.sleep(2)
                  print("You take out the trash")


              def get_mail():
                  time.sleep(4)
                  print("You get the mail")


              walk_dog()
              take_out_trash()
              get_mail()
              print("All chores are complete")
          ''',
          hints=["chore1 = threading.Thread(target=walk_dog) and chore1.start(); same for the other two.",
                 "Call join() on all three threads before the final print."],
          tests=[T(expect=["All chores are complete"]),
                 T(check="all(isinstance(c, threading.Thread) for c in (chore1, chore2, chore3))", name="three threads"),
                 T(check="['walk_dog' in chore1.name, 'take_out_trash' in chore2.name, 'get_mail' in chore3.name] == [True, True, True]", name="right targets")],
          solution=r'''
              import threading
              import time


              def walk_dog():
                  time.sleep(8)
                  print("You finish walking the dog")


              def take_out_trash():
                  time.sleep(2)
                  print("You take out the trash")


              def get_mail():
                  time.sleep(4)
                  print("You get the mail")


              chore1 = threading.Thread(target=walk_dog)
              chore1.start()
              chore2 = threading.Thread(target=take_out_trash)
              chore2.start()
              chore3 = threading.Thread(target=get_mail)
              chore3.start()

              chore1.join()
              chore2.join()
              chore3.join()
              print("All chores are complete")
          ''',
          explain="All three start before any is waited on, so their sleeps overlap; join() holds the final message until they're done."),
        E("problem", "run_all(tasks)",
          objective="Start a thread per task and wait for all of them.",
          prompt="""
              Write `run_all(tasks)`. `tasks` is a list of `(function, args_tuple)` pairs. Start one thread per
              task, join them all, and return the list of threads.
          """,
          example_in='run_all([(walk_dog, ("Scooby", "Doo")), (get_mail, ())])', example_out="(both chores print, then a list of 2 Thread objects is returned)",
          starter=r'''
              import threading


              def walk_dog(first, last):
                  print(f"You finish walking {first} {last}")


              def get_mail():
                  print("You get the mail")


              def run_all(tasks):
                  pass


              threads = run_all([(walk_dog, ("Scooby", "Doo")), (get_mail, ())])
              print(f"{len(threads)} chores are complete")
          ''',
          hints=["Loop: t = threading.Thread(target=func, args=args); t.start(); threads.append(t)",
                 "Then a second loop: for t in threads: t.join()",
                 "return threads"],
          tests=[T(expect=["You finish walking Scooby Doo", "2 chores are complete"]),
                 T(expect=["You get the mail"]),
                 T(check="len(run_all([])) == 0 and all(not t.is_alive() for t in run_all([(print, ('hi',)), (print, ())]))", name="all joined"),
                 T(check="all(isinstance(t, threading.Thread) for t in threads)")],
          solution=r'''
              import threading


              def walk_dog(first, last):
                  print(f"You finish walking {first} {last}")


              def get_mail():
                  print("You get the mail")


              def run_all(tasks):
                  threads = []
                  for func, args in tasks:
                      t = threading.Thread(target=func, args=args)
                      t.start()
                      threads.append(t)
                  for t in threads:
                      t.join()
                  return threads


              threads = run_all([(walk_dog, ("Scooby", "Doo")), (get_mail, ())])
              print(f"{len(threads)} chores are complete")
          ''',
          explain="Starting all threads first and joining afterwards lets them overlap; joining inside the first loop would run them one by one."),
        E("challenge", "Concurrent downloads",
          objective="Collect results from I/O-bound work done on threads.",
          prompt="""
              `fetch(url)` simulates a slow download (it sleeps, then returns text). Write `download_all(urls)`
              that fetches every URL on its own thread and returns a dictionary `{url: text}`.
              Threads can't return values, so have each thread store its result in a shared dictionary.
          """,
          example_in='download_all(["a.com", "b.com"])', example_out="{'a.com': 'data from a.com', 'b.com': 'data from b.com'}",
          starter=r'''
              import threading
              import time


              def fetch(url):
                  time.sleep(2)   # pretend this is a slow network request
                  return f"data from {url}"


              def download_all(urls):
                  results = {}
                  for url in urls:
                      results[url] = fetch(url)
                  return results


              print(download_all(["pokeapi.co", "openweathermap.org", "youtube.com"]))
          ''',
          hints=["Define a small worker inside download_all: def worker(url): results[url] = fetch(url)",
                 "Create threading.Thread(target=worker, args=(url,)) for each url and start it.",
                 "Join every thread before returning results."],
          tests=[T(expect=["'pokeapi.co': 'data from pokeapi.co'"]),
                 T(check="download_all(['x', 'y']) == {'x': 'data from x', 'y': 'data from y'} and download_all([]) == {}"),
                 T(check="'Thread' in download_all.__code__.co_names", name="uses threads")],
          solution=r'''
              import threading
              import time


              def fetch(url):
                  time.sleep(2)   # pretend this is a slow network request
                  return f"data from {url}"


              def download_all(urls):
                  results = {}

                  def worker(url):
                      results[url] = fetch(url)

                  threads = []
                  for url in urls:
                      t = threading.Thread(target=worker, args=(url,))
                      t.start()
                      threads.append(t)
                  for t in threads:
                      t.join()
                  return results


              print(download_all(["pokeapi.co", "openweathermap.org", "youtube.com"]))
          ''',
          explain="Three 2-second downloads take about 2 seconds instead of 6. Each thread writes to its own key in the shared dictionary, and join() makes sure all are in before returning."),
    ],
)

# ---------------------------------------------------------------- 079
lesson(
    79,
    summary="""
        Connecting to an API with Python, using the PokeAPI to get information about a Pokémon. The requests
        library isn't part of the standard Python download (ModuleNotFoundError: No module named 'requests'),
        so install it with pip, Python's package manager: `pip install requests`. Store the base URL
        ("https://pokeapi.co/api/v2") and write a function get_pokemon_info(name) that builds the full URL with
        an f-string, `f"{base_url}/pokemon/{name}"`, and calls `response = requests.get(url)`. The response
        object has a status_code: 200 means OK (404 means not found). If it's 200, `response.json()` converts
        the JSON into a Python dictionary which the function returns; otherwise print "Failed to retrieve
        data" with the status code. Then read values by key: name, id (Pikachu is 25), height (4) and weight
        (60). Pokémon names must be lowercase in the URL; `.capitalize()` makes them look nice when printed
        (Typhlosion: ID 157, height 17, weight 795).
    """,
    objectives=[
        "Install a third-party package with pip",
        "Build a request URL with an f-string and call requests.get",
        "Check status_code before using the response",
        "Convert JSON to a dictionary with response.json() and read values by key",
    ],
    why="""
        APIs are how programs talk to other services: weather, maps, payments, AI models. Requesting data and
        handling the response safely is a core skill for any Python developer (and for security testing of
        web applications later on).
    """,
    terms=["API", "requests", "pip", "package", "ModuleNotFoundError", "URL", "requests.get", "response object",
           "HTTP status code", "200", "404", "JSON", "response.json()"],
    concepts=[
        C("API", "An Application Programming Interface: a URL your program can call to get (or send) data in a structured format, usually JSON."),
        C("pip install requests", "requests is a third-party package. pip downloads it into your environment's site-packages folder; then `import requests` works."),
        C("requests.get(url)", "Sends an HTTP GET request and returns a Response object."),
        C("status_code", "The HTTP status code of the response. 200 = OK, 404 = Not Found, others signal different problems. Check it before using the data."),
        C("response.json()", "Parses the JSON text of the response into Python data: here a (very large) dictionary."),
        C("Lowercase names", "The PokeAPI expects lowercase names in the URL; a capitalised name gives a failed request. .lower() before, .capitalize() for display."),
    ],
    examples=[
        X("The video's program", r'''
            import requests

            base_url = "https://pokeapi.co/api/v2"


            def get_pokemon_info(name):
                url = f"{base_url}/pokemon/{name}"
                response = requests.get(url)

                if response.status_code == 200:
                    pokemon_data = response.json()
                    return pokemon_data
                else:
                    print(f"Failed to retrieve data {response.status_code}")


            pokemon_name = "pikachu"
            pokemon_info = get_pokemon_info(pokemon_name)

            if pokemon_info:
                print(f"Name: {pokemon_info['name'].capitalize()}")
                print(f"Id: {pokemon_info['id']}")
                print(f"Height: {pokemon_info['height']}")
                print(f"Weight: {pokemon_info['weight']}")
        ''', "Needs internet and the requests package, so run it on your computer. Expected output: Name: Pikachu, Id: 25, Height: 4, Weight: 60.", desktop="requests"),
        X("Same logic with a stand-in response (runs here)", r'''
            class FakeResponse:
                """Behaves like the requests Response object for this example."""
                def __init__(self, status_code, data=None):
                    self.status_code = status_code
                    self._data = data

                def json(self):
                    return self._data


            def fake_get(url):
                if url.endswith("/pokemon/pikachu"):
                    return FakeResponse(200, {"name": "pikachu", "id": 25, "height": 4, "weight": 60})
                return FakeResponse(404)


            base_url = "https://pokeapi.co/api/v2"
            for name in ["pikachu", "Pikachu"]:
                response = fake_get(f"{base_url}/pokemon/{name}")
                if response.status_code == 200:
                    info = response.json()
                    print(f"Name: {info['name'].capitalize()}  Id: {info['id']}")
                else:
                    print(f"Failed to retrieve data {response.status_code}")
        ''', "The browser can't use requests, so this fake shows the same flow: status code first, then .json(). Note \"Pikachu\" with a capital P fails, just like in the video."),
    ],
    syntax=[
        S("pip install requests", "Install the package (in a terminal)"),
        S("import requests", "Import it"),
        S('url = f"{base_url}/pokemon/{name}"', "Build the URL"),
        S("response = requests.get(url)", "Make the request"),
        S("if response.status_code == 200:", "Check it worked"),
        S("data = response.json()", "JSON -> dictionary"),
        S("data['name'], data['id']", "Read values by key"),
    ],
    mistakes=[
        M("import requests before installing it.", "ModuleNotFoundError: No module named 'requests'. Run pip install requests in the terminal of the same environment."),
        M("Using the data without checking status_code.", "A 404 response has no Pokémon data, so your key lookups fail. Check for 200 first."),
        M("Capitalised names in the URL.", "The API wants lowercase: use name.lower() in the URL and .capitalize() only when printing."),
        M("Printing the whole dictionary to find things.", "It's huge. Look at the keys (data.keys()) or the API documentation and pick the ones you need."),
        M("Forgetting the parentheses on json.", "response.json is a method: call response.json()."),
    ],
    accuracy=[
        "PokeAPI's height is in decimetres and weight in hectograms (so Pikachu is 0.4 m and 6 kg); the video wasn't sure about the units.",
        "requests.get can raise exceptions (no internet, timeouts); lesson 91 handles those with try/except. Passing timeout=5 to requests.get is a good habit (beyond the video).",
        "In the exercises below the network call is passed in as a function (dependency injection), so they can be tested without internet; in a real program you pass requests.get.",
    ],
    guided=[
        G("Read Pikachu's id from the JSON dictionary. Expected output: `Id: 25`.",
          'pokemon_info = {"name": "pikachu", "id": 25, "height": 4, "weight": 60}\n\nprint(f"Id: {pokemon_info[___]}")',
          'pokemon_info = {"name": "pikachu", "id": 25, "height": 4, "weight": 60}\n\nprint(f"Id: {pokemon_info[\'id\']}")',
          "Use the key as a string inside the square brackets (single quotes inside the f-string)."),
    ],
    check=[
        Q("predict", "What is printed?", "https://pokeapi.co/api/v2/pokemon/typhlosion", 'base_url = "https://pokeapi.co/api/v2"\nname = "Typhlosion"\nprint(f"{base_url}/pokemon/{name.lower()}")'),
        Q("concept", "What does an HTTP status code of 200 mean, and what about 404?", "200 means the request was successful (OK); 404 means the resource was not found."),
        Q("concept", "What does response.json() return for the PokeAPI?", "A Python dictionary built from the JSON response, so you can access values by key such as data['name']."),
    ],
    takeaways=[
        "pip install requests, then import requests.",
        "requests.get(url) returns a Response.",
        "Check response.status_code == 200 before using the data.",
        "response.json() gives a dictionary you read by key.",
    ],
    cards=[
        Card("concept", "Why do you get ModuleNotFoundError: No module named 'requests'?", "requests isn't included with Python. Install it with pip install requests."),
        Card("syntax", "Get a URL and convert the JSON response to a dictionary.", "response = requests.get(url)\ndata = response.json()"),
        Card("predict", "What is printed?", "Typhlosion", 'print("typhlosion".capitalize())'),
        Card("debug", "This crashes with KeyError: 'name' for some Pokémon. What's missing?", "A status_code check: when the request fails (e.g. 404) there's no Pokémon data. Only read keys if status_code == 200.",
             "data = requests.get(url).json()\nprint(data['name'])"),
        Card("explain", "Why lowercase the Pokémon name before building the URL?", "The PokeAPI expects lowercase names; a capitalised name returns a failed (404) response."),
        Card("apply", "Print 'Failed to retrieve data' and the code when a request isn't OK.", "if response.status_code != 200:\n    print(f\"Failed to retrieve data {response.status_code}\")"),
    ],
    exercises=[
        E("beginner", "Build the URL",
          objective="Construct an API URL with an f-string.",
          prompt="""
              Write `build_url(base_url, pokemon_name)` that returns `<base_url>/pokemon/<name>` with the name in
              lowercase.
          """,
          example_in='build_url("https://pokeapi.co/api/v2", "Pikachu")', example_out="'https://pokeapi.co/api/v2/pokemon/pikachu'",
          starter=r'''
              base_url = "https://pokeapi.co/api/v2"


              def build_url(base_url, pokemon_name):
                  return base_url


              print(build_url(base_url, "Pikachu"))
          ''',
          hints=['Use an f-string: f"{base_url}/pokemon/{...}"', "pokemon_name.lower() makes it lowercase."],
          tests=[T(expect=["https://pokeapi.co/api/v2/pokemon/pikachu"]),
                 T(check="build_url('https://pokeapi.co/api/v2', 'TYPHLOSION') == 'https://pokeapi.co/api/v2/pokemon/typhlosion'"),
                 T(check="build_url('http://x', 'mew') == 'http://x/pokemon/mew'")],
          solution=r'''
              base_url = "https://pokeapi.co/api/v2"


              def build_url(base_url, pokemon_name):
                  return f"{base_url}/pokemon/{pokemon_name.lower()}"


              print(build_url(base_url, "Pikachu"))
          ''',
          explain="The PokeAPI's URL pattern is base URL, /pokemon/, then the lowercase name."),
        E("intermediate", "Check the status code",
          objective="Use status_code and .json() on a response.",
          prompt="""
              Write `handle_response(response)`: if `response.status_code` is 200 return `response.json()`;
              otherwise print `Failed to retrieve data <code>` and return None.
              (FakeResponse behaves like the Response object from requests.)
          """,
          example_in="handle_response(FakeResponse(404))", example_out="Failed to retrieve data 404\n(returns None)",
          starter=r'''
              class FakeResponse:                      # setup: stands in for requests' Response
                  def __init__(self, status_code, data=None):
                      self.status_code = status_code
                      self._data = data

                  def json(self):
                      return self._data


              def handle_response(response):
                  return response.json()


              print(handle_response(FakeResponse(200, {"name": "pikachu", "id": 25})))
              print(handle_response(FakeResponse(404)))
          ''',
          hints=["if response.status_code == 200: return response.json()",
                 'else: print(f"Failed to retrieve data {response.status_code}") (the function then returns None)'],
          tests=[T(expect=["{'name': 'pikachu', 'id': 25}", "Failed to retrieve data 404", "None"]),
                 T(check="handle_response(FakeResponse(500)) is None and handle_response(FakeResponse(200, {'a': 1})) == {'a': 1}")],
          solution=r'''
              class FakeResponse:                      # setup: stands in for requests' Response
                  def __init__(self, status_code, data=None):
                      self.status_code = status_code
                      self._data = data

                  def json(self):
                      return self._data


              def handle_response(response):
                  if response.status_code == 200:
                      return response.json()
                  else:
                      print(f"Failed to retrieve data {response.status_code}")


              print(handle_response(FakeResponse(200, {"name": "pikachu", "id": 25})))
              print(handle_response(FakeResponse(404)))
          ''',
          explain="Only a 200 response carries the data you want; anything else is reported instead of crashing later."),
        E("problem", "get_pokemon_info",
          objective="Put URL, request, status check and JSON together.",
          prompt="""
              Write `get_pokemon_info(name, get)`. `get` is the function that makes the request: in a real program
              you'd pass `requests.get`; here the tests pass `fake_get`. Build the URL from base_url and the
              lowercase name, call get(url), and return the dictionary if the status is 200, otherwise print
              `Failed to retrieve data <code>` and return None. Then print Name (capitalised), Id, Height, Weight.
          """,
          example_in='get_pokemon_info("Typhlosion", fake_get)', example_out="{'name': 'typhlosion', 'id': 157, 'height': 17, 'weight': 795}",
          starter=r'''
              class FakeResponse:                      # setup: a pretend PokeAPI
                  def __init__(self, status_code, data=None):
                      self.status_code = status_code
                      self._data = data

                  def json(self):
                      return self._data


              POKEDEX = {"pikachu": {"name": "pikachu", "id": 25, "height": 4, "weight": 60},
                         "typhlosion": {"name": "typhlosion", "id": 157, "height": 17, "weight": 795}}


              def fake_get(url):
                  name = url.split("/pokemon/")[-1]
                  return FakeResponse(200, POKEDEX[name]) if name in POKEDEX else FakeResponse(404)


              base_url = "https://pokeapi.co/api/v2"


              def get_pokemon_info(name, get):
                  pass


              pokemon_info = get_pokemon_info("Typhlosion", fake_get)
              if pokemon_info:
                  print(f"Name: {pokemon_info['name'].capitalize()}")
          ''',
          hints=['url = f"{base_url}/pokemon/{name.lower()}" and response = get(url)',
                 "if response.status_code == 200: return response.json()",
                 "Add the Id, Height and Weight prints after the Name print."],
          tests=[T(expect=["Name: Typhlosion", "Id: 157", "Height: 17", "Weight: 795"]),
                 T(check="get_pokemon_info('PIKACHU', fake_get)['id'] == 25", name="name is lowercased"),
                 T(check="get_pokemon_info('missingno', fake_get) is None"),
                 T(check="(lambda seen: (get_pokemon_info('Pikachu', lambda u: seen.append(u) or FakeResponse(404)), seen)[1])([]) == ['https://pokeapi.co/api/v2/pokemon/pikachu']", name="requests the right URL")],
          solution=r'''
              class FakeResponse:                      # setup: a pretend PokeAPI
                  def __init__(self, status_code, data=None):
                      self.status_code = status_code
                      self._data = data

                  def json(self):
                      return self._data


              POKEDEX = {"pikachu": {"name": "pikachu", "id": 25, "height": 4, "weight": 60},
                         "typhlosion": {"name": "typhlosion", "id": 157, "height": 17, "weight": 795}}


              def fake_get(url):
                  name = url.split("/pokemon/")[-1]
                  return FakeResponse(200, POKEDEX[name]) if name in POKEDEX else FakeResponse(404)


              base_url = "https://pokeapi.co/api/v2"


              def get_pokemon_info(name, get):
                  url = f"{base_url}/pokemon/{name.lower()}"
                  response = get(url)
                  if response.status_code == 200:
                      return response.json()
                  else:
                      print(f"Failed to retrieve data {response.status_code}")


              pokemon_info = get_pokemon_info("Typhlosion", fake_get)
              if pokemon_info:
                  print(f"Name: {pokemon_info['name'].capitalize()}")
                  print(f"Id: {pokemon_info['id']}")
                  print(f"Height: {pokemon_info['height']}")
                  print(f"Weight: {pokemon_info['weight']}")
          ''',
          explain="Passing the request function in lets the same code use requests.get on your computer and a fake in tests."),
        E("challenge", "Dig into nested JSON",
          objective="Read values from nested dictionaries and lists in an API response.",
          prompt="""
              Real PokeAPI data is nested. Write `summary(data)` that returns a string like
              `Pikachu (#25): static, lightning-rod | 0.4 m, 6.0 kg`
              - abilities come from `data["abilities"]`, a list of dictionaries; each name is at
                `item["ability"]["name"]`, joined with ", "
              - height is in decimetres (divide by 10) and weight in hectograms (divide by 10)
          """,
          example_in="summary(pikachu)", example_out="'Pikachu (#25): static, lightning-rod | 0.4 m, 6.0 kg'",
          starter=r'''
              pikachu = {
                  "name": "pikachu", "id": 25, "height": 4, "weight": 60,
                  "abilities": [
                      {"ability": {"name": "static", "url": "https://pokeapi.co/api/v2/ability/9/"}, "is_hidden": False, "slot": 1},
                      {"ability": {"name": "lightning-rod", "url": "https://pokeapi.co/api/v2/ability/31/"}, "is_hidden": True, "slot": 3},
                  ],
              }


              def summary(data):
                  return data["name"]


              print(summary(pikachu))
          ''',
          hints=['names = [item["ability"]["name"] for item in data["abilities"]]',
                 '", ".join(names) makes "static, lightning-rod"',
                 'f"{data[\'name\'].capitalize()} (#{data[\'id\']}): ... | {data[\'height\'] / 10} m, {data[\'weight\'] / 10} kg"'],
          tests=[T(expect=["Pikachu (#25): static, lightning-rod | 0.4 m, 6.0 kg"]),
                 T(check="summary({'name': 'typhlosion', 'id': 157, 'height': 17, 'weight': 795, 'abilities': [{'ability': {'name': 'blaze'}}, {'ability': {'name': 'flash-fire'}}]}) == 'Typhlosion (#157): blaze, flash-fire | 1.7 m, 79.5 kg'")],
          solution=r'''
              pikachu = {
                  "name": "pikachu", "id": 25, "height": 4, "weight": 60,
                  "abilities": [
                      {"ability": {"name": "static", "url": "https://pokeapi.co/api/v2/ability/9/"}, "is_hidden": False, "slot": 1},
                      {"ability": {"name": "lightning-rod", "url": "https://pokeapi.co/api/v2/ability/31/"}, "is_hidden": True, "slot": 3},
                  ],
              }


              def summary(data):
                  names = [item["ability"]["name"] for item in data["abilities"]]
                  return (f"{data['name'].capitalize()} (#{data['id']}): {', '.join(names)} | "
                          f"{data['height'] / 10} m, {data['weight'] / 10} kg")


              print(summary(pikachu))
          ''',
          explain="JSON nests dictionaries in lists in dictionaries; you follow the path one key or index at a time."),
    ],
)
