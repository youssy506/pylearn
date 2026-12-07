from textwrap import dedent
from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 057
COMPANY = r'''
    class Company:
        class Employee:
            def __init__(self, name, position):
                self.name = name
                self.position = position

            def get_details(self):
                return f"{self.name} {self.position}"

        def __init__(self, company_name):
            self.company_name = company_name
            self.employees = []

        def add_employee(self, name, position):
            new_employee = self.Employee(name, position)
            self.employees.append(new_employee)

        def list_employees(self):
            return [employee.get_details() for employee in self.employees]
'''

lesson(
    57,
    summary="""
        A nested class is a class defined inside another class (an inner class inside an outer class). The
        benefits: closely related classes are grouped logically, details that don't matter outside the outer
        class stay encapsulated, and the namespace stays clean. The video first shows a naming conflict (two
        top-level classes called Employee), then avoids it by nesting one Employee inside `Company` and
        another inside `Nonprofit`, since names only clash within the same scope. The worked example: Company
        has a constructor (company_name, an empty `employees` list), `add_employee(name, position)` that
        builds `self.Employee(name, position)` and appends it, and `list_employees()` returning a list
        comprehension of each employee's get_details(). Two companies (the Krusty Krab and the Chum Bucket)
        each keep their own employees.
    """,
    objectives=[
        "Define an inner class inside an outer class",
        "Create inner-class objects from the outer class with self.Inner(...)",
        "Use nesting to avoid naming conflicts between same-named classes",
        "Keep a list of inner objects and summarise them with a list comprehension",
    ],
    why="""
        Large programs import many modules, and two of them may both define Employee, Node or Config.
        Nesting a helper class inside the class that uses it keeps it out of the way and makes the
        relationship obvious.
    """,
    terms=["nested class", "inner class", "outer class", "namespace", "naming conflict", "scope"],
    concepts=[
        C("Inner and outer class", "`class Company:` with `class Employee:` indented inside it. Employee belongs to Company's namespace: its full name is Company.Employee."),
        C("Naming conflicts", "Two top-level classes called Employee: the second silently replaces the first. Company.Employee and Nonprofit.Employee can both exist because they live in different scopes."),
        C("Creating inner objects", "Inside a Company method, `self.Employee(name, position)` builds an employee. From outside you'd write `Company.Employee(...)`."),
        C("Watch the indentation", "Company's own __init__ and methods are indented at the Company level, not inside Employee."),
    ],
    examples=[
        X("A company and its employees", COMPANY + r'''

    company1 = Company("Krusty Krab")
    company1.add_employee("Eugene", "Manager")
    company1.add_employee("SpongeBob", "Cook")
    company1.add_employee("Squidward", "Cashier")

    company2 = Company("Chum Bucket")
    company2.add_employee("Sheldon", "Manager")
    company2.add_employee("Karen", "Assistant")

    for employee in company1.list_employees():
        print(employee)
    for employee in company2.list_employees():
        print(employee)
''', "Each company object keeps its own list of inner Employee objects."),
        X("Same name, no conflict", r'''
            class Company:
                class Employee:
                    kind = "company employee"


            class Nonprofit:
                class Employee:
                    kind = "nonprofit employee"


            print(Company.Employee.kind)
            print(Nonprofit.Employee.kind)
            print(Company.Employee is Nonprofit.Employee)
        ''', "Two classes named Employee coexist because each lives inside a different outer class."),
    ],
    syntax=[
        S("class Outer:\n    class Inner:\n        ...", "Define a nested class"),
        S("self.Inner(args)", "Create an inner object inside an outer method"),
        S("Outer.Inner(args)", "Create one from outside"),
        S("[e.get_details() for e in self.employees]", "Summarise the inner objects"),
    ],
    mistakes=[
        M("Writing Employee(...) inside a Company method.", "The inner class isn't a global name. Use self.Employee(...) (or Company.Employee(...))."),
        M("Indenting the outer class's methods inside the inner class.", "Then they become Employee methods. Company's __init__ and add_employee must line up with `class Employee:`."),
        M("Two top-level classes with the same name.", "The later definition overwrites the earlier one without any warning. Nest them or rename them."),
    ],
    accuracy=[
        "Python has no truly private classes: Company.Employee is still reachable from outside. Nesting signals that it's an internal detail of Company.",
        "An inner class doesn't automatically know about the outer object (an Employee has no link to its Company unless you pass one in).",
    ],
    guided=[
        G("Make add_employee create inner Employee objects. Expected output: `SpongeBob Cook`.",
          dedent(COMPANY.replace("new_employee = self.Employee(name, position)", "new_employee = ___.Employee(name, position)")) + "\n\ncompany = Company(\"Krusty Krab\")\ncompany.add_employee(\"SpongeBob\", \"Cook\")\nprint(company.list_employees()[0])",
          dedent(COMPANY) + "\n\ncompany = Company(\"Krusty Krab\")\ncompany.add_employee(\"SpongeBob\", \"Cook\")\nprint(company.list_employees()[0])",
          "Inside a method, reach the inner class through the object (self)."),
    ],
    check=[
        Q("predict", "What is printed?", "False",
          'class A:\n    class Item:\n        pass\n\nclass B:\n    class Item:\n        pass\n\nprint(A.Item is B.Item)'),
        Q("predict", "What is printed?", "2\n1",
          dedent(COMPANY) + '\nc1 = Company("Krusty Krab")\nc2 = Company("Chum Bucket")\nc1.add_employee("SpongeBob", "Cook")\nc1.add_employee("Squidward", "Cashier")\nc2.add_employee("Karen", "Assistant")\nprint(len(c1.employees))\nprint(len(c2.employees))'),
        Q("concept", "Name the three benefits of nested classes from the video.", "Logical grouping of closely related classes, encapsulating details that aren't relevant outside the outer class, and a cleaner namespace (fewer naming conflicts)."),
    ],
    takeaways=[
        "A nested class lives in its outer class's namespace: Outer.Inner.",
        "Same-named classes don't clash in different outer classes.",
        "Create inner objects with self.Inner(...) inside the outer class.",
        "Each outer object can keep its own list of inner objects.",
    ],
    cards=[
        Card("concept", "What is a nested class?", "A class defined inside another class. The inner class lives in the outer class's namespace (Outer.Inner)."),
        Card("syntax", "Inside a Company method, create an inner Employee named name with position.", "self.Employee(name, position)"),
        Card("predict", "What is printed?", "Cook", 'class Company:\n    class Employee:\n        def __init__(self, position):\n            self.position = position\n\nprint(Company.Employee("Cook").position)'),
        Card("debug", "Why does this raise NameError: name 'Employee' is not defined?", "Employee is nested inside Company, so it isn't a global name. Write self.Employee(...).",
             'class Company:\n    class Employee:\n        pass\n\n    def hire(self):\n        return Employee()'),
        Card("explain", "Why might you nest Employee inside Company instead of writing it at the top level?", "It groups related code, signals Employee only matters to Company, and avoids clashing with another Employee class (e.g. a nonprofit's) in a big program."),
        Card("apply", "A Library class needs a small Shelf class used nowhere else. Where do you put it?", "Nest it: class Library: class Shelf: ..., and create shelves with self.Shelf(...)."),
    ],
    exercises=[
        E("beginner", "Two employees, no conflict",
          objective="Use nesting to avoid a naming conflict.",
          prompt="""
              Both Employee classes are top-level, so the second overwrites the first. Nest the first inside
              `class Company:` and the second inside `class Nonprofit:` so the program prints
              `I work for a company` and `I work for a nonprofit`.
          """,
          example_in="(no input)", example_out="I work for a company\nI work for a nonprofit",
          starter=r'''
              class Employee:
                  def describe(self):
                      return "I work for a company"


              class Employee:
                  def describe(self):
                      return "I work for a nonprofit"


              print(Company.Employee().describe())
              print(Nonprofit.Employee().describe())
          ''',
          hints=["Write `class Company:` and indent the first Employee class under it.",
                 "Do the same with `class Nonprofit:` for the second one."],
          tests=[T(expect=["I work for a company", "I work for a nonprofit"]),
                 T(check="Company.Employee is not Nonprofit.Employee"),
                 T(check="'Employee' not in globals()", name="no top-level Employee")],
          solution=r'''
              class Company:
                  class Employee:
                      def describe(self):
                          return "I work for a company"


              class Nonprofit:
                  class Employee:
                      def describe(self):
                          return "I work for a nonprofit"


              print(Company.Employee().describe())
              print(Nonprofit.Employee().describe())
          ''',
          explain="Each Employee now lives in a different namespace, so neither replaces the other."),
        E("intermediate", "Hire employees",
          objective="Create inner objects from an outer method.",
          prompt="""
              Finish `add_employee(name, position)` so it creates a `Company.Employee` and appends it to
              `self.employees`.
          """,
          example_in='company.add_employee("SpongeBob", "Cook")', example_out="len(company.employees) == 1",
          starter=COMPANY.replace('''            new_employee = self.Employee(name, position)
            self.employees.append(new_employee)''', '''            pass''') + r'''

    company = Company("Krusty Krab")
    company.add_employee("Eugene", "Manager")
    company.add_employee("SpongeBob", "Cook")
''',
          hints=["new_employee = self.Employee(name, position)", "self.employees.append(new_employee)"],
          tests=[T(check="len(company.employees) == 2"),
                 T(check="isinstance(company.employees[1], Company.Employee) and company.employees[1].position == 'Cook'"),
                 T(check="Company('Chum Bucket').employees == []", name="each company has its own list")],
          solution=COMPANY + r'''

    company = Company("Krusty Krab")
    company.add_employee("Eugene", "Manager")
    company.add_employee("SpongeBob", "Cook")
''',
          explain="self.Employee looks up the inner class through the company object. The new object is stored in this company's own list."),
        E("problem", "Two companies, two rosters",
          objective="List the inner objects of separate outer objects.",
          prompt="""
              Write `list_employees()` (return a list of each employee's get_details()) and print both
              companies' employees, one per line:

                  Eugene Manager
                  SpongeBob Cook
                  Sheldon Manager
          """,
          example_in="(no input)", example_out="Eugene Manager\nSpongeBob Cook\nSheldon Manager",
          starter=COMPANY.replace('''        def list_employees(self):
            return [employee.get_details() for employee in self.employees]
''', '') + r'''

    company1 = Company("Krusty Krab")
    company1.add_employee("Eugene", "Manager")
    company1.add_employee("SpongeBob", "Cook")
    company2 = Company("Chum Bucket")
    company2.add_employee("Sheldon", "Manager")
''',
          hints=["return [employee.get_details() for employee in self.employees]",
                 "Loop over company1.list_employees() and print each item, then company2."],
          tests=[T(expect=["Eugene Manager", "SpongeBob Cook", "Sheldon Manager"]),
                 T(check="company2.list_employees() == ['Sheldon Manager']")],
          solution=COMPANY + r'''

    company1 = Company("Krusty Krab")
    company1.add_employee("Eugene", "Manager")
    company1.add_employee("SpongeBob", "Cook")
    company2 = Company("Chum Bucket")
    company2.add_employee("Sheldon", "Manager")

    for employee in company1.list_employees():
        print(employee)
    for employee in company2.list_employees():
        print(employee)
''',
          explain="The same class code serves both companies, but each object's employees list is separate."),
        E("challenge", "A team with numbered players",
          objective="Design an outer class that manages inner objects with a rule.",
          prompt="""
              Write `Team(name)` with a nested class `Player(name, number)`.
              - `add_player(name, number)` creates a Team.Player and returns True, or returns False if that
                shirt number is already taken in **this** team
              - `roster()` returns strings like `"#10 Messi"` in the order players were added
          """,
          example_in='team.add_player("Messi", 10)', example_out="True",
          starter="class Team:\n    pass\n",
          hints=["Team.__init__ stores the name and an empty players list.",
                 "Before creating a player, loop over self.players and return False if any has the same number.",
                 'roster: [f"#{p.number} {p.name}" for p in self.players]'],
          tests=[T(check="(lambda t: (t.add_player('Messi', 10), t.add_player('Neymar', 10)))(Team('A')) == (True, False)", name="numbers must be unique"),
                 T(check="(lambda t: (t.add_player('Messi', 10), t.add_player('Suarez', 9), t.roster())[2])(Team('A')) == ['#10 Messi', '#9 Suarez']"),
                 T(check="(lambda a, b: (a.add_player('X', 1), b.add_player('Y', 1)))(Team('A'), Team('B')) == (True, True)", name="teams are independent"),
                 T(check="(lambda t: (t.add_player('Z', 7), isinstance(t.players[0], Team.Player))[1])(Team('A'))", name="players are Team.Player objects")],
          solution=r'''
              class Team:
                  class Player:
                      def __init__(self, name, number):
                          self.name = name
                          self.number = number

                  def __init__(self, name):
                      self.name = name
                      self.players = []

                  def add_player(self, name, number):
                      for player in self.players:
                          if player.number == number:
                              return False
                      self.players.append(self.Player(name, number))
                      return True

                  def roster(self):
                      return [f"#{player.number} {player.name}" for player in self.players]
          ''',
          explain="Player is only meaningful inside a team, so it's nested. The outer class enforces the team-level rule (unique numbers) while the inner class just holds one player's data."),
    ],
)

# ---------------------------------------------------------------- 058
EMPLOYEE_STATIC = r'''
    class Employee:
        def __init__(self, name, position):
            self.name = name
            self.position = position

        def get_info(self):
            return f"{self.name} = {self.position}"

        @staticmethod
        def is_valid_position(position):
            valid_positions = ["Manager", "Cashier", "Cook", "Janitor"]
            return position in valid_positions
'''

lesson(
    58,
    summary="""
        A static method belongs to a class rather than to any object created from it. Instance methods
        (like get_info, which returns f"{self.name} = {self.position}") work on individual objects and take
        self. Static methods are best for general utility functions inside a class that don't need the
        class's data. They're marked with the `@staticmethod` decorator and have no self parameter. The video's
        `Employee.is_valid_position(position)` checks with `in` whether a position is one of Manager,
        Cashier, Cook or Janitor at the Krusty Krab. It's called on the class itself (`Employee.is_valid_position("Cook")`
        → True, "Rocket Scientist" → False) without creating any employee, whereas get_info is called on
        employee objects.
    """,
    objectives=[
        "Write a static method with @staticmethod and no self",
        "Call a static method on the class without creating an object",
        "Choose between an instance method and a static method",
    ],
    why="""
        Some helpers are related to a class but don't need any object: validating input, converting units,
        parsing text. Putting them in the class as static methods keeps them next to the code they serve.
    """,
    terms=["static method", "@staticmethod", "instance method", "utility function", "decorator"],
    concepts=[
        C("Instance methods", "Take self and work with one object's data: employee1.get_info()."),
        C("Static methods", "Marked with @staticmethod, no self. They can't see any object's attributes. Call them on the class: Employee.is_valid_position(\"Cook\")."),
        C("When to use one", "General utilities that relate to the class but need no instance or class data, like validating a job title."),
    ],
    examples=[
        X("Instance vs static", EMPLOYEE_STATIC + r'''

    print(Employee.is_valid_position("Cook"))
    print(Employee.is_valid_position("Rocket Scientist"))

    employee1 = Employee("Eugene", "Manager")
    employee2 = Employee("Squidward", "Cashier")
    employee3 = Employee("SpongeBob", "Cook")
    print(employee1.get_info())
    print(employee2.get_info())
    print(employee3.get_info())
''', "is_valid_position works before any employee exists; get_info needs one."),
    ],
    syntax=[
        S("@staticmethod\ndef helper(x):", "Define a static method (no self)"),
        S("ClassName.helper(x)", "Call it on the class"),
        S("obj.method()", "Call an instance method on an object"),
    ],
    mistakes=[
        M("Adding self to a static method.", "Static methods receive no automatic first argument; `def is_valid_position(self, position)` would expect two arguments."),
        M("Forgetting @staticmethod.", "Called on an object, Python then passes the object as the first argument: employee1.is_valid_position(\"Cook\") puts employee1 in position and \"Cook\" is an extra argument → TypeError."),
        M("Using self.something inside a static method.", "There's no self. If you need object data, it should be an instance method."),
    ],
    accuracy=[
        "Static methods can also be called through an object (employee1.is_valid_position(\"Cook\")), but calling them on the class makes it clear that no object is involved.",
        "A plain function outside the class would work just as well; a static method is mainly about organisation.",
    ],
    guided=[
        G("Make is_even a static method so `MathUtils.is_even(4)` prints `True`.",
          'class MathUtils:\n    ___\n    def is_even(number):\n        return number % 2 == 0\n\n\nprint(MathUtils.is_even(4))',
          'class MathUtils:\n    @staticmethod\n    def is_even(number):\n        return number % 2 == 0\n\n\nprint(MathUtils.is_even(4))',
          "The decorator goes on the line above def."),
    ],
    check=[
        Q("predict", "What is printed?", "True\nFalse", dedent(EMPLOYEE_STATIC) + '\nprint(Employee.is_valid_position("Janitor"))\nprint(Employee.is_valid_position("Pirate"))'),
        Q("predict", "What is printed?", "SpongeBob = Cook", dedent(EMPLOYEE_STATIC) + '\nprint(Employee("SpongeBob", "Cook").get_info())'),
        Q("concept", "When should a method be static instead of an instance method?", "When it doesn't need any object's data (no self): a general utility related to the class, such as validating or converting a value."),
    ],
    takeaways=[
        "Instance methods: take self, work on one object.",
        "Static methods: @staticmethod, no self, called on the class.",
        "Use static methods for utilities that need no object data.",
    ],
    cards=[
        Card("concept", "What is a static method?", "A method that belongs to the class, not to an object. It has no self parameter and is marked with @staticmethod."),
        Card("syntax", "Call the static method is_valid_position of Employee with \"Cook\".", 'Employee.is_valid_position("Cook")'),
        Card("predict", "What is printed?", "21.0", 'class Convert:\n    @staticmethod\n    def double(x):\n        return x * 2\n\nprint(Convert.double(10.5))'),
        Card("debug", "Why does employee1.is_valid_position(\"Cook\") raise TypeError?", "Without @staticmethod, Python passes employee1 as the first argument, so the call has one argument too many. Add @staticmethod.",
             'class Employee:\n    def is_valid_position(position):\n        return position in ["Cook"]'),
        Card("explain", "Why can't a static method use self.name?", "Static methods aren't called on an object, so there is no self; they only see their own parameters."),
        Card("apply", "Your Order class needs a helper that checks whether a coupon code is 8 characters. Static or instance method?", "Static: it needs only the code, not any order's data. @staticmethod def is_valid_coupon(code): return len(code) == 8"),
    ],
    exercises=[
        E("beginner", "Make it static",
          objective="Use the @staticmethod decorator.",
          prompt="""
              `is_valid_position` should work both as `Employee.is_valid_position("Cook")` and through an
              object. Make it a static method.
          """,
          example_in='employee1.is_valid_position("Cook")', example_out="True",
          starter=EMPLOYEE_STATIC.replace("        @staticmethod\n", "") + r'''

    employee1 = Employee("SpongeBob", "Cook")
    print(Employee.is_valid_position("Cook"))
    print(employee1.is_valid_position("Janitor"))
''',
          hints=["Add a decorator line above def is_valid_position.", "@staticmethod"],
          tests=[T(expect=["True", "True"]),
                 T(check="isinstance(vars(Employee)['is_valid_position'], staticmethod)", name="declared as a static method")],
          solution=EMPLOYEE_STATIC + r'''

    employee1 = Employee("SpongeBob", "Cook")
    print(Employee.is_valid_position("Cook"))
    print(employee1.is_valid_position("Janitor"))
''',
          explain="Without the decorator, calling through an object passes the object as an extra first argument. @staticmethod switches that off."),
        E("intermediate", "Instance info",
          objective="Write an instance method alongside a static one.",
          prompt="""
              Add an instance method `get_info()` that returns `"Eugene = Manager"` (name = position), and
              print it for both employees.
          """,
          example_in="(no input)", example_out="Eugene = Manager\nSquidward = Cashier",
          starter=EMPLOYEE_STATIC.replace('''        def get_info(self):
            return f"{self.name} = {self.position}"

''', '') + r'''

    employee1 = Employee("Eugene", "Manager")
    employee2 = Employee("Squidward", "Cashier")
''',
          hints=["Instance methods take self.", 'return f"{self.name} = {self.position}"', "print(employee1.get_info())"],
          tests=[T(expect=["Eugene = Manager", "Squidward = Cashier"])],
          solution=EMPLOYEE_STATIC + r'''

    employee1 = Employee("Eugene", "Manager")
    employee2 = Employee("Squidward", "Cashier")
    print(employee1.get_info())
    print(employee2.get_info())
''',
          explain="get_info needs one employee's data, so it's an instance method; is_valid_position doesn't, so it stays static."),
        E("problem", "A converter toolbox",
          objective="Group utility functions as static methods.",
          prompt="""
              Write a class `Converter` with three static methods (results rounded to 1 decimal):
              - `c_to_f(celsius)` → celsius × 9/5 + 32
              - `f_to_c(fahrenheit)` → (fahrenheit − 32) × 5/9
              - `km_to_miles(km)` → km × 0.621371
          """,
          example_in="Converter.c_to_f(100)", example_out="212.0",
          starter="class Converter:\n    pass\n",
          hints=["Each method gets @staticmethod and takes only the value.", "return round(celsius * 9 / 5 + 32, 1)"],
          tests=[T(check="Converter.c_to_f(100) == 212.0 and Converter.c_to_f(-40) == -40.0"),
                 T(check="Converter.f_to_c(212) == 100.0 and Converter.f_to_c(50) == 10.0"),
                 T(check="Converter.km_to_miles(10) == 6.2"),
                 T(check="all(isinstance(vars(Converter)[m], staticmethod) for m in ('c_to_f', 'f_to_c', 'km_to_miles'))", name="all static")],
          solution=r'''
              class Converter:
                  @staticmethod
                  def c_to_f(celsius):
                      return round(celsius * 9 / 5 + 32, 1)

                  @staticmethod
                  def f_to_c(fahrenheit):
                      return round((fahrenheit - 32) * 5 / 9, 1)

                  @staticmethod
                  def km_to_miles(km):
                      return round(km * 0.621371, 1)
          ''',
          explain="None of these needs an object, so a Converter is never created; the class just groups related utilities under one name."),
        E("challenge", "Clean and validate",
          objective="Use static helpers inside the constructor and from outside.",
          prompt="""
              Extend Employee with static methods:
              - `normalize(position)` returns the position stripped of spaces and in Title Case
                (`"  cook "` → `"Cook"`)
              - `is_valid_position(position)` normalizes first, then checks the list
              - `parse(line)` turns `"SpongeBob, cook"` into the tuple `("SpongeBob", "Cook")`

              The constructor stores the **normalized** position.
          """,
          example_in='Employee.parse("SpongeBob, cook")', example_out="('SpongeBob', 'Cook')",
          starter=EMPLOYEE_STATIC,
          hints=["normalize: return position.strip().title()",
                 "Inside the class, call static methods as Employee.normalize(...).",
                 'parse: name, position = line.split(","), then return (name.strip(), Employee.normalize(position))'],
          tests=[T(check="Employee.normalize('  cook ') == 'Cook'"),
                 T(check="Employee.is_valid_position(' manager') and not Employee.is_valid_position('pilot')"),
                 T(check="Employee.parse('SpongeBob, cook') == ('SpongeBob', 'Cook')"),
                 T(check="Employee('Sandy', 'janitor ').position == 'Janitor'", name="constructor normalizes"),
                 T(check="Employee('Sandy', 'janitor').get_info() == 'Sandy = Janitor'")],
          solution=r'''
              class Employee:
                  def __init__(self, name, position):
                      self.name = name
                      self.position = Employee.normalize(position)

                  def get_info(self):
                      return f"{self.name} = {self.position}"

                  @staticmethod
                  def normalize(position):
                      return position.strip().title()

                  @staticmethod
                  def is_valid_position(position):
                      valid_positions = ["Manager", "Cashier", "Cook", "Janitor"]
                      return Employee.normalize(position) in valid_positions

                  @staticmethod
                  def parse(line):
                      name, position = line.split(",")
                      return (name.strip(), Employee.normalize(position))
          ''',
          explain="Static helpers can be reused anywhere, including by the constructor and by each other. The cleaning rule lives in exactly one place."),
    ],
)

# ---------------------------------------------------------------- 059
STUDENT_CLS = r'''
    class Student:
        count = 0
        total_gpa = 0

        def __init__(self, name, gpa):
            self.name = name
            self.gpa = gpa
            Student.count += 1
            Student.total_gpa += gpa

        # instance method
        def get_info(self):
            return f"{self.name} {self.gpa}"

        @classmethod
        def get_count(cls):
            return f"Total # of students: {cls.count}"

        @classmethod
        def get_average_gpa(cls):
            if cls.count == 0:
                return 0
            else:
                return f"Average GPA: {cls.total_gpa / cls.count:.2f}"
'''

lesson(
    59,
    summary="""
        A class method allows operations related to the class itself. It's marked with `@classmethod` and
        takes `cls` (the class) as its first parameter, where instance methods take self (an object). The
        video's Student class has class variables `count` and `total_gpa`, updated in the constructor through
        `Student.`. The class method `get_count(cls)` returns "Total # of students" with cls.count (0 before
        any student, then 3 after SpongeBob 3.2, Patrick 2.0 and Sandy 4.0), and `get_average_gpa(cls)` returns
        0 if there are no students (avoiding division by zero) and otherwise total_gpa / count formatted with
        :.2f (3.07). Summary: instance methods for operations on objects, static methods for general utilities,
        class methods for class-level data.
    """,
    objectives=[
        "Write a class method with @classmethod and cls",
        "Read and update class variables through cls",
        "Guard against division by zero when no objects exist yet",
        "Compare instance, static and class methods",
    ],
    why="""
        Class-level questions ('how many students?', 'what's the average?') don't belong to any single
        object. Class methods answer them and, as you'll see in the exercises, are also the standard way to
        write alternative constructors.
    """,
    terms=["class method", "@classmethod", "cls", "class variable", "alternative constructor"],
    concepts=[
        C("cls", "The first parameter of a class method is the class itself (by convention named cls), just as self is the object for instance methods."),
        C("Working with class data", "Inside a class method, cls.count reads the shared class variable, no object needed. Call it as Student.get_count()."),
        C("Three kinds of methods", "Instance: operations on one object (self). Static: utilities that need neither. Class: class-level data or the class itself (cls)."),
    ],
    examples=[
        X("Counting and averaging students", STUDENT_CLS + r'''

    print(Student.get_count())

    student1 = Student("SpongeBob", 3.2)
    student2 = Student("Patrick", 2.0)
    student3 = Student("Sandy", 4.0)

    print(Student.get_count())
    print(Student.get_average_gpa())
''', "The class methods summarise all students through the class variables."),
    ],
    syntax=[
        S("@classmethod\ndef get_count(cls):", "Define a class method"),
        S("cls.count", "Read a class variable through cls"),
        S("Student.get_count()", "Call it on the class"),
        S("return cls(name, gpa)", "Create an object from a class method"),
    ],
    mistakes=[
        M("Forgetting @classmethod.", "Then Student.get_count() complains that cls is missing: TypeError."),
        M("Dividing without checking count.", "With no students, total_gpa / count raises ZeroDivisionError. Check `if cls.count == 0` first."),
        M("Updating the counter with self in __init__.", "self.count += 1 creates an instance variable (lesson 48). Use Student.count (or type(self).count)."),
    ],
    accuracy=[
        "The video's get_average_gpa returns the number 0 in one case and a string in the other. Returning the same type in every case is usually cleaner (e.g. always a string, or always a number).",
        "A common use of class methods is the alternative constructor: `@classmethod def from_string(cls, text): ... return cls(name, gpa)`. Using cls (not Student) means subclasses get objects of their own type.",
    ],
    guided=[
        G("Make total a class method so the program prints `2`.",
          'class Order:\n    count = 0\n\n    def __init__(self):\n        Order.count += 1\n\n    ___\n    def total(___):\n        return cls.count\n\n\nOrder()\nOrder()\nprint(Order.total())',
          'class Order:\n    count = 0\n\n    def __init__(self):\n        Order.count += 1\n\n    @classmethod\n    def total(cls):\n        return cls.count\n\n\nOrder()\nOrder()\nprint(Order.total())',
          "Use the class-method decorator, and name the first parameter for the class."),
    ],
    check=[
        Q("predict", "What is printed?", "Total # of students: 0", dedent(STUDENT_CLS) + "\nprint(Student.get_count())"),
        Q("predict", "What is printed?", "Average GPA: 3.07", dedent(STUDENT_CLS) + '\nStudent("SpongeBob", 3.2)\nStudent("Patrick", 2.0)\nStudent("Sandy", 4.0)\nprint(Student.get_average_gpa())'),
        Q("concept", "Which kind of method (instance, static, class) fits each: a student's info, validating a GPA value, the number of students?", "Student info: instance (needs self). Validating a value: static (needs nothing). Number of students: class method (needs class data via cls)."),
    ],
    takeaways=[
        "Class methods take cls and are marked @classmethod.",
        "Use them for class-level data such as counters and totals.",
        "Call them on the class: Student.get_count().",
        "Instance → object, static → utility, class → the class.",
    ],
    cards=[
        Card("concept", "What does cls refer to in a class method?", "The class itself (e.g. Student), so the method can read or change class variables via cls."),
        Card("syntax", "Declare a class method get_count that returns the class variable count.", "@classmethod\ndef get_count(cls):\n    return cls.count"),
        Card("predict", "What is printed?", "3", 'class Dog:\n    count = 0\n    def __init__(self):\n        Dog.count += 1\n    @classmethod\n    def total(cls):\n        return cls.count\n\nDog(); Dog(); Dog()\nprint(Dog.total())'),
        Card("debug", "Why does Student.get_average_gpa() crash with ZeroDivisionError?", "No students were created yet, so count is 0. Check `if cls.count == 0: return 0` before dividing.",
             '@classmethod\ndef get_average_gpa(cls):\n    return cls.total_gpa / cls.count'),
        Card("explain", "Why is a class method better than an instance method for get_count?", "The count belongs to the class, not to any student. A class method can be called before any student exists."),
        Card("apply", "You want Student.from_string(\"Sandy,4.0\") to create a student. Which method type and what does it return?", "A class method: split the text and return cls(name, float(gpa))."),
    ],
    exercises=[
        E("beginner", "Count the students",
          objective="Declare a class method.",
          prompt="""
              Fix get_count so `Student.get_count()` works. Expected output:

                  Total # of students: 0
                  Total # of students: 2
          """,
          example_in="(no input)", example_out="Total # of students: 0\nTotal # of students: 2",
          starter=r'''
              class Student:
                  count = 0

                  def __init__(self, name, gpa):
                      self.name = name
                      self.gpa = gpa
                      Student.count += 1

                  def get_count(cls):
                      return f"Total # of students: {cls.count}"


              print(Student.get_count())
              Student("SpongeBob", 3.2)
              Student("Patrick", 2.0)
              print(Student.get_count())
          ''',
          hints=["The method is missing its decorator.", "@classmethod"],
          tests=[T(expect=["Total # of students: 0", "Total # of students: 2"]),
                 T(check="isinstance(vars(Student)['get_count'], classmethod)")],
          solution=r'''
              class Student:
                  count = 0

                  def __init__(self, name, gpa):
                      self.name = name
                      self.gpa = gpa
                      Student.count += 1

                  @classmethod
                  def get_count(cls):
                      return f"Total # of students: {cls.count}"


              print(Student.get_count())
              Student("SpongeBob", 3.2)
              Student("Patrick", 2.0)
              print(Student.get_count())
          ''',
          explain="@classmethod makes Python pass the class as cls automatically, so the call needs no arguments."),
        E("intermediate", "Average GPA",
          objective="Accumulate a class total and average it safely.",
          prompt="""
              Add a class variable `total_gpa`, add each student's GPA to it in the constructor, and write the
              class method `get_average_gpa()` returning 0 when there are no students, otherwise
              `"Average GPA: 3.07"` (2 decimals).
          """,
          example_in="3.2, 2.0, 4.0", example_out="Average GPA: 3.07",
          starter=r'''
              class Student:
                  count = 0

                  def __init__(self, name, gpa):
                      self.name = name
                      self.gpa = gpa
                      Student.count += 1


              empty = Student.get_average_gpa()
              Student("SpongeBob", 3.2)
              Student("Patrick", 2.0)
              Student("Sandy", 4.0)
              average = Student.get_average_gpa()
          ''',
          hints=["total_gpa = 0 in the class body; Student.total_gpa += gpa in __init__.",
                 "if cls.count == 0: return 0",
                 'return f"Average GPA: {cls.total_gpa / cls.count:.2f}"'],
          tests=[T(check="empty == 0", name="no students → 0"),
                 T(check="average == 'Average GPA: 3.07'"),
                 T(check="abs(Student.total_gpa - 9.2) < 1e-9")],
          solution=STUDENT_CLS + r'''

    empty = Student.get_average_gpa()
    Student("SpongeBob", 3.2)
    Student("Patrick", 2.0)
    Student("Sandy", 4.0)
    average = Student.get_average_gpa()
''',
          explain="The constructor keeps two running class totals; the class method combines them. The zero check prevents ZeroDivisionError."),
        E("problem", "An alternative constructor",
          objective="Use cls to create objects from a class method.",
          prompt="""
              Add a class method `from_string(text)` that turns `"Sandy,4.0"` into a Student object
              (name `"Sandy"`, gpa `4.0` as a float) by calling `cls(...)`.
          """,
          example_in='Student.from_string("Sandy,4.0").gpa', example_out="4.0",
          starter=r'''
              class Student:
                  count = 0

                  def __init__(self, name, gpa):
                      self.name = name
                      self.gpa = gpa
                      Student.count += 1


              sandy = Student.from_string("Sandy,4.0")
          ''',
          hints=['name, gpa = text.split(",")', "return cls(name.strip(), float(gpa))"],
          tests=[T(check="isinstance(sandy, Student) and sandy.name == 'Sandy' and sandy.gpa == 4.0"),
                 T(check="Student.from_string('Patrick, 2.5').name == 'Patrick'", name="strips spaces"),
                 T(check="Student.count >= 1", name="goes through the normal constructor")],
          solution=r'''
              class Student:
                  count = 0

                  def __init__(self, name, gpa):
                      self.name = name
                      self.gpa = gpa
                      Student.count += 1

                  @classmethod
                  def from_string(cls, text):
                      name, gpa = text.split(",")
                      return cls(name.strip(), float(gpa))


              sandy = Student.from_string("Sandy,4.0")
          ''',
          explain="cls(...) calls the normal constructor, so counting still happens. This 'alternative constructor' pattern is the most common real-world use of class methods."),
        E("challenge", "All three method types",
          objective="Pick the right kind of method for each job.",
          prompt="""
              Write `Pizza(size)` with:
              - class variable `orders = 0`, incremented for every pizza created
              - instance method `price()`: small 8, medium 10, large 12
              - static method `is_valid_size(size)`: True for "small", "medium", "large"
              - class method `large()`: returns a new large Pizza
              - class method `total_orders()`: returns the number of orders
          """,
          example_in="Pizza.large().price()", example_out="12",
          starter="class Pizza:\n    pass\n",
          hints=["Use a dictionary for prices: {\"small\": 8, \"medium\": 10, \"large\": 12}[self.size].",
                 "large: return cls(\"large\")",
                 "Check the decorators: one @staticmethod, two @classmethod."],
          tests=[T(check="Pizza('small').price() == 8 and Pizza.large().price() == 12"),
                 T(check="Pizza.is_valid_size('medium') and not Pizza.is_valid_size('huge')"),
                 T(check="(lambda before: (Pizza('medium'), Pizza.large(), Pizza.total_orders() - before)[2])(Pizza.total_orders()) == 2", name="orders are counted"),
                 T(check="isinstance(vars(Pizza)['is_valid_size'], staticmethod) and isinstance(vars(Pizza)['large'], classmethod) and isinstance(vars(Pizza)['total_orders'], classmethod)", name="right decorators")],
          solution=r'''
              class Pizza:
                  orders = 0

                  def __init__(self, size):
                      self.size = size
                      Pizza.orders += 1

                  def price(self):
                      return {"small": 8, "medium": 10, "large": 12}[self.size]

                  @staticmethod
                  def is_valid_size(size):
                      return size in ["small", "medium", "large"]

                  @classmethod
                  def large(cls):
                      return cls("large")

                  @classmethod
                  def total_orders(cls):
                      return cls.orders
          ''',
          explain="price needs one pizza (instance); is_valid_size needs nothing (static); large and total_orders work with the class itself (class methods)."),
    ],
)

# ---------------------------------------------------------------- 060
BOOK = r'''
    class Book:
        def __init__(self, title, author, num_pages):
            self.title = title
            self.author = author
            self.num_pages = num_pages

        def __str__(self):
            return f"'{self.title}' by {self.author}"

        def __eq__(self, other):
            return self.title == other.title and self.author == other.author

        def __lt__(self, other):
            return self.num_pages < other.num_pages

        def __gt__(self, other):
            return self.num_pages > other.num_pages

        def __add__(self, other):
            return f"{self.num_pages + other.num_pages} pages"

        def __contains__(self, keyword):
            return keyword in self.title or keyword in self.author

        def __getitem__(self, key):
            if key == "title":
                return self.title
            elif key == "author":
                return self.author
            elif key == "num_pages":
                return self.num_pages
            else:
                return f"Key '{key}' was not found"
'''

lesson(
    60,
    summary="""
        Magic methods, also called dunder (double underscore) methods, are called automatically by Python's
        built-in operations, so you can define how your objects behave with them. __init__ is one. With a
        `Book(title, author, num_pages)` class (The Hobbit 310, Harry Potter and the Philosopher's Stone 223,
        The Lion, the Witch and the Wardrobe 172) the video adds: `__str__` so print shows "'The Hobbit' by
        J.R.R. Tolkien" instead of a memory address; `__eq__(self, other)` comparing title and author;
        `__lt__` and `__gt__` comparing page counts; `__add__` returning the total pages ("395 pages");
        `__contains__(self, keyword)` so `"Lion" in book3` searches the title and author; and
        `__getitem__(self, key)` so `book1["title"]` returns an attribute, or "Key 'audio' was not found".
        Without these methods the same operations give a TypeError or (for ==) compare identity.
    """,
    objectives=[
        "Explain what dunder methods are and when Python calls them",
        "Give objects a readable print form with __str__",
        "Define equality and ordering with __eq__, __lt__, __gt__",
        "Support +, in and [] with __add__, __contains__, __getitem__",
    ],
    why="""
        Magic methods make your classes feel like built-in types: they print nicely, compare with ==,
        sort with sorted(), and work with in and []. That makes code using them shorter and more natural.
    """,
    terms=["magic method", "dunder method", "__str__", "__eq__", "__lt__", "__add__", "__contains__", "__getitem__", "operator overloading"],
    concepts=[
        C("Automatic calls", "print(book) calls book.__str__(); book1 == book2 calls book1.__eq__(book2); book2 + book3 calls book2.__add__(book3)."),
        C("self and other", "Comparison and arithmetic dunders receive the second object as other: `return self.num_pages < other.num_pages`."),
        C("Default behaviour", "Without __str__ you see a memory address; without __eq__, == only checks if both are the same object; without __lt__ or __add__ you get TypeError."),
        C("in and []", "`keyword in book` calls __contains__(keyword). `book[\"title\"]` calls __getitem__(\"title\")."),
    ],
    examples=[
        X("A book that behaves like a built-in", BOOK + r'''

    book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
    book2 = Book("Harry Potter and The Philosopher's Stone", "J.K. Rowling", 223)
    book3 = Book("The Lion, the Witch and the Wardrobe", "C.S. Lewis", 172)

    print(book1)
    print(book1 == book2)
    print(book2 < book3)
    print(book2 > book3)
    print(book2 + book3)
    print("Lion" in book3)
    print("Rowling" in book2)
    print(book1["title"])
    print(book3["audio"])
''', "Each line triggers a different magic method."),
    ],
    syntax=[
        S("def __str__(self):", "What print() / str() show"),
        S("def __eq__(self, other):", "Behaviour of =="),
        S("def __lt__(self, other):", "Behaviour of < (sorted() uses it)"),
        S("def __add__(self, other):", "Behaviour of +"),
        S("def __contains__(self, item):", "Behaviour of in"),
        S("def __getitem__(self, key):", "Behaviour of obj[key]"),
    ],
    mistakes=[
        M("Printing inside __str__ instead of returning.", "__str__ must return a string; print(book) does the printing."),
        M("Misspelling the name (e.g. __str or _eq_).", "Python only calls the exact dunder names, with two underscores on each side."),
        M("Expecting == to compare contents by default.", "Without __eq__, two separate Book objects with the same data are not equal."),
    ],
    accuracy=[
        "Defining __eq__ makes instances unhashable unless you also define __hash__, so they can't go in sets or be dict keys. That's fine for this example.",
        "There's also __repr__ (the 'developer' representation shown in lists and the REPL). Lists of books use __repr__, not __str__.",
    ],
    guided=[
        G("Make print(point) show `(3, 4)`.",
          'class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def ___(self):\n        return f"({self.x}, {self.y})"\n\n\npoint = Point(3, 4)\nprint(point)',
          'class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def __str__(self):\n        return f"({self.x}, {self.y})"\n\n\npoint = Point(3, 4)\nprint(point)',
          "Which dunder method does print() call?"),
    ],
    check=[
        Q("predict", "What is printed?", "True", dedent(BOOK) + '\nprint(Book("The Hobbit", "Tolkien", 310) == Book("The Hobbit", "Tolkien", 290))'),
        Q("predict", "What is printed?", "395 pages", dedent(BOOK) + '\nprint(Book("A", "X", 223) + Book("B", "Y", 172))'),
        Q("debug", "This raises TypeError: '<' not supported between instances of 'Book' and 'Book'. Fix it.", "Define __lt__(self, other) in Book, e.g. return self.num_pages < other.num_pages.",
          'class Book:\n    def __init__(self, num_pages):\n        self.num_pages = num_pages\n\nprint(Book(1) < Book(2))'),
    ],
    takeaways=[
        "Dunder methods are called by Python's built-in operations.",
        "__str__ returns the text print() shows.",
        "__eq__, __lt__, __gt__ define comparisons; __add__ defines +.",
        "__contains__ powers `in`; __getitem__ powers obj[key].",
    ],
    cards=[
        Card("concept", "What is a magic (dunder) method?", "A method with double underscores on both sides (e.g. __str__) that Python calls automatically for built-in operations like print, ==, + or in."),
        Card("syntax", "Which method do you define so `a + b` works for your objects?", "def __add__(self, other):"),
        Card("predict", "What is printed?", "Hello, Ann", 'class Greeter:\n    def __init__(self, name):\n        self.name = name\n    def __str__(self):\n        return f"Hello, {self.name}"\n\nprint(Greeter("Ann"))'),
        Card("predict", "What is printed?", "False", 'class Box:\n    def __init__(self, size):\n        self.size = size\n\nprint(Box(1) == Box(1))'),
        Card("debug", "print(book) still shows a memory address. Why?", "The method is named __string__; Python only calls __str__.",
             'class Book:\n    def __string__(self):\n        return "A book"'),
        Card("apply", "You want `\"Lewis\" in book` to search the author. What do you write?", "def __contains__(self, keyword):\n    return keyword in self.author"),
    ],
    exercises=[
        E("beginner", "Readable books",
          objective="Define __str__.",
          prompt="""
              Make `print(book1)` show `'The Hobbit' by J.R.R. Tolkien` (the title in single quotes).
          """,
          example_in="(no input)", example_out="'The Hobbit' by J.R.R. Tolkien",
          starter=r'''
              class Book:
                  def __init__(self, title, author, num_pages):
                      self.title = title
                      self.author = author
                      self.num_pages = num_pages


              book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
              print(book1)
          ''',
          hints=["def __str__(self): must return a string.", "return f\"'{self.title}' by {self.author}\""],
          tests=[T(expect=["'The Hobbit' by J.R.R. Tolkien"], absent=["object at"]),
                 T(check="str(Book('Dune', 'Frank Herbert', 412)) == \"'Dune' by Frank Herbert\"")],
          solution=r'''
              class Book:
                  def __init__(self, title, author, num_pages):
                      self.title = title
                      self.author = author
                      self.num_pages = num_pages

                  def __str__(self):
                      return f"'{self.title}' by {self.author}"


              book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
              print(book1)
          ''',
          explain="print() calls str() on the object, which calls __str__. Return the text; don't print it."),
        E("intermediate", "Same book, different edition",
          objective="Define equality with __eq__.",
          prompt="""
              Two books are equal if their title **and** author match (page counts may differ between
              editions). Write `__eq__`.
          """,
          example_in='Book("The Hobbit", "Tolkien", 310) == Book("The Hobbit", "Tolkien", 290)', example_out="True",
          starter=r'''
              class Book:
                  def __init__(self, title, author, num_pages):
                      self.title = title
                      self.author = author
                      self.num_pages = num_pages
          ''',
          hints=["def __eq__(self, other):", "return self.title == other.title and self.author == other.author"],
          tests=[T(check="Book('The Hobbit', 'Tolkien', 310) == Book('The Hobbit', 'Tolkien', 290)"),
                 T(check="not (Book('The Hobbit', 'Tolkien', 310) == Book('The Hobbit', 'Someone', 310))", name="different author"),
                 T(check="Book('A', 'X', 1) != Book('B', 'X', 1)", name="different title")],
          solution=r'''
              class Book:
                  def __init__(self, title, author, num_pages):
                      self.title = title
                      self.author = author
                      self.num_pages = num_pages

                  def __eq__(self, other):
                      return self.title == other.title and self.author == other.author
          ''',
          explain="== calls __eq__, and Python derives != from it automatically. You decide which attributes define 'the same book'."),
        E("problem", "Compare and add",
          objective="Define ordering and addition.",
          prompt="""
              Add `__lt__` and `__gt__` (compare page counts) and `__add__` (return e.g. `"395 pages"`).
              Then `sorted(books)` will order books from fewest to most pages.
          """,
          example_in="book2 + book3", example_out="395 pages",
          starter=r'''
              class Book:
                  def __init__(self, title, author, num_pages):
                      self.title = title
                      self.author = author
                      self.num_pages = num_pages


              book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
              book2 = Book("Harry Potter", "J.K. Rowling", 223)
              book3 = Book("The Lion, the Witch and the Wardrobe", "C.S. Lewis", 172)
              books = [book1, book2, book3]
          ''',
          hints=["def __lt__(self, other): return self.num_pages < other.num_pages",
                 "__gt__ is the same with >.",
                 'def __add__(self, other): return f"{self.num_pages + other.num_pages} pages"'],
          tests=[T(check="book3 < book2 and not (book2 < book3) and book1 > book2"),
                 T(check="book2 + book3 == '395 pages'"),
                 T(check="[b.num_pages for b in sorted(books)] == [172, 223, 310]", name="sorted() uses __lt__")],
          solution=r'''
              class Book:
                  def __init__(self, title, author, num_pages):
                      self.title = title
                      self.author = author
                      self.num_pages = num_pages

                  def __lt__(self, other):
                      return self.num_pages < other.num_pages

                  def __gt__(self, other):
                      return self.num_pages > other.num_pages

                  def __add__(self, other):
                      return f"{self.num_pages + other.num_pages} pages"


              book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
              book2 = Book("Harry Potter", "J.K. Rowling", 223)
              book3 = Book("The Lion, the Witch and the Wardrobe", "C.S. Lewis", 172)
              books = [book1, book2, book3]
          ''',
          explain="Once < is defined, built-ins like sorted(), min() and max() work on books without any extra code."),
        E("challenge", "Search and look up",
          objective="Support `in` and `[]` on your own objects.",
          prompt="""
              Add:
              - `__contains__(keyword)`: True if the keyword is in the title or the author
              - `__getitem__(key)`: return the title, author or num_pages for those keys, otherwise
                `"Key 'audio' was not found"` (with the key)
              - `__len__()`: return the number of pages, so `len(book)` works
          """,
          example_in='"Lion" in book3; book1["author"]', example_out="True\nJ.R.R. Tolkien",
          starter=r'''
              class Book:
                  def __init__(self, title, author, num_pages):
                      self.title = title
                      self.author = author
                      self.num_pages = num_pages


              book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
              book3 = Book("The Lion, the Witch and the Wardrobe", "C.S. Lewis", 172)
          ''',
          hints=["__contains__(self, keyword): return keyword in self.title or keyword in self.author",
                 "__getitem__(self, key): if/elif on the key, else the 'not found' message.",
                 "__len__(self): return self.num_pages"],
          tests=[T(check="'Lion' in book3 and 'Lewis' in book3 and 'Lion' not in book1"),
                 T(check="book1['title'] == 'The Hobbit' and book1['author'] == 'J.R.R. Tolkien' and book3['num_pages'] == 172"),
                 T(check="book3['audio'] == \"Key 'audio' was not found\""),
                 T(check="len(book1) == 310")],
          solution=r'''
              class Book:
                  def __init__(self, title, author, num_pages):
                      self.title = title
                      self.author = author
                      self.num_pages = num_pages

                  def __contains__(self, keyword):
                      return keyword in self.title or keyword in self.author

                  def __getitem__(self, key):
                      if key == "title":
                          return self.title
                      elif key == "author":
                          return self.author
                      elif key == "num_pages":
                          return self.num_pages
                      else:
                          return f"Key '{key}' was not found"

                  def __len__(self):
                      return self.num_pages


              book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
              book3 = Book("The Lion, the Witch and the Wardrobe", "C.S. Lewis", 172)
          ''',
          explain="in, [] and len() are just calls to __contains__, __getitem__ and __len__. Define them and your objects support that syntax."),
    ],
)

# ---------------------------------------------------------------- 061
lesson(
    61,
    summary="""
        A decorator is a function that extends the behaviour of another function without modifying that base
        function; the base function is passed to the decorator as an argument. The video's base function
        get_ice_cream() prints "Here is your ice cream 🍨". The decorator `add_sprinkles(func)` defines an
        inner `wrapper()` that prints "You add sprinkles 🎊" and then calls func(), and returns wrapper.
        Writing `@add_sprinkles` above the base function applies it. The wrapper is needed so the code only
        runs when the ice cream is actually requested, not at the moment the decorator is applied. A second
        decorator `@add_fudge` stacks on top. When get_ice_cream gains a flavor parameter, the wrappers must
        accept `*args, **kwargs` and pass them on, giving "Here is your vanilla ice cream".
    """,
    objectives=[
        "Explain what a decorator does and why the base function stays unchanged",
        "Write a decorator with an inner wrapper function that it returns",
        "Apply one or more decorators with the @ syntax",
        "Forward arguments through the wrapper with *args and **kwargs",
    ],
    why="""
        Decorators add behaviour like logging, timing, access checks or caching to many functions without
        editing each of them. You've already used them (@staticmethod, @classmethod, @abstractmethod); now
        you can write your own.
    """,
    terms=["decorator", "base function", "wrapper", "@ syntax", "*args", "**kwargs", "higher-order function"],
    concepts=[
        C("Functions are objects", "A function can be passed as an argument and returned from another function. Decorators rely on both."),
        C("The pattern", "def deco(func):\n    def wrapper(*args, **kwargs):\n        ...extra...\n        func(*args, **kwargs)\n    return wrapper"),
        C("@deco", "Writing @add_sprinkles above def get_ice_cream means get_ice_cream = add_sprinkles(get_ice_cream). From then on, calling get_ice_cream runs the wrapper."),
        C("Why the wrapper", "Without it, the decorator would run its code once, at decoration time. The wrapper delays everything until the decorated function is called."),
        C("Stacking", "@add_sprinkles above @add_fudge: sprinkles' wrapper runs first, then fudge's, then the base function."),
    ],
    examples=[
        X("Sprinkles and fudge", r'''
            def add_sprinkles(func):
                def wrapper(*args, **kwargs):
                    print("*You add sprinkles 🎊*")
                    func(*args, **kwargs)
                return wrapper


            def add_fudge(func):
                def wrapper(*args, **kwargs):
                    print("*You add fudge 🍫*")
                    func(*args, **kwargs)
                return wrapper


            @add_sprinkles
            @add_fudge
            def get_ice_cream(flavor):
                print(f"Here is your {flavor} ice cream 🍨")


            get_ice_cream("vanilla")
        ''', "The base function never mentions sprinkles or fudge; the decorators add them."),
    ],
    syntax=[
        S("def deco(func):\n    def wrapper(*args, **kwargs):\n        func(*args, **kwargs)\n    return wrapper", "Decorator skeleton"),
        S("@deco\ndef f(): ...", "Apply a decorator"),
        S("@a\n@b\ndef f(): ...", "Stack decorators (a runs first)"),
        S("return func(*args, **kwargs)", "Pass the base function's return value on"),
    ],
    mistakes=[
        M("Returning wrapper() instead of wrapper.", "wrapper() calls it immediately and returns its result. Return the function itself: return wrapper."),
        M("A wrapper without parameters.", "If the base function takes arguments, wrapper() gives TypeError. Use wrapper(*args, **kwargs) and pass them to func."),
        M("Not returning the base function's result.", "If the base function returns a value, write `return func(*args, **kwargs)` in the wrapper or the value is lost (you get None)."),
    ],
    accuracy=[
        "The video's base functions only print, so its wrappers don't return anything. For functions that return values, the wrapper must return func(*args, **kwargs).",
        "functools.wraps(func) (applied to the wrapper) keeps the original function's name and docstring. Professional decorators usually use it.",
    ],
    guided=[
        G("Apply the decorator so the program prints `Before` then `Hello`.",
          'def announce(func):\n    def wrapper():\n        print("Before")\n        func()\n    return ___\n\n\n___\ndef hello():\n    print("Hello")\n\n\nhello()',
          'def announce(func):\n    def wrapper():\n        print("Before")\n        func()\n    return wrapper\n\n\n@announce\ndef hello():\n    print("Hello")\n\n\nhello()',
          "Return the inner function, and put @ plus the decorator name above the base function."),
    ],
    check=[
        Q("predict", "What is printed?", "A\nB\nbase",
          'def a(func):\n    def wrapper():\n        print("A")\n        func()\n    return wrapper\n\ndef b(func):\n    def wrapper():\n        print("B")\n        func()\n    return wrapper\n\n@a\n@b\ndef base():\n    print("base")\n\nbase()'),
        Q("predict", "What is printed?", "None",
          'def deco(func):\n    def wrapper(*args, **kwargs):\n        func(*args, **kwargs)\n    return wrapper\n\n@deco\ndef add(x, y):\n    return x + y\n\nprint(add(2, 3))'),
        Q("concept", "Why does a decorator define an inner wrapper function instead of running its code directly?", "So the extra behaviour runs each time the decorated function is called, not once when the decorator is applied."),
    ],
    takeaways=[
        "A decorator takes a function and returns a new (wrapper) function.",
        "@deco above def applies it without changing the base function.",
        "Wrappers use *args, **kwargs to accept any arguments.",
        "Return func(...)'s result if the base function returns something.",
    ],
    cards=[
        Card("concept", "What is a decorator?", "A function that takes another function and returns a wrapper that extends its behaviour, without modifying the original."),
        Card("syntax", "Write the skeleton of a decorator named log.", "def log(func):\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs)\n    return wrapper"),
        Card("predict", "What is printed?", "*\nhi", 'def star(func):\n    def wrapper():\n        print("*")\n        func()\n    return wrapper\n\n@star\ndef greet():\n    print("hi")\n\ngreet()'),
        Card("debug", "Why does get_ice_cream(\"vanilla\") raise TypeError: wrapper() takes 0 positional arguments?", "The wrapper doesn't accept arguments. Use def wrapper(*args, **kwargs) and call func(*args, **kwargs).",
             'def add_sprinkles(func):\n    def wrapper():\n        func()\n    return wrapper'),
        Card("explain", "What does @add_sprinkles above a function do, written without @?", "get_ice_cream = add_sprinkles(get_ice_cream): the name now refers to the wrapper."),
        Card("apply", "You want to print 'Done!' after several different functions run. How?", "Write a decorator whose wrapper calls func(*args, **kwargs), prints 'Done!', and returns the result; apply it with @ to each function."),
    ],
    exercises=[
        E("beginner", "Add sprinkles",
          objective="Apply a decorator.",
          prompt="""
              Apply `add_sprinkles` to `get_ice_cream` (without changing either function body) so calling
              it prints:

                  You add sprinkles 🎊
                  Here is your ice cream 🍨
          """,
          example_in="(no input)", example_out="You add sprinkles 🎊\nHere is your ice cream 🍨",
          starter=r'''
              def add_sprinkles(func):
                  def wrapper():
                      print("You add sprinkles 🎊")
                      func()
                  return wrapper


              def get_ice_cream():
                  print("Here is your ice cream 🍨")


              get_ice_cream()
          ''',
          hints=["Use the @ syntax on the line above def get_ice_cream.", "@add_sprinkles"],
          tests=[T(expect=["You add sprinkles 🎊", "Here is your ice cream 🍨"])],
          solution=r'''
              def add_sprinkles(func):
                  def wrapper():
                      print("You add sprinkles 🎊")
                      func()
                  return wrapper


              @add_sprinkles
              def get_ice_cream():
                  print("Here is your ice cream 🍨")


              get_ice_cream()
          ''',
          explain="@add_sprinkles replaces get_ice_cream with the wrapper, which adds its line and then calls the original."),
        E("intermediate", "Pick a flavor",
          objective="Forward arguments through stacked wrappers.",
          prompt="""
              get_ice_cream now takes a flavor, and the program crashes. Fix **both** decorators so it prints:

                  You add sprinkles 🎊
                  You add fudge 🍫
                  Here is your vanilla ice cream 🍨
          """,
          example_in='get_ice_cream("vanilla")', example_out="You add sprinkles 🎊\nYou add fudge 🍫\nHere is your vanilla ice cream 🍨",
          starter=r'''
              def add_sprinkles(func):
                  def wrapper():
                      print("You add sprinkles 🎊")
                      func()
                  return wrapper


              def add_fudge(func):
                  def wrapper():
                      print("You add fudge 🍫")
                      func()
                  return wrapper


              @add_sprinkles
              @add_fudge
              def get_ice_cream(flavor):
                  print(f"Here is your {flavor} ice cream 🍨")


              get_ice_cream("vanilla")
          ''',
          hints=["Both wrappers must accept any arguments.", "def wrapper(*args, **kwargs): ... func(*args, **kwargs)"],
          tests=[T(expect=["You add sprinkles 🎊", "You add fudge 🍫", "Here is your vanilla ice cream 🍨"])],
          solution=r'''
              def add_sprinkles(func):
                  def wrapper(*args, **kwargs):
                      print("You add sprinkles 🎊")
                      func(*args, **kwargs)
                  return wrapper


              def add_fudge(func):
                  def wrapper(*args, **kwargs):
                      print("You add fudge 🍫")
                      func(*args, **kwargs)
                  return wrapper


              @add_sprinkles
              @add_fudge
              def get_ice_cream(flavor):
                  print(f"Here is your {flavor} ice cream 🍨")


              get_ice_cream("vanilla")
          ''',
          explain="The outer wrapper receives \"vanilla\" and passes it to the inner wrapper, which passes it to the base function. *args/**kwargs make the decorators work for any signature."),
        E("problem", "Shout it",
          objective="Write a decorator that changes a return value.",
          prompt="""
              Write a decorator `shout` that makes the decorated function's **returned** string uppercase.
              Apply it to `greet(name)`, which returns `"hello " + name`.
          """,
          example_in='greet("bob")', example_out="HELLO BOB",
          starter=r'''
              def shout(func):
                  def wrapper(*args, **kwargs):
                      func(*args, **kwargs)
                  return wrapper


              @shout
              def greet(name):
                  return "hello " + name
          ''',
          hints=["The wrapper currently throws the result away.", "result = func(*args, **kwargs)", "return result.upper()"],
          tests=[T(check="greet('bob') == 'HELLO BOB'"),
                 T(check="greet(name='ann') == 'HELLO ANN'", name="keyword arguments")],
          solution=r'''
              def shout(func):
                  def wrapper(*args, **kwargs):
                      result = func(*args, **kwargs)
                      return result.upper()
                  return wrapper


              @shout
              def greet(name):
                  return "hello " + name
          ''',
          explain="A wrapper can post-process what the base function returns. It must return something, otherwise the caller gets None."),
        E("challenge", "Count the calls",
          objective="Keep state in a decorator.",
          prompt="""
              Write a decorator `count_calls` that:
              - lets the function work normally (same arguments, same return value)
              - stores how many times it has been called in an attribute `calls` on the decorated function,
                starting at 0
          """,
          example_in="add(1, 2); add(3, 4); add.calls", example_out="2",
          starter=r'''
              def count_calls(func):
                  def wrapper(*args, **kwargs):
                      return func(*args, **kwargs)
                  return wrapper


              @count_calls
              def add(x, y):
                  return x + y


              @count_calls
              def say(text):
                  return text
          ''',
          hints=["Functions are objects, so you can give them attributes: wrapper.calls = 0 (before returning wrapper).",
                 "Inside the wrapper: wrapper.calls += 1, then return func(*args, **kwargs)."],
          tests=[T(check="add.calls == 0", name="starts at 0"),
                 T(check="(add(1, 2), add(3, 4), add(x=5, y=6)) == (3, 7, 11) and add.calls == 3"),
                 T(check="(say('hi'), say.calls)[1] == 1", name="each function counts separately")],
          solution=r'''
              def count_calls(func):
                  def wrapper(*args, **kwargs):
                      wrapper.calls += 1
                      return func(*args, **kwargs)
                  wrapper.calls = 0
                  return wrapper


              @count_calls
              def add(x, y):
                  return x + y


              @count_calls
              def say(text):
                  return text
          ''',
          explain="Each decoration creates a new wrapper function, and each wrapper carries its own calls attribute, so add and say count independently."),
    ],
)

# ---------------------------------------------------------------- 062
RECTANGLE = r'''
    class Rectangle:
        def __init__(self, width, height):
            self._width = width
            self._height = height

        @property
        def width(self):
            return f"{self._width:.1f}cm"

        @property
        def height(self):
            return f"{self._height:.1f}cm"

        @width.setter
        def width(self, new_width):
            if new_width > 0:
                self._width = new_width
            else:
                print("Width must be greater than zero")

        @height.setter
        def height(self, new_height):
            if new_height > 0:
                self._height = new_height
            else:
                print("Height must be greater than zero")

        @width.deleter
        def width(self):
            del self._width
            print("Width has been deleted")

        @height.deleter
        def height(self):
            del self._height
            print("Height has been deleted")
'''

lesson(
    62,
    summary="""
        The @property decorator defines a method that's accessed like an attribute, which lets you add extra
        logic when an attribute is read, written or deleted: a getter to read, a setter to write and a deleter
        to delete. The video's Rectangle stores `_width` and `_height`; the leading underscore marks them as
        protected/internal. `@property def width(self)` returns the value formatted with one decimal plus "cm",
        so `rectangle.width` gives "3.0cm". `@width.setter def width(self, new_width)` only accepts values greater
        than zero and otherwise prints "Width must be greater than zero" (the same for height). `@width.deleter`
        runs on `del rectangle.width`, deletes `_width` and prints "Width has been deleted".
    """,
    objectives=[
        "Store internal data in underscore attributes",
        "Write a getter with @property that formats or computes a value",
        "Write a setter with @name.setter that validates new values",
        "Write a deleter and use the del keyword",
    ],
    why="""
        Properties let a class keep control of its data while users still write simple code like
        `rect.width = 5`. You can add validation or formatting later without changing every place that
        uses the attribute.
    """,
    terms=["@property", "getter", "setter", "deleter", "protected attribute", "underscore convention", "del"],
    concepts=[
        C("_width", "A leading underscore means 'internal, don't touch from outside'. Python doesn't enforce it, but editors warn about it."),
        C("Getter", "@property above def width(self) makes rectangle.width call the method (no parentheses) and return its result."),
        C("Setter", "@width.setter above def width(self, new_width) runs on rectangle.width = 5. Validate, then store in self._width."),
        C("Deleter", "@width.deleter runs on del rectangle.width."),
        C("Naming", "The getter, setter and deleter all share the property's name (width); the stored value uses a different one (_width), otherwise the property would call itself forever."),
    ],
    examples=[
        X("A rectangle with validated sides", RECTANGLE + r'''

    rectangle = Rectangle(3, 4)

    rectangle.width = 0
    rectangle.height = -1
    rectangle.width = 5
    rectangle.height = 6

    print(rectangle.width)
    print(rectangle.height)

    del rectangle.width
    del rectangle.height
''', "Invalid values are rejected with a message; valid ones are stored and read back formatted."),
    ],
    syntax=[
        S("@property\ndef width(self):\n    return self._width", "Getter"),
        S("@width.setter\ndef width(self, new_width):", "Setter (runs on obj.width = ...)"),
        S("@width.deleter\ndef width(self):", "Deleter (runs on del obj.width)"),
        S("del obj.width", "Delete an attribute"),
    ],
    mistakes=[
        M("Storing the value in self.width inside the property.", "That calls the setter again and again (RecursionError). Store it in self._width."),
        M("Calling the getter with parentheses: rectangle.width().", "A property is accessed like an attribute; width() tries to call the returned string."),
        M("Defining the setter before the @property getter.", "@width.setter needs the width property to exist already, so the getter comes first."),
    ],
    accuracy=[
        "The video's constructor assigns self._width directly, so Rectangle(0, 4) skips validation. Assigning self.width = width in __init__ would send it through the setter.",
        "A property with a getter but no setter is read-only: assigning to it raises AttributeError.",
    ],
    guided=[
        G("Make `circle.radius` print `5.0 cm`.",
          'class Circle:\n    def __init__(self, radius):\n        self._radius = radius\n\n    ___\n    def radius(self):\n        return f"{self.___:.1f} cm"\n\n\ncircle = Circle(5)\nprint(circle.radius)',
          'class Circle:\n    def __init__(self, radius):\n        self._radius = radius\n\n    @property\n    def radius(self):\n        return f"{self._radius:.1f} cm"\n\n\ncircle = Circle(5)\nprint(circle.radius)',
          "A getter is decorated with @property and reads the internal underscore attribute."),
    ],
    check=[
        Q("predict", "What is printed?", "Width must be greater than zero\n3.0cm", dedent(RECTANGLE) + "\nr = Rectangle(3, 4)\nr.width = -2\nprint(r.width)"),
        Q("predict", "What is printed?", "7", dedent(RECTANGLE) + "\nr = Rectangle(3, 4)\nr.width = 7\nprint(r._width)"),
        Q("debug", "Setting width causes RecursionError. Why?", "The setter assigns to self.width, which calls the setter again forever. Store the value in self._width.",
          '@width.setter\ndef width(self, new_width):\n    self.width = new_width'),
    ],
    takeaways=[
        "@property turns a method into an attribute-style getter.",
        "@name.setter validates writes; @name.deleter handles del.",
        "Keep the real value in an underscore attribute.",
        "Users write obj.width = 5; the class keeps control.",
    ],
    cards=[
        Card("concept", "What does @property let you do?", "Access a method like an attribute, so you can add logic when the attribute is read (getter), written (setter) or deleted (deleter)."),
        Card("syntax", "Declare the setter for a property named height.", "@height.setter\ndef height(self, new_height):"),
        Card("predict", "What is printed?", "4.0cm", dedent(RECTANGLE) + "\nprint(Rectangle(3, 4).height)"),
        Card("debug", "Why does rectangle.width() raise TypeError: 'str' object is not callable?", "width is a property; reading rectangle.width already returns the string. Remove the parentheses."),
        Card("explain", "Why store the value in self._width instead of self.width?", "self.width is the property itself; assigning to it would call the setter again (infinite recursion). The underscore name holds the raw data."),
        Card("apply", "A Person's age must never be negative. How do you enforce it while still allowing person.age = 30?", "Store self._age; add @property age (return it) and @age.setter that only assigns when the value is >= 0."),
    ],
    exercises=[
        E("beginner", "A formatted getter",
          objective="Write a @property getter.",
          prompt="""
              Rename the stored attribute to `_width` and add a `width` property that returns it with one
              decimal and `cm`: `Rectangle(3, 4).width` → `"3.0cm"`.
          """,
          example_in="print(rectangle.width)", example_out="3.0cm",
          starter=r'''
              class Rectangle:
                  def __init__(self, width, height):
                      self.width = width
                      self.height = height


              rectangle = Rectangle(3, 4)
              print(rectangle.width)
          ''',
          hints=["In __init__: self._width = width.", '@property\ndef width(self):\n    return f"{self._width:.1f}cm"'],
          tests=[T(expect=["3.0cm"]),
                 T(check="rectangle._width == 3", name="raw value stored in _width")],
          solution=r'''
              class Rectangle:
                  def __init__(self, width, height):
                      self._width = width
                      self.height = height

                  @property
                  def width(self):
                      return f"{self._width:.1f}cm"


              rectangle = Rectangle(3, 4)
              print(rectangle.width)
          ''',
          explain="Reading rectangle.width now runs the getter, which formats the raw number kept in _width."),
        E("intermediate", "Validate the width",
          objective="Write a setter that rejects bad values.",
          prompt="""
              Add a setter for width: values greater than 0 are stored, anything else prints
              `Width must be greater than zero` and leaves the width unchanged.
          """,
          example_in="rectangle.width = 0", example_out="Width must be greater than zero",
          starter=r'''
              class Rectangle:
                  def __init__(self, width, height):
                      self._width = width
                      self._height = height

                  @property
                  def width(self):
                      return f"{self._width:.1f}cm"


              rectangle = Rectangle(3, 4)
              rectangle.width = 0
              rectangle.width = 5
              print(rectangle.width)
          ''',
          hints=["@width.setter\ndef width(self, new_width):", "if new_width > 0: self._width = new_width, else print the message."],
          tests=[T(expect=["Width must be greater than zero", "5.0cm"]),
                 T(check="(lambda r: (setattr(r, 'width', -3), r._width)[1])(Rectangle(2, 2)) == 2", name="invalid value doesn't change it")],
          solution=r'''
              class Rectangle:
                  def __init__(self, width, height):
                      self._width = width
                      self._height = height

                  @property
                  def width(self):
                      return f"{self._width:.1f}cm"

                  @width.setter
                  def width(self, new_width):
                      if new_width > 0:
                          self._width = new_width
                      else:
                          print("Width must be greater than zero")


              rectangle = Rectangle(3, 4)
              rectangle.width = 0
              rectangle.width = 5
              print(rectangle.width)
          ''',
          explain="Assignment to the property runs the setter, which decides whether to store the value. The rest of the program still just writes rectangle.width = 5."),
        E("problem", "Temperature with a computed property",
          objective="Combine a validated property with a read-only computed one.",
          prompt="""
              Write `Temperature(celsius)` with:
              - a `celsius` property (getter returns the number) whose setter rejects values below
                -273.15 by printing `Below absolute zero` and keeping the old value
              - a read-only `fahrenheit` property: celsius × 9/5 + 32
          """,
          example_in="t = Temperature(100); t.fahrenheit", example_out="212.0",
          starter="class Temperature:\n    def __init__(self, celsius):\n        self._celsius = celsius\n",
          hints=["@property def celsius(self): return self._celsius",
                 "@celsius.setter: if new_celsius < -273.15, print the message; else store it.",
                 "@property def fahrenheit(self): return self._celsius * 9 / 5 + 32 (no setter)"],
          tests=[T(check="Temperature(100).fahrenheit == 212.0 and Temperature(100).celsius == 100"),
                 T(check="(lambda t: (setattr(t, 'celsius', 30), t.fahrenheit)[1])(Temperature(0)) == 86.0", name="setter updates fahrenheit too"),
                 T(check="(lambda t: (setattr(t, 'celsius', -300), t.celsius)[1])(Temperature(20)) == 20", name="rejects below absolute zero"),
                 T(check="raises(AttributeError, setattr, Temperature(0), 'fahrenheit', 50)", name="fahrenheit is read-only")],
          solution=r'''
              class Temperature:
                  def __init__(self, celsius):
                      self._celsius = celsius

                  @property
                  def celsius(self):
                      return self._celsius

                  @celsius.setter
                  def celsius(self, new_celsius):
                      if new_celsius < -273.15:
                          print("Below absolute zero")
                      else:
                          self._celsius = new_celsius

                  @property
                  def fahrenheit(self):
                      return self._celsius * 9 / 5 + 32
          ''',
          explain="fahrenheit isn't stored at all; it's computed from _celsius whenever it's read, so the two can never disagree. With no setter, assigning to it raises AttributeError."),
        E("challenge", "A protected balance",
          objective="Design a class whose data can only change through rules.",
          prompt="""
              Write `Account(owner)`:
              - `balance` is a **read-only** property (starts at 0); it changes only via `deposit(amount)`,
                which ignores amounts of 0 or less
              - `owner` is a property whose setter strips spaces and ignores empty names
                (prints `Owner can't be empty`)
              - deleting owner (`del account.owner`) prints `Owner removed` and sets it to `None`
          """,
          example_in="a = Account(' Ann '); a.deposit(50); a.owner, a.balance", example_out="('Ann', 50)",
          starter="class Account:\n    def __init__(self, owner):\n        self.owner = owner\n        self.balance = 0\n",
          hints=["Store _balance and _owner. Make the constructor assign self.owner = owner so it goes through the setter.",
                 "balance: only a @property getter, no setter.",
                 "@owner.deleter: print the message and set self._owner = None."],
          tests=[T(check="(lambda a: (a.deposit(50), a.deposit(-5), a.balance)[2])(Account('Ann')) == 50"),
                 T(check="raises(AttributeError, setattr, Account('Ann'), 'balance', 1000)", name="balance is read-only"),
                 T(check="Account('  Ann ').owner == 'Ann'", name="owner is stripped"),
                 T(check="(lambda a: (setattr(a, 'owner', '   '), a.owner)[1])(Account('Ann')) == 'Ann'", name="empty names ignored"),
                 T(check="(lambda a: (delattr(a, 'owner'), a.owner)[1])(Account('Ann')) is None", name="deleter")],
          solution=r'''
              class Account:
                  def __init__(self, owner):
                      self._owner = None
                      self.owner = owner
                      self._balance = 0

                  @property
                  def balance(self):
                      return self._balance

                  def deposit(self, amount):
                      if amount > 0:
                          self._balance += amount

                  @property
                  def owner(self):
                      return self._owner

                  @owner.setter
                  def owner(self, new_owner):
                      new_owner = new_owner.strip()
                      if new_owner:
                          self._owner = new_owner
                      else:
                          print("Owner can't be empty")

                  @owner.deleter
                  def owner(self):
                      print("Owner removed")
                      self._owner = None
          ''',
          explain="Without a setter, nobody can write account.balance = 1000. The only way in is deposit(), which enforces the rule. Routing the constructor through the owner setter means the stripping rule applies from the start."),
    ],
)
