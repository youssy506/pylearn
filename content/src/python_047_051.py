from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 047
lesson(
    47,
    summary="""
        Object-oriented programming starts here. An object is a bundle of related **attributes** (variables
        describing what it has, e.g. a phone's version, is_on, price) and **methods** (functions that belong
        to the object, describing what it can do: call, power on). A **class** is the blueprint used to create
        many objects. The video builds `class Car` with a constructor `__init__(self, model, year, color,
        for_sale)` that assigns `self.model = model` and so on, creates three cars by calling `Car(...)` with
        matching arguments, and reads attributes with the dot (the attribute access operator). Printing the
        object itself only shows its memory address. The class can live in its own file (car.py) and be
        imported with `from car import Car`. Finally it adds methods drive(), stop() and describe() that use
        self.model, self.color and self.year in f-strings.
    """,
    objectives=[
        "Explain object, attribute, method and class in your own words",
        "Write a class with an __init__ constructor that assigns attributes through self",
        "Create several objects from one class and read their attributes with the dot operator",
        "Add methods that use the object's own attributes via self",
        "Import a class from its own module",
    ],
    why="""
        Classes let you model things (a car, a bank account, a player) as one unit that keeps its data and
        its behaviour together. Almost every Python library you'll use is built from classes, so reading
        `thing.attribute` and `thing.method()` fluently is essential.
    """,
    terms=["object", "attribute", "method", "class", "constructor", "__init__", "self", "instance", "attribute access operator"],
    concepts=[
        C("Object", "A bundle of related attributes (what it *has*) and methods (what it can *do*). A phone has a version and can make calls."),
        C("Class", "The blueprint for objects. `class Car:` describes the structure; `Car(...)` builds one car object (an *instance*)."),
        C("__init__ (the constructor)", "A special 'dunder' (double underscore) method that runs automatically when you create an object. Its parameters are what you must pass when calling `Car(...)`."),
        C("self", "The object being created or used right now. `self.model = model` stores the argument as an attribute of *this* car. Python passes self for you; you never write it in the call."),
        C("Methods", "Functions defined inside a class. They always receive self, so they can use the object's attributes: `print(f\"You drive the {self.color} {self.model}\")`."),
    ],
    examples=[
        X("A class and three objects", r'''
            class Car:
                def __init__(self, model, year, color, for_sale):
                    self.model = model
                    self.year = year
                    self.color = color
                    self.for_sale = for_sale

                def drive(self):
                    print(f"You drive the {self.color} {self.model}")

                def stop(self):
                    print(f"You stop the {self.color} {self.model}")

                def describe(self):
                    print(f"{self.year} {self.color} {self.model}")


            car1 = Car("Mustang", 2024, "red", False)
            car2 = Car("Corvette", 2025, "blue", True)
            car3 = Car("Charger", 2026, "yellow", True)

            print(car1.model)
            print(car2.for_sale)
            car1.drive()
            car3.stop()
            car2.describe()
        ''', "One blueprint, three independent objects. Each method call uses the attributes of the car it was called on."),
        X("Printing an object vs. an attribute", r'''
            class Book:
                def __init__(self, title, pages):
                    self.title = title
                    self.pages = pages

            book = Book("The Hobbit", 310)
            print(book)          # where the object lives in memory
            print(book.title)    # the attribute you actually want
        ''', "The first line shows something like `<__main__.Book object at 0x...>`. Use the dot to get the data."),
    ],
    syntax=[
        S("class Car:", "Define a class (names use CapitalCase)"),
        S("def __init__(self, model):", "Constructor: runs when an object is created"),
        S("self.model = model", "Store an attribute on this object"),
        S('car1 = Car("Mustang")', "Create an object (self is passed automatically)"),
        S("car1.model", "Read an attribute"),
        S("car1.drive()", "Call a method"),
        S("from car import Car", "Import a class from car.py"),
    ],
    mistakes=[
        M("Forgetting self as the first parameter of a method.", "Every method needs `self` first, or calling it gives TypeError: takes 0 positional arguments but 1 was given.",
          'class Car:\n    def drive():\n        print("vroom")'),
        M("Assigning to a plain variable instead of self.", "`model = model` only makes a local variable that disappears. Write `self.model = model`."),
        M("Passing the wrong number of arguments to the constructor.", "Match __init__'s parameters (not counting self): Car(\"Mustang\", 2024, \"red\", False)."),
        M("Misspelling __init__ (e.g. _init_ or __int__).", "With a misspelled name Python doesn't call it, and Car(\"Mustang\") fails with 'Car() takes no arguments'."),
    ],
    accuracy=[
        "A method is a function that belongs to an object, so `car1.drive()` is really `Car.drive(car1)`. That's where self comes from.",
        "Python's convention (PEP 8) is CapitalCase for class names (`Car`) and lowercase for module files (`car.py`), exactly as in the video.",
    ],
    guided=[
        G("Complete the class so the program prints `Rex says woof`.",
          'class Dog:\n    def __init__(self, ___):\n        self.name = name\n\n    def bark(___):\n        print(f"{___.name} says woof")\n\n\ndog = Dog("Rex")\ndog.bark()',
          'class Dog:\n    def __init__(self, name):\n        self.name = name\n\n    def bark(self):\n        print(f"{self.name} says woof")\n\n\ndog = Dog("Rex")\ndog.bark()',
          "The constructor receives the name; methods receive self and read attributes through it."),
    ],
    check=[
        Q("predict", "What is printed?", "blue",
          'class Car:\n    def __init__(self, color):\n        self.color = color\n\ncar1 = Car("red")\ncar2 = Car("blue")\ncar1.color = "green"\nprint(car2.color)'),
        Q("predict", "What is printed?", "You fill the cup with tea",
          'class Cup:\n    def __init__(self):\n        self.liquid = None\n\n    def fill(self, liquid):\n        self.liquid = liquid\n        print(f"You fill the cup with {self.liquid}")\n\nCup().fill("tea")'),
        Q("concept", "What's the difference between a class and an object?", "A class is the blueprint (it describes the attributes and methods); an object is one thing built from it, with its own attribute values. One class, many objects."),
    ],
    takeaways=[
        "Object = attributes (has) + methods (does). Class = the blueprint.",
        "__init__ runs on creation; `self.x = x` stores data on the object.",
        "Each object keeps its own attribute values.",
        "Methods take self and use the object's attributes.",
    ],
    cards=[
        Card("concept", "What does `self` refer to inside a method?", "The object the method was called on (or, in __init__, the object being created)."),
        Card("predict", "What is printed?", "Rex says woof", 'class Dog:\n    def __init__(self, name):\n        self.name = name\n\n    def bark(self):\n        print(f"{self.name} says woof")\n\nDog("Rex").bark()'),
        Card("syntax", "Write a constructor for class Book that stores title and pages.", "def __init__(self, title, pages):\n    self.title = title\n    self.pages = pages"),
        Card("debug", "Why does `Car(\"Mustang\").model` raise AttributeError?", "The constructor assigns a local variable `model = model` instead of `self.model = model`, so the object never gets the attribute.",
             'class Car:\n    def __init__(self, model):\n        model = model'),
        Card("explain", "Why does print(car1) show something like `<__main__.Car object at 0x...>`?", "Printing an object shows its type and memory address by default. To see data, print an attribute (car1.model) or add a method that describes it."),
        Card("apply", "You need 50 enemies in a game, each with its own health. How do classes help?", "Write one Enemy class with a health attribute and create 50 objects from it; each object keeps its own health."),
    ],
    exercises=[
        E("beginner", "Build a car",
          objective="Assign every constructor parameter to an attribute.",
          prompt="""
              Finish the constructor so each `Car` stores `model`, `year`, `color` and `for_sale` as attributes.
              The code at the bottom should then print `Mustang`, `2024`, `red`, `False`.
          """,
          example_in="(no input)", example_out="Mustang\n2024\nred\nFalse",
          starter=r'''
              class Car:
                  def __init__(self, model, year, color, for_sale):
                      self.model = model


              car1 = Car("Mustang", 2024, "red", False)
              print(car1.model)
          ''',
          hints=["One line per parameter: `self.year = year`, and so on.",
                 "Then print car1.year, car1.color and car1.for_sale too."],
          tests=[T(expect=["Mustang", "2024", "red", "False"]),
                 T(check="car1.year == 2024 and car1.color == 'red' and car1.for_sale is False"),
                 T(check="Car('Corvette', 2025, 'blue', True).color == 'blue'", name="works for any car")],
          solution=r'''
              class Car:
                  def __init__(self, model, year, color, for_sale):
                      self.model = model
                      self.year = year
                      self.color = color
                      self.for_sale = for_sale


              car1 = Car("Mustang", 2024, "red", False)
              print(car1.model)
              print(car1.year)
              print(car1.color)
              print(car1.for_sale)
          ''',
          explain="Parameters only exist while __init__ runs. Copying them onto self makes them attributes that live as long as the object does."),
        E("intermediate", "Car methods",
          objective="Write methods that use the object's attributes.",
          prompt="""
              Add three methods to Car:
              - `drive()` prints `You drive the red Mustang`
              - `stop()` prints `You stop the red Mustang`
              - `describe()` prints `2024 red Mustang`
              (with the object's own color, model and year).
          """,
          example_in="car2.drive()", example_out="You drive the blue Corvette",
          starter=r'''
              class Car:
                  def __init__(self, model, year, color):
                      self.model = model
                      self.year = year
                      self.color = color

                  def drive(self):
                      print("You drive the car")


              car1 = Car("Mustang", 2024, "red")
              car2 = Car("Corvette", 2025, "blue")
              car1.drive()
              car1.stop()
              car2.drive()
              car2.describe()
          ''',
          hints=["Use f-strings with self.color and self.model.",
                 "stop and describe are new methods: `def stop(self):` ...",
                 'def describe(self):\n    print(f"{self.year} {self.color} {self.model}")'],
          tests=[T(expect=["You drive the red Mustang", "You stop the red Mustang", "You drive the blue Corvette", "2025 blue Corvette"])],
          solution=r'''
              class Car:
                  def __init__(self, model, year, color):
                      self.model = model
                      self.year = year
                      self.color = color

                  def drive(self):
                      print(f"You drive the {self.color} {self.model}")

                  def stop(self):
                      print(f"You stop the {self.color} {self.model}")

                  def describe(self):
                      print(f"{self.year} {self.color} {self.model}")


              car1 = Car("Mustang", 2024, "red")
              car2 = Car("Corvette", 2025, "blue")
              car1.drive()
              car1.stop()
              car2.drive()
              car2.describe()
          ''',
          explain="The method code is shared by all cars, but self is different for each call, so car2.drive() reads car2's color and model."),
        E("problem", "A cup object",
          objective="Use methods to change an object's state.",
          prompt="""
              Write a class `Cup` (no constructor arguments). A new cup is empty: `liquid` is None and
              `is_empty` is True.
              - `fill(liquid)` stores the liquid and sets is_empty to False
              - `drink()` **returns** `"You drink the coffee"` (with the liquid) and empties the cup,
                or returns `"The cup is empty"` if there's nothing to drink
          """,
          example_in='cup.fill("coffee"); cup.drink()', example_out="You drink the coffee",
          starter=r'''
              class Cup:
                  pass


              cup = Cup()
              first = cup.drink()
              cup.fill("coffee")
              second = cup.drink()
              third = cup.drink()
          ''',
          hints=["In __init__ set `self.liquid = None` and `self.is_empty = True`.",
                 "fill sets both attributes; drink checks `if self.is_empty:` first.",
                 "In drink, set `self.is_empty = True` before returning the message."],
          tests=[T(check="Cup().is_empty is True and Cup().liquid is None", name="a new cup is empty"),
                 T(check="first == 'The cup is empty'"),
                 T(check="second == 'You drink the coffee'"),
                 T(check="third == 'The cup is empty'", name="drinking empties the cup")],
          solution=r'''
              class Cup:
                  def __init__(self):
                      self.liquid = None
                      self.is_empty = True

                  def fill(self, liquid):
                      self.liquid = liquid
                      self.is_empty = False

                  def drink(self):
                      if self.is_empty:
                          return "The cup is empty"
                      self.is_empty = True
                      return f"You drink the {self.liquid}"


              cup = Cup()
              first = cup.drink()
              cup.fill("coffee")
              second = cup.drink()
              third = cup.drink()
          ''',
          explain="Attributes are the object's memory between method calls: fill() changes is_empty, and drink() reads and changes it again. That stored state is what makes objects different from plain functions."),
        E("challenge", "Bank account objects",
          objective="Design a class whose objects each keep their own balance.",
          prompt="""
              Write `BankAccount(owner, balance=0)` with:
              - `deposit(amount)`: adds positive amounts and returns True; returns False for 0 or less
              - `withdraw(amount)`: subtracts if 0 < amount <= balance and returns True, else returns False
              - `describe()`: returns e.g. `"Ann: $70.00"`

              Two accounts must never share a balance.
          """,
          example_in='ann.deposit(100); ann.withdraw(30); ann.describe()', example_out="Ann: $70.00",
          starter=r'''
              class BankAccount:
                  def __init__(self, owner):
                      self.owner = owner


              ann = BankAccount("Ann")
              bob = BankAccount("Bob", 50)
              r1 = ann.deposit(100)
              r2 = ann.withdraw(30)
              r3 = ann.withdraw(500)
              r4 = bob.deposit(-5)
          ''',
          hints=["Give the constructor a default: `def __init__(self, owner, balance=0):` and store both.",
                 "deposit: `if amount <= 0: return False`, otherwise add and return True.",
                 "withdraw: `if amount <= 0 or amount > self.balance: return False`."],
          tests=[T(check="BankAccount('Cy').balance == 0", name="default balance"),
                 T(check="ann.balance == 70 and bob.balance == 50", name="separate balances"),
                 T(check="(r1, r2, r3, r4) == (True, True, False, False)", name="return values"),
                 T(check="ann.describe() == 'Ann: $70.00' and bob.describe() == 'Bob: $50.00'")],
          solution=r'''
              class BankAccount:
                  def __init__(self, owner, balance=0):
                      self.owner = owner
                      self.balance = balance

                  def deposit(self, amount):
                      if amount <= 0:
                          return False
                      self.balance += amount
                      return True

                  def withdraw(self, amount):
                      if amount <= 0 or amount > self.balance:
                          return False
                      self.balance -= amount
                      return True

                  def describe(self):
                      return f"{self.owner}: ${self.balance:.2f}"


              ann = BankAccount("Ann")
              bob = BankAccount("Bob", 50)
              r1 = ann.deposit(100)
              r2 = ann.withdraw(30)
              r3 = ann.withdraw(500)
              r4 = bob.deposit(-5)
          ''',
          explain="Compare this with the banking program from lesson 44: the balance no longer has to be passed around, because each account object carries its own. Returning True/False lets the caller decide what to print."),
    ],
)

# ---------------------------------------------------------------- 048
lesson(
    48,
    summary="""
        Class variables are shared by all instances (objects) of a class. They're defined inside the class but
        outside the constructor, while instance variables like self.name and self.age are defined inside the
        constructor and each object has its own copy. The video's `Student` class has the class variable
        `class_year = 2024`, which every student shares. It can be read through an object, but it's better
        practice to access it through the class name (`Student.class_year`) so readers know it's a class
        variable. A second class variable `num_students = 0` is incremented in the constructor with
        `Student.num_students += 1` (the class name, not self), so it counts how many students have been
        created. It ends by printing `My graduating class of 2025 has 4 students` with an f-string.
    """,
    objectives=[
        "Tell instance variables (inside __init__, per object) from class variables (in the class body, shared)",
        "Access class variables through the class name",
        "Update a class variable from the constructor, e.g. to count objects",
        "Predict what happens when an instance assigns to a name that is also a class variable",
    ],
    why="""
        Some data belongs to the whole group rather than to one object: a shared setting, a counter, a
        constant. Class variables store it once, and changing it updates every object at the same time.
    """,
    terms=["class variable", "instance variable", "instance", "shared state", "counter"],
    concepts=[
        C("Instance variables", "Created with `self.name = name` inside __init__. Every object has its own value."),
        C("Class variables", "Written directly in the class body: `class_year = 2024`. Stored once on the class and shared by every object."),
        C("Access by class name", "`student1.class_year` works, but `Student.class_year` makes it obvious that it's shared. Prefer the class name."),
        C("Counting objects", "Put `Student.num_students += 1` in __init__. Every new object adds one to the shared counter."),
        C("Watch out for self.x += 1", "`self.num_students += 1` reads the class variable but then creates a new *instance* variable on that object. The class counter never changes."),
    ],
    examples=[
        X("Shared and personal data", r'''
            class Student:
                class_year = 2024
                num_students = 0

                def __init__(self, name, age):
                    self.name = name
                    self.age = age
                    Student.num_students += 1


            student1 = Student("SpongeBob", 30)
            student2 = Student("Patrick", 35)
            student3 = Student("Squidward", 55)
            student4 = Student("Sandy", 27)

            print(f"My graduating class of {Student.class_year} has {Student.num_students} students")
            print(student1.name)
            print(student4.name)
        ''', "Each student has its own name and age, but there is only one class_year and one num_students."),
        X("Changing a class variable changes it for everyone", r'''
            class Student:
                class_year = 2024

                def __init__(self, name):
                    self.name = name


            a = Student("SpongeBob")
            b = Student("Patrick")
            Student.class_year = 2025
            print(a.class_year, b.class_year)
        ''', "Neither object has its own class_year, so both look it up on the class and see 2025."),
    ],
    syntax=[
        S("class Student:\n    class_year = 2024", "A class variable (in the class body)"),
        S("self.name = name", "An instance variable (inside __init__)"),
        S("Student.class_year", "Access a class variable by the class name"),
        S("Student.num_students += 1", "Update the shared value"),
    ],
    mistakes=[
        M("Incrementing a counter with self.", "`self.num_students += 1` makes a per-object copy. Use `Student.num_students += 1`.",
          "class Student:\n    num_students = 0\n    def __init__(self):\n        self.num_students += 1"),
        M("Defining the 'shared' value inside __init__.", "`self.class_year = 2024` gives each object its own copy; changing one doesn't change the others."),
        M("Using a mutable class variable by accident.", "`items = []` in the class body is ONE list shared by every object. If each object needs its own list, create it in __init__: `self.items = []`."),
    ],
    accuracy=[
        "When you read `obj.x`, Python looks for x on the object first and then on its class. That's why reading a class variable through an object works, and why assigning `obj.x = ...` hides the class variable for that one object.",
        "Shared mutable class variables (lists, dicts) are a classic source of bugs; they're fine for a deliberate shared registry, but per-object data belongs in __init__.",
    ],
    guided=[
        G("Make every Robot share `maker = \"Acme\"` and count the robots. Expected output: `Acme 2`.",
          'class Robot:\n    maker = "Acme"\n    count = 0\n\n    def __init__(self, name):\n        self.name = name\n        ___.count += 1\n\n\nr1 = Robot("R1")\nr2 = Robot("R2")\nprint(Robot.___, Robot.count)',
          'class Robot:\n    maker = "Acme"\n    count = 0\n\n    def __init__(self, name):\n        self.name = name\n        Robot.count += 1\n\n\nr1 = Robot("R1")\nr2 = Robot("R2")\nprint(Robot.maker, Robot.count)',
          "Shared values are updated and read through the class name."),
    ],
    check=[
        Q("predict", "What is printed?", "2025 2025",
          'class Student:\n    class_year = 2024\n\na = Student()\nb = Student()\nStudent.class_year = 2025\nprint(a.class_year, b.class_year)'),
        Q("predict", "What is printed?", "2024 2024 1999",
          'class Student:\n    class_year = 2024\n\na = Student()\nb = Student()\na.class_year = 1999\nprint(Student.class_year, b.class_year, a.class_year)'),
        Q("debug", "After creating three students, Student.count is still 0. Why?", "`self.count += 1` creates an instance variable on each object. Write `Student.count += 1` to update the shared class variable.",
          "class Student:\n    count = 0\n    def __init__(self):\n        self.count += 1"),
    ],
    takeaways=[
        "Instance variables: inside __init__, one per object.",
        "Class variables: in the class body, one shared value.",
        "Read and write class variables through the class name.",
        "`self.x = ...` never changes a class variable; it creates/overwrites an instance one.",
    ],
    cards=[
        Card("concept", "Where are class variables defined, and who shares them?", "In the class body, outside __init__. Every object created from the class shares the single value."),
        Card("predict", "What is printed?", "3", 'class Dog:\n    count = 0\n    def __init__(self):\n        Dog.count += 1\n\nfor i in range(3):\n    Dog()\nprint(Dog.count)'),
        Card("predict", "What is printed?", "0 1", 'class Dog:\n    count = 0\n    def __init__(self):\n        self.count += 1\n\nd = Dog()\nprint(Dog.count, d.count)'),
        Card("syntax", "Increase the class variable total of class Order by 1 inside __init__.", "Order.total += 1"),
        Card("explain", "Why is `Student.class_year` better style than `student1.class_year`?", "It shows the reader the value belongs to the class and is shared. Through an object it looks like a per-object value."),
        Card("apply", "Every Ticket needs a unique number 1, 2, 3, ... How do you do it?", "Keep a class variable `next_number = 1`; in __init__ set `self.number = Ticket.next_number` then `Ticket.next_number += 1`."),
    ],
    exercises=[
        E("beginner", "Graduating class",
          objective="Create and read a class variable.",
          prompt="""
              Add a class variable `class_year = 2025` to Student (in the class body, not in __init__) and
              print `My graduating class of 2025` using `Student.class_year`.
          """,
          example_in="(no input)", example_out="My graduating class of 2025",
          starter=r'''
              class Student:
                  def __init__(self, name, age):
                      self.name = name
                      self.age = age
                      self.class_year = 2025


              student1 = Student("SpongeBob", 30)
          ''',
          hints=["Move class_year out of __init__ into the class body.",
                 'print(f"My graduating class of {Student.class_year}")'],
          tests=[T(expect=["My graduating class of 2025"]),
                 T(check="Student.class_year == 2025", name="class variable exists"),
                 T(check="'class_year' not in vars(student1)", name="not stored on each object")],
          solution=r'''
              class Student:
                  class_year = 2025

                  def __init__(self, name, age):
                      self.name = name
                      self.age = age


              student1 = Student("SpongeBob", 30)
              print(f"My graduating class of {Student.class_year}")
          ''',
          explain="vars(student1) lists the object's own attributes (name, age). class_year lives on the class, once, and every student reads it from there."),
        E("intermediate", "Fix the counter",
          objective="Update a class variable correctly.",
          prompt="""
              The counter stays at 0 no matter how many students are created. Fix it so the program prints
              `Students: 3`.
          """,
          example_in="(no input)", example_out="Students: 3",
          starter=r'''
              class Student:
                  num_students = 0

                  def __init__(self, name):
                      self.name = name
                      self.num_students += 1


              Student("SpongeBob")
              Student("Patrick")
              Student("Sandy")
              print(f"Students: {Student.num_students}")
          ''',
          hints=["What does `self.num_students += 1` actually create?",
                 "Use the class name instead of self."],
          tests=[T(expect=["Students: 3"]), T(check="Student.num_students == 3")],
          solution=r'''
              class Student:
                  num_students = 0

                  def __init__(self, name):
                      self.name = name
                      Student.num_students += 1


              Student("SpongeBob")
              Student("Patrick")
              Student("Sandy")
              print(f"Students: {Student.num_students}")
          ''',
          explain="`self.num_students += 1` means `self.num_students = self.num_students + 1`: it reads 0 from the class, then stores 1 on the object. Writing through `Student.` updates the one shared value."),
        E("problem", "One tax rate for all products",
          objective="Use a class variable as a shared setting.",
          prompt="""
              Each Product has a name and a price. All products share one tax rate, `tax_rate = 0.1`.
              `price_with_tax()` returns the price including tax, rounded to 2 decimals.

              Changing `Product.tax_rate` must immediately change the result for **every** product.
          """,
          example_in='Product("pen", 10).price_with_tax()', example_out="11.0",
          starter=r'''
              class Product:
                  def __init__(self, name, price):
                      self.name = name
                      self.price = price
                      self.tax_rate = 0.1

                  def price_with_tax(self):
                      return round(self.price * (1 + self.tax_rate), 2)


              pen = Product("pen", 10)
              book = Product("book", 20)
              before = pen.price_with_tax()
              Product.tax_rate = 0.5
              after = (pen.price_with_tax(), book.price_with_tax())
          ''',
          hints=["Why doesn't `Product.tax_rate = 0.5` affect pen? Look at where tax_rate is stored.",
                 "Make tax_rate a class variable and remove it from __init__.",
                 "Read it as Product.tax_rate in price_with_tax."],
          tests=[T(check="before == 11.0"),
                 T(check="after == (15.0, 30.0)", name="changing Product.tax_rate affects every product"),
                 T(check="'tax_rate' not in vars(pen)", name="not stored per object")],
          solution=r'''
              class Product:
                  tax_rate = 0.1

                  def __init__(self, name, price):
                      self.name = name
                      self.price = price

                  def price_with_tax(self):
                      return round(self.price * (1 + Product.tax_rate), 2)


              pen = Product("pen", 10)
              book = Product("book", 20)
              before = pen.price_with_tax()
              Product.tax_rate = 0.5
              after = (pen.price_with_tax(), book.price_with_tax())
          ''',
          explain="With tax_rate on each object, the objects shadow the class value and never see the change. One class variable is one setting: change it once and every product uses it."),
        E("challenge", "IDs and a roster",
          objective="Combine a counter and a shared registry.",
          prompt="""
              Write `Student(name)` so that:
              - each student gets a unique `id`: 1, 2, 3, ... (use a class variable `next_id = 1`)
              - a class variable `roster` (a list) collects the names of all students created, in order
          """,
          example_in='Student("SpongeBob").id', example_out="1",
          starter=r'''
              class Student:
                  def __init__(self, name):
                      self.name = name


              s1 = Student("SpongeBob")
              s2 = Student("Patrick")
              s3 = Student("Sandy")
          ''',
          hints=["Class body: `next_id = 1` and `roster = []`.",
                 "In __init__: `self.id = Student.next_id`, then `Student.next_id += 1`.",
                 "Also `Student.roster.append(name)`."],
          tests=[T(check="(s1.id, s2.id, s3.id) == (1, 2, 3)", name="unique ids"),
                 T(check="Student.next_id == 4"),
                 T(check="Student.roster == ['SpongeBob', 'Patrick', 'Sandy']", name="roster in order"),
                 T(check="s1.roster is Student.roster and 'roster' not in vars(s1)", name="one shared list")],
          solution=r'''
              class Student:
                  next_id = 1
                  roster = []

                  def __init__(self, name):
                      self.name = name
                      self.id = Student.next_id
                      Student.next_id += 1
                      Student.roster.append(name)


              s1 = Student("SpongeBob")
              s2 = Student("Patrick")
              s3 = Student("Sandy")
          ''',
          explain="The id is copied into an *instance* variable, so it stays fixed for that student while the class counter moves on. The roster is deliberately one shared list: append() changes it in place, so there's still only one list."),
    ],
)

# ---------------------------------------------------------------- 049
lesson(
    49,
    summary="""
        Inheritance lets a class inherit the attributes and methods of another class, like a child inheriting
        traits from a parent. It helps with code reusability and extensibility. The video's parent class
        `Animal` has a constructor that sets `name` and `is_alive = True`, plus eat() and sleep() methods.
        `class Dog(Animal):`, `Cat(Animal)` and `Mouse(Animal)` list the parent in parentheses (the
        inheritance list) and, even with only `pass` as their body, Scooby, Garfield and Mickey can eat and
        sleep. Changing "is sleeping" to "is asleep" in the parent changes it for every child at once,
        instead of editing copies in every class. Children can also have their own methods: speak() prints
        Woof, Meow or Squeak.
    """,
    objectives=[
        "Create a child class with `class Child(Parent):`",
        "Use attributes and methods a child inherits without redefining them",
        "Give child classes their own extra methods",
        "Explain why inheritance reduces duplicated code",
    ],
    why="""
        Without inheritance, shared code gets copy-pasted into every similar class, and every fix has to be
        made many times. Inheritance puts shared behaviour in one place. It's also how most frameworks work:
        you inherit from their classes and add your own parts.
    """,
    terms=["inheritance", "parent class", "child class", "inheritance list", "subclass", "superclass", "reusability"],
    concepts=[
        C("Inheritance list", "`class Dog(Animal):`: the class in parentheses is the parent. Dog gets everything Animal has."),
        C("Inherited constructor", "If the child has no __init__, the parent's is used. That's why `Dog(\"Scooby\")` needs exactly the name Animal's constructor asks for."),
        C("Write once, change once", "eat() and sleep() live only in Animal. A change there reaches Dog, Cat and Mouse automatically."),
        C("Child-specific methods", "Each child can add its own methods: dogs speak \"Woof!\", cats \"Meow!\". Those methods don't exist on Animal or the other children."),
    ],
    examples=[
        X("Three children, one parent", r'''
            class Animal:
                def __init__(self, name):
                    self.name = name
                    self.is_alive = True

                def eat(self):
                    print(f"{self.name} is eating")

                def sleep(self):
                    print(f"{self.name} is asleep")


            class Dog(Animal):
                def speak(self):
                    print("Woof!")


            class Cat(Animal):
                def speak(self):
                    print("Meow!")


            class Mouse(Animal):
                def speak(self):
                    print("Squeak!")


            dog = Dog("Scooby")
            cat = Cat("Garfield")
            mouse = Mouse("Mickey")

            print(dog.name, dog.is_alive)
            cat.eat()
            mouse.sleep()
            dog.speak()
            cat.speak()
        ''', "Dog, Cat and Mouse don't define name, is_alive, eat or sleep, but they have them all through Animal."),
    ],
    syntax=[
        S("class Dog(Animal):", "Dog inherits from Animal"),
        S("class Dog(Animal):\n    pass", "A child with nothing extra"),
        S('Dog("Scooby")', "Uses Animal's constructor"),
        S("issubclass(Dog, Animal)", "True if Dog inherits from Animal"),
        S("isinstance(dog, Animal)", "True: a Dog object is also an Animal"),
    ],
    mistakes=[
        M("Forgetting the parentheses / parent name.", "`class Dog:` doesn't inherit anything. Write `class Dog(Animal):`."),
        M("Copy-pasting the parent's methods into each child.", "Then you have to fix bugs in several places. Keep shared methods only in the parent."),
        M("Expecting the parent to have the child's methods.", "Animal(\"x\").speak() fails: speak was only defined on the children. Inheritance flows from parent to child, not back."),
    ],
    accuracy=[
        "Parent/child are also called superclass/subclass; this matters for the next videos, because `super()` refers to the parent.",
        "isinstance(obj, Class) and issubclass(Child, Parent) let you ask about these relationships in code. Both treat a child as a kind of its parent.",
    ],
    guided=[
        G("Make Cat inherit from Animal so the program prints `Garfield is eating`.",
          'class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def eat(self):\n        print(f"{self.name} is eating")\n\n\nclass Cat(___):\n    pass\n\n\ncat = Cat("Garfield")\ncat.eat()',
          'class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def eat(self):\n        print(f"{self.name} is eating")\n\n\nclass Cat(Animal):\n    pass\n\n\ncat = Cat("Garfield")\ncat.eat()',
          "The parent goes in the parentheses after the class name."),
    ],
    check=[
        Q("predict", "What is printed?", "Mickey is eating\nTrue",
          'class Animal:\n    def __init__(self, name):\n        self.name = name\n        self.is_alive = True\n\n    def eat(self):\n        print(f"{self.name} is eating")\n\nclass Mouse(Animal):\n    pass\n\nm = Mouse("Mickey")\nm.eat()\nprint(m.is_alive)'),
        Q("predict", "What is printed?", "True\nFalse",
          'class Animal:\n    pass\n\nclass Dog(Animal):\n    pass\n\nprint(isinstance(Dog(), Animal))\nprint(isinstance(Animal(), Dog))'),
        Q("concept", "Name two benefits of inheritance from the video.", "Reusability (write shared code once in the parent) and extensibility (children add their own methods; one change in the parent reaches every child)."),
    ],
    takeaways=[
        "`class Child(Parent):` gives Child everything Parent has.",
        "Put shared attributes and methods in the parent only.",
        "Children add their own specific methods.",
        "A child object is also an instance of its parent.",
    ],
    cards=[
        Card("syntax", "Make class Hawk inherit from class Bird.", "class Hawk(Bird):"),
        Card("predict", "What is printed?", "Rex is sleeping", 'class Animal:\n    def __init__(self, name):\n        self.name = name\n    def sleep(self):\n        print(f"{self.name} is sleeping")\n\nclass Dog(Animal):\n    pass\n\nDog("Rex").sleep()'),
        Card("debug", "Why does `Dog(\"Rex\")` raise TypeError: Dog() takes no arguments?", "Dog doesn't inherit from Animal (no parent in parentheses), so it has no constructor that accepts a name.",
             'class Animal:\n    def __init__(self, name):\n        self.name = name\n\nclass Dog:\n    pass\n\nDog("Rex")'),
        Card("explain", "Why put eat() in Animal instead of in Dog, Cat and Mouse?", "Written once, it's inherited by every child. A fix or change happens in one place instead of three (or hundreds)."),
        Card("concept", "Does a parent class get the methods of its children?", "No. Inheritance flows down: children get the parent's members, the parent knows nothing about the children's extras."),
        Card("apply", "You have Car, Truck and Bike that all need start() and stop(). How do you organise them?", "Create a parent class Vehicle with start() and stop(), and make Car, Truck and Bike inherit from it."),
    ],
    exercises=[
        E("beginner", "Inherit the basics",
          objective="Use the inheritance list.",
          prompt="""
              Make Dog and Cat inherit from Animal so the program prints:

                  Scooby is eating
                  Garfield is sleeping
          """,
          example_in="(no input)", example_out="Scooby is eating\nGarfield is sleeping",
          starter=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name
                      self.is_alive = True

                  def eat(self):
                      print(f"{self.name} is eating")

                  def sleep(self):
                      print(f"{self.name} is sleeping")


              class Dog:
                  pass


              class Cat:
                  pass


              dog = Dog("Scooby")
              cat = Cat("Garfield")
              dog.eat()
              cat.sleep()
          ''',
          hints=["The parent class goes in parentheses after the child's name.",
                 "class Dog(Animal):"],
          tests=[T(expect=["Scooby is eating", "Garfield is sleeping"]),
                 T(check="issubclass(Dog, Animal) and issubclass(Cat, Animal)"),
                 T(check="dog.is_alive is True", name="inherited attribute")],
          solution=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name
                      self.is_alive = True

                  def eat(self):
                      print(f"{self.name} is eating")

                  def sleep(self):
                      print(f"{self.name} is sleeping")


              class Dog(Animal):
                  pass


              class Cat(Animal):
                  pass


              dog = Dog("Scooby")
              cat = Cat("Garfield")
              dog.eat()
              cat.sleep()
          ''',
          explain="With Animal in the inheritance list, Dog and Cat use Animal's constructor (so they accept a name) and its methods."),
        E("intermediate", "Different voices",
          objective="Add child-specific methods.",
          prompt="""
              Give Dog, Cat and Mouse a `speak()` method that prints `Woof!`, `Meow!` and `Squeak!`.
              Animal itself should **not** have a speak method.
          """,
          example_in="Dog('Scooby').speak()", example_out="Woof!",
          starter=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name


              class Dog(Animal):
                  pass


              class Cat(Animal):
                  pass


              class Mouse(Animal):
                  pass


              Dog("Scooby").speak()
              Cat("Garfield").speak()
              Mouse("Mickey").speak()
          ''',
          hints=["Replace each `pass` with a method.",
                 'class Dog(Animal):\n    def speak(self):\n        print("Woof!")'],
          tests=[T(expect=["Woof!", "Meow!", "Squeak!"]),
                 T(check="not hasattr(Animal('x'), 'speak')", name="Animal has no speak")],
          solution=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name


              class Dog(Animal):
                  def speak(self):
                      print("Woof!")


              class Cat(Animal):
                  def speak(self):
                      print("Meow!")


              class Mouse(Animal):
                  def speak(self):
                      print("Squeak!")


              Dog("Scooby").speak()
              Cat("Garfield").speak()
              Mouse("Mickey").speak()
          ''',
          explain="Each child extends the parent with its own behaviour. hasattr(obj, 'speak') is True only if the object (or its class chain) has that name, so Animal stays generic."),
        E("problem", "Remove the duplication",
          objective="Refactor copy-pasted code into a parent class.",
          prompt="""
              The three classes repeat the same constructor, eat() and sleep(), and someone already changed
              only one copy (Mouse says "is asleep"). Refactor:

              - create `Animal` with the constructor, eat() and sleep() (use "is asleep")
              - Dog, Cat and Mouse inherit from it and keep **only** their speak() method
          """,
          example_in="(no input)", example_out="Scooby is asleep\nGarfield is asleep\nMickey is asleep",
          starter=r'''
              class Dog:
                  def __init__(self, name):
                      self.name = name

                  def eat(self):
                      print(f"{self.name} is eating")

                  def sleep(self):
                      print(f"{self.name} is sleeping")

                  def speak(self):
                      print("Woof!")


              class Cat:
                  def __init__(self, name):
                      self.name = name

                  def eat(self):
                      print(f"{self.name} is eating")

                  def sleep(self):
                      print(f"{self.name} is sleeping")

                  def speak(self):
                      print("Meow!")


              class Mouse:
                  def __init__(self, name):
                      self.name = name

                  def eat(self):
                      print(f"{self.name} is eating")

                  def sleep(self):
                      print(f"{self.name} is asleep")

                  def speak(self):
                      print("Squeak!")


              for animal in [Dog("Scooby"), Cat("Garfield"), Mouse("Mickey")]:
                  animal.sleep()
          ''',
          hints=["Create `class Animal:` with __init__, eat and sleep (copied once).",
                 "Change each child to `class Dog(Animal):` and delete its copies of __init__, eat and sleep.",
                 "vars(Dog) should then only contain speak (plus Python's own entries)."],
          tests=[T(expect=["Scooby is asleep", "Garfield is asleep", "Mickey is asleep"]),
                 T(check="all(issubclass(c, Animal) for c in (Dog, Cat, Mouse))", name="all inherit from Animal"),
                 T(check="not any(m in vars(c) for c in (Dog, Cat, Mouse) for m in ('__init__', 'eat', 'sleep'))",
                   name="no duplicated methods in the children"),
                 T(check="'speak' in vars(Dog) and 'speak' in vars(Cat) and 'speak' in vars(Mouse)", name="children keep speak")],
          solution=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name

                  def eat(self):
                      print(f"{self.name} is eating")

                  def sleep(self):
                      print(f"{self.name} is asleep")


              class Dog(Animal):
                  def speak(self):
                      print("Woof!")


              class Cat(Animal):
                  def speak(self):
                      print("Meow!")


              class Mouse(Animal):
                  def speak(self):
                      print("Squeak!")


              for animal in [Dog("Scooby"), Cat("Garfield"), Mouse("Mickey")]:
                  animal.sleep()
          ''',
          explain="This is the change from the video in reverse: once the shared code lives only in Animal, the 'is asleep' wording is in one place and the children can't drift apart again."),
        E("challenge", "Account types",
          objective="Design a small class hierarchy.",
          prompt="""
              Write a parent class `Account(owner, balance=0)` with `deposit(amount)` (adds it) and
              `withdraw(amount)` (subtracts it only if there's enough money; returns True/False).

              Two children inherit from it and add one method each:
              - `SavingsAccount.add_interest(rate)` adds `balance * rate`, rounded to 2 decimals
              - `CheckingAccount.write_check(amount)` withdraws the amount and returns `"Check for $25"`,
                or `"Check bounced"` if the withdrawal fails

              deposit and withdraw must be written **only** in Account.
          """,
          example_in="s = SavingsAccount('Ann', 100); s.add_interest(0.05)", example_out="s.balance == 105.0",
          starter=r'''
              class Account:
                  def __init__(self, owner, balance=0):
                      self.owner = owner
                      self.balance = balance


              class SavingsAccount:
                  pass


              class CheckingAccount:
                  pass


              savings = SavingsAccount("Ann", 100)
              savings.deposit(100)
              savings.add_interest(0.05)
              checking = CheckingAccount("Bob", 50)
              c1 = checking.write_check(25)
              c2 = checking.write_check(100)
          ''',
          hints=["Both children start with `(Account)`.",
                 "withdraw: `if amount > self.balance: return False`, else subtract and return True.",
                 'write_check: `if self.withdraw(amount): return f"Check for ${amount}"` (a method can call another inherited method through self).'],
          tests=[T(check="savings.balance == 210.0", name="deposit then 5% interest"),
                 T(check="c1 == 'Check for $25' and c2 == 'Check bounced'"),
                 T(check="checking.balance == 25", name="bounced check doesn't withdraw"),
                 T(check="'deposit' not in vars(SavingsAccount) and 'withdraw' not in vars(CheckingAccount)", name="no duplicated methods"),
                 T(check="not hasattr(CheckingAccount('x'), 'add_interest')", name="checking accounts don't earn interest")],
          solution=r'''
              class Account:
                  def __init__(self, owner, balance=0):
                      self.owner = owner
                      self.balance = balance

                  def deposit(self, amount):
                      self.balance += amount

                  def withdraw(self, amount):
                      if amount > self.balance:
                          return False
                      self.balance -= amount
                      return True


              class SavingsAccount(Account):
                  def add_interest(self, rate):
                      self.balance = round(self.balance + self.balance * rate, 2)


              class CheckingAccount(Account):
                  def write_check(self, amount):
                      if self.withdraw(amount):
                          return f"Check for ${amount}"
                      return "Check bounced"


              savings = SavingsAccount("Ann", 100)
              savings.deposit(100)
              savings.add_interest(0.05)
              checking = CheckingAccount("Bob", 50)
              c1 = checking.write_check(25)
              c2 = checking.write_check(100)
          ''',
          explain="The shared rules (deposit/withdraw) live once in Account; each child adds only what makes it special. write_check reuses the inherited withdraw through self, so the 'enough money?' rule is never duplicated."),
    ],
)

# ---------------------------------------------------------------- 050
lesson(
    50,
    summary="""
        Two more forms of inheritance. **Multiple inheritance**: a child inherits from more than one parent,
        listed in the inheritance list. The video's `Prey` class has flee() and `Predator` has hunt(); Rabbit
        inherits Prey, Hawk inherits Predator, and Fish inherits both (`class Fish(Prey, Predator):`), so a
        rabbit can't hunt and a hawk can't flee (AttributeError), but a fish can do both. **Multi-level
        inheritance**: a parent inherits from another parent. Prey and Predator now inherit from `Animal`
        (the grandparent), which has eat(), sleep() and a constructor that assigns the name. The children don't
        need their own constructors; they implicitly use the one they inherit. With f-strings the output
        becomes "Bugs is fleeing", "Tony is hunting", "Nemo is eating" and so on.
    """,
    objectives=[
        "Inherit from two parents with `class C(A, B):`",
        "Build a three-level chain: grandparent → parent → child",
        "Know which methods each class has and predict AttributeError for missing ones",
        "Rely on an inherited constructor instead of writing one in every class",
    ],
    why="""
        Real things belong to several categories at once (a fish is prey *and* a predator) and categories
        are nested (prey are animals). Multiple and multi-level inheritance model this without copying
        code. Small "ability" classes like Prey and Predator are known as mixins.
    """,
    terms=["multiple inheritance", "multi-level inheritance", "grandparent class", "AttributeError", "mixin", "MRO"],
    concepts=[
        C("Multiple inheritance", "List several parents: `class Fish(Prey, Predator):`. Fish gets flee() from Prey and hunt() from Predator."),
        C("Multi-level inheritance", "`class Prey(Animal):` and `class Rabbit(Prey):`. Rabbit gets everything from Prey *and* from Animal, like a grandchild."),
        C("Missing abilities", "A Rabbit has no hunt() because neither Prey nor Animal defines it: `rabbit.hunt()` raises AttributeError."),
        C("Inherited constructor", "Only Animal assigns the name. Rabbit, Hawk and Fish have no __init__ so Python uses the nearest one up the chain."),
    ],
    examples=[
        X("Prey, predators and a fish that's both", r'''
            class Animal:
                def __init__(self, name):
                    self.name = name

                def eat(self):
                    print(f"{self.name} is eating")

                def sleep(self):
                    print(f"{self.name} is sleeping")


            class Prey(Animal):
                def flee(self):
                    print(f"{self.name} is fleeing")


            class Predator(Animal):
                def hunt(self):
                    print(f"{self.name} is hunting")


            class Rabbit(Prey):
                pass


            class Hawk(Predator):
                pass


            class Fish(Prey, Predator):
                pass


            rabbit = Rabbit("Bugs")
            hawk = Hawk("Tony")
            fish = Fish("Nemo")

            rabbit.flee()
            hawk.hunt()
            fish.eat()
            fish.flee()
            fish.hunt()
        ''', "Fish reaches Animal through both of its parents, but Python only uses Animal's methods once."),
        X("What a rabbit can't do", r'''
            class Prey:
                def flee(self):
                    print("This animal is fleeing")


            class Rabbit(Prey):
                pass


            rabbit = Rabbit()
            print(hasattr(rabbit, "flee"))
            print(hasattr(rabbit, "hunt"))
        ''', "hasattr() asks whether an object has an attribute or method, without crashing like rabbit.hunt() would."),
    ],
    syntax=[
        S("class Fish(Prey, Predator):", "Multiple inheritance"),
        S("class Prey(Animal):\nclass Rabbit(Prey):", "Multi-level inheritance"),
        S('hasattr(obj, "hunt")', "Does obj have a hunt attribute/method?"),
        S("Fish.__mro__", "The order Python searches classes for a method"),
    ],
    mistakes=[
        M("Calling a method only the other parent has.", "rabbit.hunt() → AttributeError: Rabbit inherits only Prey. Add Predator to its inheritance list if it should hunt."),
        M("Writing the same constructor in every level.", "Assign shared attributes once in the top class; children inherit it unless they need extra setup."),
        M("Forgetting to make Prey/Predator inherit from Animal.", "Then Rabbit(\"Bugs\") fails (no constructor taking a name) and eat() doesn't exist."),
    ],
    accuracy=[
        "When two parents define the same method name, Python uses the Method Resolution Order (MRO): left to right through the inheritance list, then upwards. `Fish.__mro__` shows it: Fish, Prey, Predator, Animal, object.",
        "Every class ultimately inherits from `object`, which is why even an empty class has methods like __init__ and __str__.",
    ],
    guided=[
        G("Make Duck both a Swimmer and a Flyer so it prints `swimming` then `flying`.",
          'class Swimmer:\n    def swim(self):\n        print("swimming")\n\n\nclass Flyer:\n    def fly(self):\n        print("flying")\n\n\nclass Duck(___, ___):\n    pass\n\n\nduck = Duck()\nduck.swim()\nduck.fly()',
          'class Swimmer:\n    def swim(self):\n        print("swimming")\n\n\nclass Flyer:\n    def fly(self):\n        print("flying")\n\n\nclass Duck(Swimmer, Flyer):\n    pass\n\n\nduck = Duck()\nduck.swim()\nduck.fly()',
          "List both parents, separated by a comma."),
    ],
    check=[
        Q("predict", "What is printed?", "True\nFalse",
          'class Prey:\n    def flee(self):\n        pass\n\nclass Predator:\n    def hunt(self):\n        pass\n\nclass Hawk(Predator):\n    pass\n\nprint(hasattr(Hawk(), "hunt"))\nprint(hasattr(Hawk(), "flee"))'),
        Q("predict", "What is printed?", "Nemo is sleeping",
          'class Animal:\n    def __init__(self, name):\n        self.name = name\n    def sleep(self):\n        print(f"{self.name} is sleeping")\n\nclass Prey(Animal):\n    pass\n\nclass Fish(Prey):\n    pass\n\nFish("Nemo").sleep()'),
        Q("concept", "What's the difference between multiple and multi-level inheritance?", "Multiple: one class has several parents side by side (Fish(Prey, Predator)). Multi-level: a chain, where a parent itself has a parent (Rabbit → Prey → Animal)."),
    ],
    takeaways=[
        "Multiple inheritance: `class C(A, B):` combines abilities.",
        "Multi-level inheritance: children also get the grandparent's members.",
        "Assign shared attributes once, as high up as makes sense.",
        "Missing methods raise AttributeError; hasattr() checks safely.",
    ],
    cards=[
        Card("syntax", "Make class Fish inherit from both Prey and Predator.", "class Fish(Prey, Predator):"),
        Card("predict", "What is printed?", "False", 'class Prey:\n    def flee(self):\n        pass\n\nclass Rabbit(Prey):\n    pass\n\nprint(hasattr(Rabbit(), "hunt"))'),
        Card("concept", "What is multi-level inheritance?", "A chain of inheritance: C inherits from B, which inherits from A. C gets the members of both B and A."),
        Card("debug", "Why does `Rabbit(\"Bugs\")` fail with TypeError: Rabbit() takes no arguments?", "Prey doesn't inherit from Animal, so no class in Rabbit's chain has a constructor that takes a name. Write class Prey(Animal):.",
             'class Animal:\n    def __init__(self, name):\n        self.name = name\n\nclass Prey:\n    pass\n\nclass Rabbit(Prey):\n    pass'),
        Card("explain", "Why doesn't Fish need its own constructor in the video?", "It has nothing extra to initialise, so Python uses the constructor it inherits (Animal's, through Prey)."),
        Card("apply", "A Penguin can swim and walk but not fly. Given Swimmer, Walker and Flyer classes, what do you write?", "class Penguin(Swimmer, Walker):"),
    ],
    exercises=[
        E("beginner", "A fish is both",
          objective="Use multiple inheritance.",
          prompt="""
              Nemo should be able to flee **and** hunt. Fix the Fish class so the program prints
              `Nemo is fleeing` and `Nemo is hunting`.
          """,
          example_in="(no input)", example_out="Nemo is fleeing\nNemo is hunting",
          starter=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name


              class Prey(Animal):
                  def flee(self):
                      print(f"{self.name} is fleeing")


              class Predator(Animal):
                  def hunt(self):
                      print(f"{self.name} is hunting")


              class Fish(Prey):
                  pass


              fish = Fish("Nemo")
              fish.flee()
              fish.hunt()
          ''',
          hints=["Fish needs a second parent.", "class Fish(Prey, Predator):"],
          tests=[T(expect=["Nemo is fleeing", "Nemo is hunting"]),
                 T(check="issubclass(Fish, Prey) and issubclass(Fish, Predator)")],
          solution=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name


              class Prey(Animal):
                  def flee(self):
                      print(f"{self.name} is fleeing")


              class Predator(Animal):
                  def hunt(self):
                      print(f"{self.name} is hunting")


              class Fish(Prey, Predator):
                  pass


              fish = Fish("Nemo")
              fish.flee()
              fish.hunt()
          ''',
          explain="Adding Predator to the inheritance list gives Fish hunt() in addition to flee()."),
        E("intermediate", "Add the grandparent",
          objective="Build multi-level inheritance.",
          prompt="""
              Make Prey and Predator inherit from Animal so that every creature has a name and can eat and
              sleep. Expected output:

                  Bugs is eating
                  Tony is sleeping
                  Tony is hunting
          """,
          example_in="(no input)", example_out="Bugs is eating\nTony is sleeping\nTony is hunting",
          starter=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name

                  def eat(self):
                      print(f"{self.name} is eating")

                  def sleep(self):
                      print(f"{self.name} is sleeping")


              class Prey:
                  def flee(self):
                      print(f"{self.name} is fleeing")


              class Predator:
                  def hunt(self):
                      print(f"{self.name} is hunting")


              class Rabbit(Prey):
                  pass


              class Hawk(Predator):
                  pass


              Rabbit("Bugs").eat()
              hawk = Hawk("Tony")
              hawk.sleep()
              hawk.hunt()
          ''',
          hints=["Only two lines change: the Prey and Predator class headers.", "class Prey(Animal):"],
          tests=[T(expect=["Bugs is eating", "Tony is sleeping", "Tony is hunting"]),
                 T(check="issubclass(Rabbit, Animal) and issubclass(Hawk, Animal)", name="grandparent reached")],
          solution=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name

                  def eat(self):
                      print(f"{self.name} is eating")

                  def sleep(self):
                      print(f"{self.name} is sleeping")


              class Prey(Animal):
                  def flee(self):
                      print(f"{self.name} is fleeing")


              class Predator(Animal):
                  def hunt(self):
                      print(f"{self.name} is hunting")


              class Rabbit(Prey):
                  pass


              class Hawk(Predator):
                  pass


              Rabbit("Bugs").eat()
              hawk = Hawk("Tony")
              hawk.sleep()
              hawk.hunt()
          ''',
          explain="Rabbit → Prey → Animal: Python searches up the chain for the constructor, eat and sleep, and finds them in the grandparent."),
        E("problem", "What can it do?",
          objective="Inspect objects with hasattr().",
          prompt="""
              Using the classes from the video, write `abilities(creature)` that returns a list of the
              abilities the creature has, checking `"flee"` then `"hunt"` in that order.

              `abilities(Rabbit("Bugs"))` → `["flee"]`, `abilities(Fish("Nemo"))` → `["flee", "hunt"]`
          """,
          example_in='abilities(Hawk("Tony"))', example_out="['hunt']",
          starter=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name


              class Prey(Animal):
                  def flee(self):
                      print(f"{self.name} is fleeing")


              class Predator(Animal):
                  def hunt(self):
                      print(f"{self.name} is hunting")


              class Rabbit(Prey):
                  pass


              class Hawk(Predator):
                  pass


              class Fish(Prey, Predator):
                  pass


              def abilities(creature):
                  return []
          ''',
          hints=['hasattr(creature, "flee") is True if the creature can flee.',
                 "Loop over the two names and append the ones the creature has.",
                 'return [a for a in ["flee", "hunt"] if hasattr(creature, a)]'],
          tests=[T(check="abilities(Rabbit('Bugs')) == ['flee']"),
                 T(check="abilities(Hawk('Tony')) == ['hunt']"),
                 T(check="abilities(Fish('Nemo')) == ['flee', 'hunt']"),
                 T(check="abilities(Animal('Generic')) == []")],
          solution=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name


              class Prey(Animal):
                  def flee(self):
                      print(f"{self.name} is fleeing")


              class Predator(Animal):
                  def hunt(self):
                      print(f"{self.name} is hunting")


              class Rabbit(Prey):
                  pass


              class Hawk(Predator):
                  pass


              class Fish(Prey, Predator):
                  pass


              def abilities(creature):
                  found = []
                  for ability in ["flee", "hunt"]:
                      if hasattr(creature, ability):
                          found.append(ability)
                  return found
          ''',
          explain="hasattr() looks through the whole inheritance chain, exactly as calling the method would, but returns True/False instead of raising AttributeError."),
        E("challenge", "Ability mixins",
          objective="Compose classes from small ability parents.",
          prompt="""
              Create `Animal(name)` and three ability classes that inherit from it. Each method **returns**
              a string:
              - `Swimmer.swim()` → `"Donald is swimming"`
              - `Flyer.fly()` → `"Donald is flying"`
              - `Walker.walk()` → `"Donald is walking"`

              Then: `Duck` can do all three, `Penguin` can swim and walk (not fly), `Eagle` can fly and walk.
          """,
          example_in='Penguin("Pingu").swim()', example_out="Pingu is swimming",
          starter="class Animal:\n    def __init__(self, name):\n        self.name = name\n",
          hints=["`class Swimmer(Animal):` with `def swim(self): return f\"{self.name} is swimming\"`; same for Flyer and Walker.",
                 "class Duck(Swimmer, Flyer, Walker): pass",
                 "Penguin and Eagle list only the abilities they have."],
          tests=[T(check="Duck('Donald').swim() == 'Donald is swimming' and Duck('Donald').fly() == 'Donald is flying' and Duck('Donald').walk() == 'Donald is walking'", name="duck does everything"),
                 T(check="Penguin('Pingu').swim() == 'Pingu is swimming' and Penguin('Pingu').walk() == 'Pingu is walking'"),
                 T(check="not hasattr(Penguin('Pingu'), 'fly')", name="penguins can't fly"),
                 T(check="Eagle('Sam').fly() == 'Sam is flying' and not hasattr(Eagle('Sam'), 'swim')"),
                 T(check="isinstance(Penguin('Pingu'), Animal)", name="everything is an Animal")],
          solution=r'''
              class Animal:
                  def __init__(self, name):
                      self.name = name


              class Swimmer(Animal):
                  def swim(self):
                      return f"{self.name} is swimming"


              class Flyer(Animal):
                  def fly(self):
                      return f"{self.name} is flying"


              class Walker(Animal):
                  def walk(self):
                      return f"{self.name} is walking"


              class Duck(Swimmer, Flyer, Walker):
                  pass


              class Penguin(Swimmer, Walker):
                  pass


              class Eagle(Flyer, Walker):
                  pass
          ''',
          explain="Each ability is written once and combined freely, which is the point of multiple inheritance. All three ability classes share the Animal grandparent, so every creature still gets one name and one constructor."),
    ],
)

# ---------------------------------------------------------------- 051
lesson(
    51,
    summary="""
        An abstract class is a class that can't be instantiated on its own; it's meant to be subclassed and is
        "incomplete" by design. It can contain abstract methods, which are declared but have no implementation.
        The video imports `from abc import ABC, abstractmethod`, makes `class Vehicle(ABC):` and marks go() and
        stop() with the `@abstractmethod` decorator. `Vehicle()` raises TypeError (can't instantiate abstract
        class ... with abstract methods go, stop). A child that inherits from it must implement every abstract
        method: Car and Motorcycle define both and work, while Boat at first forgets stop() and creating a boat
        raises TypeError until "You anchor the boat" is added. Abstract methods act as a set of checks and
        balances: forgetting a required method fails immediately.
    """,
    objectives=[
        "Create an abstract class with ABC and @abstractmethod",
        "Explain why an abstract class can't be instantiated",
        "Implement every abstract method in a concrete child class",
        "Read the TypeError that names the missing methods",
    ],
    why="""
        When a team writes many related classes, an abstract parent is a contract: 'every vehicle must be
        able to go and stop'. Python enforces it the moment someone forgets, instead of crashing much later
        when the missing method is finally called.
    """,
    terms=["abstract class", "abstract method", "ABC", "@abstractmethod", "decorator", "concrete class", "instantiate"],
    concepts=[
        C("Abstract class", "A class that's incomplete on purpose. You can't create objects from it, only from children that complete it."),
        C("ABC and @abstractmethod", "`from abc import ABC, abstractmethod`. Inherit from ABC, and put `@abstractmethod` above each method children must provide. The body is usually just `pass`."),
        C("The contract", "A child is only instantiable when it implements *all* abstract methods. Missing one → TypeError naming it."),
        C("Concrete classes", "Car and Motorcycle implement go() and stop(), so they are 'concrete': `Car()` works."),
    ],
    examples=[
        X("Vehicles that must go and stop", r'''
            from abc import ABC, abstractmethod


            class Vehicle(ABC):
                @abstractmethod
                def go(self):
                    pass

                @abstractmethod
                def stop(self):
                    pass


            class Car(Vehicle):
                def go(self):
                    print("You drive the car")

                def stop(self):
                    print("You stop the car")


            class Boat(Vehicle):
                def go(self):
                    print("You sail the boat")

                def stop(self):
                    print("You anchor the boat")


            car = Car()
            boat = Boat()
            car.go()
            boat.stop()
        ''', "Both children fulfil the contract, so they can be created and used."),
        X("What happens when the contract is broken", r'''
            from abc import ABC, abstractmethod


            class Vehicle(ABC):
                @abstractmethod
                def go(self):
                    pass

                @abstractmethod
                def stop(self):
                    pass


            class Boat(Vehicle):
                def go(self):
                    print("You sail the boat")


            for cls in (Vehicle, Boat):
                try:
                    cls()
                except TypeError as error:
                    print(error)
        ''', "Both fail at creation time, and the message says which abstract methods are missing. (try/except is covered in a later lesson; here it just lets us print the errors.)"),
    ],
    syntax=[
        S("from abc import ABC, abstractmethod", "Import the tools"),
        S("class Vehicle(ABC):", "An abstract base class"),
        S("@abstractmethod\ndef go(self):\n    pass", "A method children must implement"),
        S("class Car(Vehicle):", "A child that must implement go and stop"),
    ],
    mistakes=[
        M("Forgetting to inherit from ABC.", "Without `(ABC)` the @abstractmethod marks aren't enforced and Vehicle() works."),
        M("Implementing only some abstract methods.", "The child is still abstract; creating it raises TypeError listing the missing ones."),
        M("Misspelling the method name in the child (e.g. `def stopp`).", "Python sees stop() as still missing. Names must match exactly."),
        M("Trying to create the abstract class itself.", "Create one of the concrete children instead."),
    ],
    accuracy=[
        "An abstract class can also contain normal (concrete) methods and a constructor. Children inherit those like in any inheritance; only the @abstractmethod ones must be provided.",
        "`@abstractmethod` is a decorator: a line starting with @ that modifies the function below it. Decorators get their own lesson later in the playlist.",
    ],
    guided=[
        G("Make Shape abstract so that `Shape()` fails but `Square().area()` prints `area of a square`.",
          'from abc import ABC, abstractmethod\n\n\nclass Shape(___):\n    @___\n    def area(self):\n        pass\n\n\nclass Square(Shape):\n    def area(self):\n        print("area of a square")\n\n\nSquare().area()',
          'from abc import ABC, abstractmethod\n\n\nclass Shape(ABC):\n    @abstractmethod\n    def area(self):\n        pass\n\n\nclass Square(Shape):\n    def area(self):\n        print("area of a square")\n\n\nSquare().area()',
          "Inherit from the abstract base class and decorate the method."),
    ],
    check=[
        Q("predict", "What is printed?", "You ride the motorcycle\nYou stop the motorcycle",
          'from abc import ABC, abstractmethod\n\nclass Vehicle(ABC):\n    @abstractmethod\n    def go(self):\n        pass\n\n    @abstractmethod\n    def stop(self):\n        pass\n\nclass Motorcycle(Vehicle):\n    def go(self):\n        print("You ride the motorcycle")\n\n    def stop(self):\n        print("You stop the motorcycle")\n\nm = Motorcycle()\nm.go()\nm.stop()'),
        Q("concept", "Why would you *want* Vehicle() to fail?", "Vehicle is incomplete: it says vehicles go and stop but not how. Failing prevents half-built objects and forces every real vehicle to implement both."),
        Q("debug", "Creating a Boat raises TypeError. What's missing?", "Boat doesn't implement the abstract method stop(). Add `def stop(self): print(\"You anchor the boat\")`.",
          'class Boat(Vehicle):\n    def go(self):\n        print("You sail the boat")\n\nboat = Boat()'),
    ],
    takeaways=[
        "Abstract class = incomplete blueprint; you can't instantiate it.",
        "`class X(ABC)` + `@abstractmethod` declares what children must implement.",
        "Children are only usable once every abstract method exists.",
        "The TypeError appears when you create the object, not later.",
    ],
    cards=[
        Card("syntax", "What import do you need for abstract classes?", "from abc import ABC, abstractmethod"),
        Card("concept", "What is an abstract method?", "A method declared (with @abstractmethod) but not implemented in the abstract class; every concrete child must implement it."),
        Card("predict", "What is printed?", "True", 'from abc import ABC, abstractmethod\n\nclass Vehicle(ABC):\n    @abstractmethod\n    def go(self):\n        pass\n\nclass Car(Vehicle):\n    def go(self):\n        pass\n\nprint(isinstance(Car(), Vehicle))'),
        Card("debug", "Vehicle() should fail but it creates an object. Why?", "Vehicle doesn't inherit from ABC, so @abstractmethod isn't enforced. Write class Vehicle(ABC):.",
             'from abc import abstractmethod\n\nclass Vehicle:\n    @abstractmethod\n    def go(self):\n        pass'),
        Card("explain", "How do abstract methods act as 'checks and balances'?", "If a child forgets a required method, creating it fails immediately with an error naming the method, instead of crashing later when the method is called."),
        Card("apply", "Every payment type (card, PayPal, cash) must have a pay(amount) method. How do you enforce it?", "Make an abstract class Payment(ABC) with @abstractmethod def pay(self, amount), and have each payment type inherit from it."),
    ],
    exercises=[
        E("beginner", "Make it abstract",
          objective="Turn a normal class into an abstract one.",
          prompt="""
              Make Vehicle an abstract class with abstract methods go() and stop(), so that `Vehicle()`
              raises TypeError while `Car()` still works and prints `You drive the car` / `You stop the car`.
          """,
          example_in="Vehicle()", example_out="TypeError: Can't instantiate abstract class Vehicle ...",
          starter=r'''
              class Vehicle:
                  def go(self):
                      pass

                  def stop(self):
                      pass


              class Car(Vehicle):
                  def go(self):
                      print("You drive the car")

                  def stop(self):
                      print("You stop the car")


              car = Car()
              car.go()
              car.stop()
          ''',
          hints=["Import ABC and abstractmethod from the abc module.",
                 "class Vehicle(ABC): and put @abstractmethod above go and stop."],
          tests=[T(expect=["You drive the car", "You stop the car"]),
                 T(check="raises(TypeError, Vehicle)", name="Vehicle() is not allowed")],
          solution=r'''
              from abc import ABC, abstractmethod


              class Vehicle(ABC):
                  @abstractmethod
                  def go(self):
                      pass

                  @abstractmethod
                  def stop(self):
                      pass


              class Car(Vehicle):
                  def go(self):
                      print("You drive the car")

                  def stop(self):
                      print("You stop the car")


              car = Car()
              car.go()
              car.stop()
          ''',
          explain="Inheriting from ABC switches on the enforcement, and @abstractmethod lists what's required. Car provides both, so it's concrete; Vehicle itself is not."),
        E("intermediate", "The forgotten method",
          objective="Read the abstract-class error and complete the child.",
          prompt="""
              Creating the boat crashes. Read the error, then fix Boat so the program prints
              `You sail the boat` and `You anchor the boat`.
          """,
          example_in="(no input)", example_out="You sail the boat\nYou anchor the boat",
          starter=r'''
              from abc import ABC, abstractmethod


              class Vehicle(ABC):
                  @abstractmethod
                  def go(self):
                      pass

                  @abstractmethod
                  def stop(self):
                      pass


              class Boat(Vehicle):
                  def go(self):
                      print("You sail the boat")


              boat = Boat()
              boat.go()
              boat.stop()
          ''',
          hints=["The error says: Can't instantiate abstract class Boat with abstract method stop.",
                 'def stop(self):\n    print("You anchor the boat")'],
          tests=[T(expect=["You sail the boat", "You anchor the boat"])],
          solution=r'''
              from abc import ABC, abstractmethod


              class Vehicle(ABC):
                  @abstractmethod
                  def go(self):
                      pass

                  @abstractmethod
                  def stop(self):
                      pass


              class Boat(Vehicle):
                  def go(self):
                      print("You sail the boat")

                  def stop(self):
                      print("You anchor the boat")


              boat = Boat()
              boat.go()
              boat.stop()
          ''',
          explain="The abstract parent caught the missing method at the moment the boat was created. Implementing stop() completes the contract."),
        E("problem", "Shapes with a shared describe()",
          objective="Mix abstract and concrete methods in one class.",
          prompt="""
              `Shape` is abstract with abstract methods `area()` and `perimeter()` and a normal method
              `describe()` that returns e.g. `"area 12, perimeter 14"` using them.

              Write the concrete class `Rectangle(width, height)` so that `Rectangle(3, 4).describe()`
              returns `"area 12, perimeter 14"`.
          """,
          example_in="Rectangle(3, 4).describe()", example_out="area 12, perimeter 14",
          starter=r'''
              from abc import ABC, abstractmethod


              class Shape(ABC):
                  @abstractmethod
                  def area(self):
                      pass

                  @abstractmethod
                  def perimeter(self):
                      pass

                  def describe(self):
                      return f"area {self.area()}, perimeter {self.perimeter()}"


              class Rectangle(Shape):
                  def __init__(self, width, height):
                      self.width = width
                      self.height = height

                  def area(self):
                      return self.width * self.height
          ''',
          hints=["Rectangle is still abstract: one method is missing.",
                 "Perimeter of a rectangle: 2 * (width + height).",
                 "Don't write describe() in Rectangle; it's inherited and calls your methods."],
          tests=[T(check="raises(TypeError, Shape)", name="Shape stays abstract"),
                 T(check="Rectangle(3, 4).area() == 12"),
                 T(check="Rectangle(3, 4).perimeter() == 14"),
                 T(check="Rectangle(3, 4).describe() == 'area 12, perimeter 14'"),
                 T(check="'describe' not in vars(Rectangle)", name="describe is inherited, not rewritten")],
          solution=r'''
              from abc import ABC, abstractmethod


              class Shape(ABC):
                  @abstractmethod
                  def area(self):
                      pass

                  @abstractmethod
                  def perimeter(self):
                      pass

                  def describe(self):
                      return f"area {self.area()}, perimeter {self.perimeter()}"


              class Rectangle(Shape):
                  def __init__(self, width, height):
                      self.width = width
                      self.height = height

                  def area(self):
                      return self.width * self.height

                  def perimeter(self):
                      return 2 * (self.width + self.height)
          ''',
          explain="The abstract parent can rely on methods it doesn't implement: describe() calls self.area() and self.perimeter(), which the child provides. Write the shared logic once, and require the specific parts."),
        E("challenge", "A command system",
          objective="Use an abstract class as a plug-in contract.",
          prompt="""
              Build a tiny command interpreter.

              - abstract class `Command(ABC)` with abstract methods `name()` (returns the command word)
                and `run(args)` (args is a list of strings, returns a string)
              - `Echo`: name `"echo"`, returns the args joined by spaces
              - `Add`: name `"add"`, returns the sum of the args as a string (`"5"` for `["2", "3"]`)
              - function `dispatch(commands, line)`: splits the line, finds the command whose name() is the
                first word and returns its run(rest); returns `"Unknown command"` if none matches
          """,
          example_in='dispatch([Echo(), Add()], "add 2 3")', example_out="5",
          starter=r'''
              from abc import ABC, abstractmethod


              def dispatch(commands, line):
                  return "Unknown command"
          ''',
          hints=["line.split() gives the words; words[0] is the command name, words[1:] the args.",
                 "Loop over commands: `if command.name() == words[0]: return command.run(words[1:])`.",
                 "Add.run: total = 0, add int(arg) for each arg, return str(total)."],
          tests=[T(check="raises(TypeError, Command)", name="Command is abstract"),
                 T(check="Echo().name() == 'echo' and Add().name() == 'add'"),
                 T(check="dispatch([Echo(), Add()], 'echo hi there') == 'hi there'"),
                 T(check="dispatch([Echo(), Add()], 'add 2 3') == '5'"),
                 T(check="dispatch([Echo(), Add()], 'add 10 20 30') == '60'"),
                 T(check="dispatch([Echo(), Add()], 'jump') == 'Unknown command'"),
                 T(check="isinstance(Echo(), Command) and isinstance(Add(), Command)", name="commands inherit from Command")],
          solution=r'''
              from abc import ABC, abstractmethod


              class Command(ABC):
                  @abstractmethod
                  def name(self):
                      pass

                  @abstractmethod
                  def run(self, args):
                      pass


              class Echo(Command):
                  def name(self):
                      return "echo"

                  def run(self, args):
                      return " ".join(args)


              class Add(Command):
                  def name(self):
                      return "add"

                  def run(self, args):
                      total = 0
                      for arg in args:
                          total += int(arg)
                      return str(total)


              def dispatch(commands, line):
                  words = line.split()
                  for command in commands:
                      if command.name() == words[0]:
                          return command.run(words[1:])
                  return "Unknown command"
          ''',
          explain="dispatch() doesn't know or care which commands exist; it only relies on the contract that every Command has name() and run(). Adding a new command is just adding a new class. This is how plug-in systems and many frameworks are built."),
    ],
)
