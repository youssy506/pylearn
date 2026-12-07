from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 052
SHAPES_SUPER = r'''
    class Shape:
        def __init__(self, color, is_filled):
            self.color = color
            self.is_filled = is_filled

        def describe(self):
            print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")


    class Circle(Shape):
        def __init__(self, color, is_filled, radius):
            super().__init__(color, is_filled)
            self.radius = radius

        def describe(self):
            super().describe()
            print(f"It is a circle with an area of {3.14 * self.radius * self.radius}cm²")


    class Square(Shape):
        def __init__(self, color, is_filled, width):
            super().__init__(color, is_filled)
            self.width = width

        def describe(self):
            super().describe()
            print(f"It is a square with an area of {self.width * self.width}cm²")


    class Triangle(Shape):
        def __init__(self, color, is_filled, width, height):
            super().__init__(color, is_filled)
            self.width = width
            self.height = height

        def describe(self):
            super().describe()
            print(f"It is a triangle with an area of {self.width * self.height / 2}cm²")


    circle = Circle(color="red", is_filled=True, radius=5)
    square = Square(color="blue", is_filled=False, width=6)
    triangle = Triangle(color="yellow", is_filled=True, width=7, height=8)

    print(f"{circle.radius}cm")
    circle.describe()
    square.describe()
    triangle.describe()
'''

lesson(
    52,
    summary="""
        super() is a function used in a child class (the subclass) to call methods of its parent (the
        superclass). It lets you extend the functionality of inherited methods. The video starts with Circle,
        Square and Triangle classes that each repeat the color and filled attributes in their constructors,
        and shows how renaming filled to is_filled means hunting through every copy. The shared attributes
        move into a parent `Shape(color, is_filled)`, and each child's constructor calls
        `super().__init__(color, is_filled)` before setting its own radius, width or height. The objects are
        created with keyword arguments. Shape gets a describe() method that uses a conditional expression
        ('filled' if self.is_filled else 'not filled'). When a child defines its own describe(), that version
        is used instead (**method overriding**). Calling `super().describe()` inside the child's version runs
        the parent's describe too, so the area line and the color line both appear: 78.5, 36 and 28.0 cm².
    """,
    objectives=[
        "Call the parent's constructor with super().__init__(...) instead of repeating attribute code",
        "Override a parent method by defining one with the same name in the child",
        "Extend an overridden method by calling super().method() inside it",
        "Decide where to put shared attributes and where to put specific ones",
    ],
    why="""
        Most real class hierarchies need children that start like their parent and then add something.
        super() is the standard way to reuse the parent's setup and behaviour instead of copying it, so a
        fix in the parent reaches every child.
    """,
    terms=["super()", "superclass", "subclass", "method overriding", "extending a method", "keyword arguments", "conditional expression"],
    concepts=[
        C("super().__init__(...)", "Inside a child's constructor, runs the parent's constructor with the arguments you pass. The parent sets the shared attributes, and the child adds its own afterwards."),
        C("Method overriding", "If a child defines a method with the same name as the parent, the child's version is used for child objects."),
        C("Extending with super()", "Inside the child's method, `super().describe()` still calls the parent's version, so you can add to it instead of replacing it. You choose the order."),
        C("Think 'parent'", "Read `super()` as 'my parent class': `super().__init__(color, is_filled)` ≈ `Shape.__init__(self, color, is_filled)`."),
    ],
    examples=[
        X("Shapes that share color and is_filled", SHAPES_SUPER,
          "Each child's describe() first runs the parent's version (color and fill), then adds its own area line."),
        X("Override vs. extend", r'''
            class Parent:
                def greet(self):
                    print("Hello from Parent")


            class Replacer(Parent):
                def greet(self):
                    print("Hello from Replacer")


            class Extender(Parent):
                def greet(self):
                    print("Hello from Extender")
                    super().greet()


            Replacer().greet()
            print("---")
            Extender().greet()
        ''', "Replacer overrides greet completely. Extender overrides it but also calls the parent's version."),
    ],
    syntax=[
        S("super().__init__(color, is_filled)", "Run the parent's constructor"),
        S("def describe(self):  # same name as parent", "Override a method"),
        S("super().describe()", "Call the parent's version inside the override"),
        S('Circle(color="red", is_filled=True, radius=5)', "Keyword arguments for clarity"),
        S("'filled' if self.is_filled else 'not filled'", "Conditional expression"),
    ],
    mistakes=[
        M("Writing a child __init__ without calling super().__init__.", "The child's constructor replaces the parent's, so color and is_filled are never set → AttributeError later.",
          "class Circle(Shape):\n    def __init__(self, color, is_filled, radius):\n        self.radius = radius"),
        M("Passing self to super().__init__.", "super() already binds self. Write `super().__init__(color, is_filled)`, not `super().__init__(self, color, is_filled)`."),
        M("Forgetting the parentheses: super.__init__(...).", "super is a function: `super().__init__(...)`."),
        M("Overriding when you meant to extend.", "If you still want the parent's behaviour, call super().method() inside your version."),
    ],
    accuracy=[
        "3.14 is a rough value of π. The math module's math.pi (3.141592653589793) gives more accurate areas.",
        "super() follows the MRO from the previous lesson, so with multiple inheritance it calls the *next* class in that order, which isn't always the class you see in the inheritance list.",
    ],
    guided=[
        G("Use super() so the Dog gets its name from Animal. Expected output: `Rex the Labrador`.",
          'class Animal:\n    def __init__(self, name):\n        self.name = name\n\n\nclass Dog(Animal):\n    def __init__(self, name, breed):\n        ___().__init__(___)\n        self.breed = breed\n\n\ndog = Dog("Rex", "Labrador")\nprint(f"{dog.name} the {dog.breed}")',
          'class Animal:\n    def __init__(self, name):\n        self.name = name\n\n\nclass Dog(Animal):\n    def __init__(self, name, breed):\n        super().__init__(name)\n        self.breed = breed\n\n\ndog = Dog("Rex", "Labrador")\nprint(f"{dog.name} the {dog.breed}")',
          "Call the parent's constructor and pass only what the parent needs."),
    ],
    check=[
        Q("predict", "What is printed?", "B\nA",
          'class A:\n    def hello(self):\n        print("A")\n\nclass B(A):\n    def hello(self):\n        print("B")\n        super().hello()\n\nB().hello()'),
        Q("predict", "What is printed?", "It is blue and not filled",
          "class Shape:\n    def __init__(self, color, is_filled):\n        self.color = color\n        self.is_filled = is_filled\n\n    def describe(self):\n        print(f\"It is {self.color} and {'filled' if self.is_filled else 'not filled'}\")\n\nclass Square(Shape):\n    def __init__(self, color, is_filled, width):\n        super().__init__(color, is_filled)\n        self.width = width\n\nSquare(\"blue\", False, 6).describe()"),
        Q("debug", "This raises AttributeError: 'Circle' object has no attribute 'color'. Fix it.",
          "Circle's constructor never runs Shape's. Add `super().__init__(color, is_filled)` as its first line.",
          "class Circle(Shape):\n    def __init__(self, color, is_filled, radius):\n        self.radius = radius\n\nprint(Circle(\"red\", True, 5).color)"),
    ],
    takeaways=[
        "super() = the parent class, from inside a child.",
        "super().__init__(...) reuses the parent's setup; then add the child's own attributes.",
        "Same method name in the child = override.",
        "Override + super().method() = extend.",
    ],
    cards=[
        Card("syntax", "Inside Circle.__init__(self, color, is_filled, radius), call the parent constructor.", "super().__init__(color, is_filled)"),
        Card("predict", "What is printed?", "child", 'class P:\n    def who(self):\n        print("parent")\n\nclass C(P):\n    def who(self):\n        print("child")\n\nC().who()'),
        Card("predict", "What is printed?", "parent\nchild", 'class P:\n    def who(self):\n        print("parent")\n\nclass C(P):\n    def who(self):\n        super().who()\n        print("child")\n\nC().who()'),
        Card("concept", "What is method overriding?", "A child defines a method with the same name as one in its parent; for child objects, the child's version runs instead."),
        Card("debug", "Why does `Dog(\"Rex\", \"Lab\").name` raise AttributeError?", "Dog's __init__ replaces Animal's and never calls super().__init__(name), so name is never set.",
             'class Dog(Animal):\n    def __init__(self, name, breed):\n        self.breed = breed'),
        Card("explain", "Why move color and is_filled into Shape?", "All shapes have them. Defined once in the parent, they're set by super().__init__ and any change (like renaming filled to is_filled) happens in one place."),
    ],
    exercises=[
        E("beginner", "Call the parent constructor",
          objective="Use super().__init__ to set shared attributes.",
          prompt="""
              Circle and Square should get `color` and `is_filled` from Shape's constructor. Fix their
              constructors with super() so the program prints `red True 5` and `blue False 6`.
          """,
          example_in="(no input)", example_out="red True 5\nblue False 6",
          starter=r'''
              class Shape:
                  def __init__(self, color, is_filled):
                      self.color = color
                      self.is_filled = is_filled


              class Circle(Shape):
                  def __init__(self, color, is_filled, radius):
                      self.radius = radius


              class Square(Shape):
                  def __init__(self, color, is_filled, width):
                      self.width = width


              circle = Circle("red", True, 5)
              square = Square("blue", False, 6)
              print(circle.color, circle.is_filled, circle.radius)
              print(square.color, square.is_filled, square.width)
          ''',
          hints=["Each child constructor must run the parent's constructor first.",
                 "super().__init__(color, is_filled)"],
          tests=[T(expect=["red True 5", "blue False 6"]),
                 T(check="Circle('green', False, 1).color == 'green'")],
          solution=r'''
              class Shape:
                  def __init__(self, color, is_filled):
                      self.color = color
                      self.is_filled = is_filled


              class Circle(Shape):
                  def __init__(self, color, is_filled, radius):
                      super().__init__(color, is_filled)
                      self.radius = radius


              class Square(Shape):
                  def __init__(self, color, is_filled, width):
                      super().__init__(color, is_filled)
                      self.width = width


              circle = Circle("red", True, 5)
              square = Square("blue", False, 6)
              print(circle.color, circle.is_filled, circle.radius)
              print(square.color, square.is_filled, square.width)
          ''',
          explain="Defining __init__ in a child replaces the parent's. super().__init__ runs the parent's code too, so the shared attributes are set in one place."),
        E("intermediate", "Extend describe()",
          objective="Override a method and still use the parent's version.",
          prompt="""
              Give Square its own describe() that first prints `It is a square with an area of 36cm²`
              (width × width) and then runs Shape's describe(). Expected output:

                  It is a square with an area of 36cm²
                  It is blue and not filled
          """,
          example_in="(no input)", example_out="It is a square with an area of 36cm²\nIt is blue and not filled",
          starter=r'''
              class Shape:
                  def __init__(self, color, is_filled):
                      self.color = color
                      self.is_filled = is_filled

                  def describe(self):
                      print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")


              class Square(Shape):
                  def __init__(self, color, is_filled, width):
                      super().__init__(color, is_filled)
                      self.width = width


              square = Square("blue", False, 6)
              square.describe()
          ''',
          hints=["Define describe(self) inside Square.",
                 "Print the area line with an f-string, then call super().describe()."],
          tests=[T(expect=["It is a square with an area of 36cm²", "It is blue and not filled"]),
                 T(check="'describe' in vars(Square)", name="Square overrides describe")],
          solution=r'''
              class Shape:
                  def __init__(self, color, is_filled):
                      self.color = color
                      self.is_filled = is_filled

                  def describe(self):
                      print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")


              class Square(Shape):
                  def __init__(self, color, is_filled, width):
                      super().__init__(color, is_filled)
                      self.width = width

                  def describe(self):
                      print(f"It is a square with an area of {self.width * self.width}cm²")
                      super().describe()


              square = Square("blue", False, 6)
              square.describe()
          ''',
          explain="Square.describe overrides Shape.describe, and super().describe() runs the original as well. Moving that call before or after the print changes the order of the two lines."),
        E("problem", "Managers are employees",
          objective="Use super() in both the constructor and a returning method.",
          prompt="""
              `Employee(name, salary)` has `describe()` returning `"Sandy earns $4000"`.

              Write `Manager(Employee)`:
              - its constructor takes name and salary, calls the parent's, and starts an empty `team` list
              - `add_member(name)` appends to the team
              - `describe()` returns the parent's text plus `" and manages 2 people"`
          """,
          example_in="manager with 2 team members", example_out="Mr. Krabs earns $5000 and manages 2 people",
          starter=r'''
              class Employee:
                  def __init__(self, name, salary):
                      self.name = name
                      self.salary = salary

                  def describe(self):
                      return f"{self.name} earns ${self.salary}"


              class Manager(Employee):
                  def __init__(self, name, salary):
                      self.team = []


              boss = Manager("Mr. Krabs", 5000)
              boss.add_member("SpongeBob")
              boss.add_member("Squidward")
          ''',
          hints=["The Manager constructor must call super().__init__(name, salary).",
                 "add_member: self.team.append(name).",
                 'describe: return super().describe() + f" and manages {len(self.team)} people"'],
          tests=[T(check="boss.name == 'Mr. Krabs' and boss.salary == 5000", name="constructor calls the parent"),
                 T(check="boss.team == ['SpongeBob', 'Squidward']"),
                 T(check="boss.describe() == 'Mr. Krabs earns $5000 and manages 2 people'"),
                 T(check="Employee('Sandy', 4000).describe() == 'Sandy earns $4000'", name="parent unchanged"),
                 T(check="Manager('A', 1).team is not Manager('B', 2).team", name="each manager has its own team")],
          solution=r'''
              class Employee:
                  def __init__(self, name, salary):
                      self.name = name
                      self.salary = salary

                  def describe(self):
                      return f"{self.name} earns ${self.salary}"


              class Manager(Employee):
                  def __init__(self, name, salary):
                      super().__init__(name, salary)
                      self.team = []

                  def add_member(self, name):
                      self.team.append(name)

                  def describe(self):
                      return super().describe() + f" and manages {len(self.team)} people"


              boss = Manager("Mr. Krabs", 5000)
              boss.add_member("SpongeBob")
              boss.add_member("Squidward")
          ''',
          explain="Because describe() returns a string, the child can take the parent's result and build on it. If Employee's wording ever changes, Manager picks it up automatically."),
        E("challenge", "Armored knights",
          objective="Extend a non-constructor method with super().",
          prompt="""
              `Character(name, hp)` has `take_damage(amount)`, which lowers hp (never below 0) and returns
              the new hp, and `is_alive()`.

              Write `Knight(name, hp, armor)`: armor reduces every hit by that amount (a hit can't do less
              than 0 damage). Knight.take_damage must reuse Character.take_damage via super() for the
              actual hp change.
          """,
          example_in="Knight('Arthur', 100, 5).take_damage(20)", example_out="85",
          starter=r'''
              class Character:
                  def __init__(self, name, hp):
                      self.name = name
                      self.hp = hp

                  def take_damage(self, amount):
                      self.hp = max(0, self.hp - amount)
                      return self.hp

                  def is_alive(self):
                      return self.hp > 0


              class Knight(Character):
                  def __init__(self, name, hp, armor):
                      super().__init__(name, hp)


              arthur = Knight("Arthur", 100, 5)
              h1 = arthur.take_damage(20)
              h2 = arthur.take_damage(3)
          ''',
          hints=["Store the armor: self.armor = armor.",
                 "Override take_damage(self, amount): reduced = max(0, amount - self.armor).",
                 "return super().take_damage(reduced)"],
          tests=[T(check="h1 == 85", name="armor absorbs 5"),
                 T(check="h2 == 85", name="small hits do nothing"),
                 T(check="Knight('Lance', 10, 2).take_damage(100) == 0", name="hp never below 0"),
                 T(check="Character('Bob', 10).take_damage(4) == 6", name="Character unchanged"),
                 T(check="(lambda k: (k.take_damage(9), k.is_alive()))(Knight('Gal', 5, 1)) == (0, False)", name="is_alive is inherited")],
          solution=r'''
              class Character:
                  def __init__(self, name, hp):
                      self.name = name
                      self.hp = hp

                  def take_damage(self, amount):
                      self.hp = max(0, self.hp - amount)
                      return self.hp

                  def is_alive(self):
                      return self.hp > 0


              class Knight(Character):
                  def __init__(self, name, hp, armor):
                      super().__init__(name, hp)
                      self.armor = armor

                  def take_damage(self, amount):
                      reduced = max(0, amount - self.armor)
                      return super().take_damage(reduced)


              arthur = Knight("Arthur", 100, 5)
              h1 = arthur.take_damage(20)
              h2 = arthur.take_damage(3)
          ''',
          explain="The knight only changes *how much* damage arrives; the rule for applying it (subtract, never below 0) stays in Character. That's extending, not copying: fix the rule in one place and knights follow."),
    ],
)

# ---------------------------------------------------------------- 053
SHAPES_POLY = r'''
    from abc import ABC, abstractmethod


    class Shape(ABC):
        @abstractmethod
        def area(self):
            pass


    class Circle(Shape):
        def __init__(self, radius):
            self.radius = radius

        def area(self):
            return 3.14 * self.radius ** 2


    class Square(Shape):
        def __init__(self, side):
            self.side = side

        def area(self):
            return self.side ** 2


    class Triangle(Shape):
        def __init__(self, base, height):
            self.base = base
            self.height = height

        def area(self):
            return self.base * self.height * 0.5


    class Pizza(Circle):
        def __init__(self, topping, radius):
            super().__init__(radius)
            self.topping = topping
'''

lesson(
    53,
    summary="""
        Polymorphism (Greek for "many forms") means an object can take one of many forms. There are two ways
        to get it in Python: inheritance (an object can be treated as its parent type) and duck typing (next
        video). A Circle that inherits from Shape is both a circle and a shape, but not a square. The video
        makes Shape abstract with an abstract area() method; Circle (3.14 × radius²), Square (side²) and
        Triangle (base × height × 0.5) implement it. A list `shapes` holds one of each, and a single loop calls
        `shape.area()` on every one. An unrelated Pizza class in the list raises AttributeError (no area). Once
        Pizza inherits from Circle and passes its radius to `super().__init__(radius)`, it works: a pizza is a
        pizza, a circle *and* a shape, three forms.
    """,
    objectives=[
        "Explain polymorphism and the two ways Python achieves it",
        "Store different subclasses in one list and treat them all as the parent type",
        "Call the same method on each object and get class-specific results",
        "Make a new class fit an existing loop by inheriting from the right parent",
    ],
    why="""
        Polymorphism lets you write code against a *general* type (any Shape) and have it work for types that
        don't even exist yet. The loop never changes when you add a Hexagon class; that's what makes large
        programs extensible.
    """,
    terms=["polymorphism", "many forms", "abstract method", "isinstance()", "AttributeError"],
    concepts=[
        C("Many forms", "A Circle object is a Circle and a Shape. A Pizza that inherits Circle is a Pizza, a Circle and a Shape. isinstance() is True for each of those forms."),
        C("One interface, many implementations", "Every Shape has area(), but each class calculates it differently. The loop just calls `shape.area()`; Python runs the right version for each object."),
        C("The abstract method guarantees it", "Because Shape.area is abstract, every concrete shape must implement it, so the loop can safely call it."),
        C("Fitting in", "Pizza(topping, radius) gets area() by inheriting Circle and passing the radius to super().__init__ — no new area code needed."),
    ],
    examples=[
        X("One loop, many shapes", SHAPES_POLY + r'''

    shapes = [Circle(4), Square(5), Triangle(6, 7), Pizza("pepperoni", 15)]

    for shape in shapes:
        print(f"{shape.area()}cm²")
''', "The loop doesn't know or care which kind of shape it has. Each object answers area() in its own way."),
        X("Checking the forms with isinstance()", SHAPES_POLY + r'''

    pizza = Pizza("pepperoni", 15)
    print(isinstance(pizza, Pizza))
    print(isinstance(pizza, Circle))
    print(isinstance(pizza, Shape))
    print(isinstance(pizza, Square))
''', "The pizza has three forms (Pizza, Circle, Shape) but is not a Square."),
    ],
    syntax=[
        S("for shape in shapes:\n    shape.area()", "Same call, class-specific behaviour"),
        S("isinstance(obj, Shape)", "Is obj a Shape (or a subclass of it)?"),
        S("class Pizza(Circle):", "Join an existing family of types"),
        S("super().__init__(radius)", "Let the parent store what it needs"),
    ],
    mistakes=[
        M("Putting an unrelated object in the list.", "If it lacks area(), the loop crashes with AttributeError. Make it inherit from Shape (or a subclass)."),
        M("Checking the type before every call.", "`if type(shape) == Circle: ... elif ...` defeats polymorphism. Give each class its own method and just call it."),
        M("Re-implementing area() in Pizza.", "It's already a Circle; inherit the formula and pass the radius up with super()."),
    ],
    accuracy=[
        "`type(x) == Circle` is False for a Pizza, while `isinstance(x, Circle)` is True. isinstance respects inheritance, which is usually what you want.",
        "Polymorphism also appears in built-ins: len() works on strings, lists and dicts, and + adds numbers but joins strings. Same operation, many forms.",
    ],
    guided=[
        G("Make the loop print every animal's sound: `Woof` then `Meow`.",
          'class Animal:\n    def sound(self):\n        return "..."\n\n\nclass Dog(Animal):\n    def sound(self):\n        return "Woof"\n\n\nclass Cat(Animal):\n    def ___(self):\n        return "Meow"\n\n\nfor animal in [Dog(), Cat()]:\n    print(animal.___())',
          'class Animal:\n    def sound(self):\n        return "..."\n\n\nclass Dog(Animal):\n    def sound(self):\n        return "Woof"\n\n\nclass Cat(Animal):\n    def sound(self):\n        return "Meow"\n\n\nfor animal in [Dog(), Cat()]:\n    print(animal.sound())',
          "Every class uses the same method name; the loop calls that name."),
    ],
    check=[
        Q("predict", "What is printed?", "True\nTrue\nFalse",
          'class Shape:\n    pass\n\nclass Circle(Shape):\n    pass\n\nclass Pizza(Circle):\n    pass\n\np = Pizza()\nprint(isinstance(p, Circle))\nprint(isinstance(p, Shape))\nprint(type(p) == Circle)'),
        Q("predict", "What is printed?", "25\n21.0",
          'class Square:\n    def __init__(self, side):\n        self.side = side\n    def area(self):\n        return self.side ** 2\n\nclass Triangle:\n    def __init__(self, base, height):\n        self.base = base\n        self.height = height\n    def area(self):\n        return self.base * self.height * 0.5\n\nfor s in [Square(5), Triangle(6, 7)]:\n    print(s.area())'),
        Q("concept", "What does 'polymorphism' mean, and what are Python's two ways to achieve it?", "'Many forms': one object can be treated as several types. Through inheritance (a child is also its parent type) and through duck typing (any object with the needed methods works)."),
    ],
    takeaways=[
        "Polymorphism = many forms: a child object is also its parent type.",
        "Write loops against the parent's interface (shape.area()).",
        "Each subclass supplies its own implementation.",
        "New classes join by inheriting, without changing existing code.",
    ],
    cards=[
        Card("concept", "What does polymorphism mean?", "'Many forms': an object can be treated as more than one type, e.g. a Circle is also a Shape, so code written for Shapes works with it."),
        Card("predict", "What is printed?", "50.24", 'class Circle:\n    def __init__(self, radius):\n        self.radius = radius\n    def area(self):\n        return 3.14 * self.radius ** 2\n\nprint(Circle(4).area())'),
        Card("predict", "What is printed?", "True\nFalse", 'class Shape:\n    pass\n\nclass Square(Shape):\n    pass\n\nprint(isinstance(Square(), Shape))\nprint(isinstance(Shape(), Square))'),
        Card("debug", "The loop crashes with AttributeError: 'Pizza' object has no attribute 'area'. Fix it without writing a new area method.",
             "Make Pizza inherit from Circle and call super().__init__(radius) in its constructor.",
             'class Pizza:\n    def __init__(self, topping, radius):\n        self.topping = topping\n        self.radius = radius'),
        Card("explain", "Why is `for shape in shapes: shape.area()` better than checking each object's type with if/elif?", "Each class knows its own formula. The loop never changes when new shapes are added, while an if/elif chain must be edited for every new type."),
        Card("apply", "You add a Hexagon class. What does it need so the existing shapes loop keeps working?", "Inherit from Shape and implement area() (the abstract method makes sure you don't forget)."),
    ],
    exercises=[
        E("beginner", "Loop over the shapes",
          objective="Call the same method on different objects.",
          prompt="""
              Using the classes provided, print the area of each shape in `shapes` followed by `cm²`:

                  50.24cm²
                  25cm²
                  21.0cm²
          """,
          example_in="(no input)", example_out="50.24cm²\n25cm²\n21.0cm²",
          starter=SHAPES_POLY + r'''

    shapes = [Circle(4), Square(5), Triangle(6, 7)]
''',
          hints=["for shape in shapes:", 'print(f"{shape.area()}cm²")'],
          tests=[T(expect=["50.24cm²", "25cm²", "21.0cm²"])],
          solution=SHAPES_POLY + r'''

    shapes = [Circle(4), Square(5), Triangle(6, 7)]

    for shape in shapes:
        print(f"{shape.area()}cm²")
''',
          explain="The same expression shape.area() runs three different methods, chosen by each object's class."),
        E("intermediate", "A pizza is a circle",
          objective="Make a class polymorphic by inheriting.",
          prompt="""
              The pizza breaks the loop. Make `Pizza(topping, radius)` inherit from Circle and use
              super() to store the radius, so the loop prints `706.5cm²` for it. Don't write an area()
              method in Pizza.
          """,
          example_in="(no input)", example_out="50.24cm²\n706.5cm²",
          starter=r'''
              class Shape:
                  def area(self):
                      pass


              class Circle(Shape):
                  def __init__(self, radius):
                      self.radius = radius

                  def area(self):
                      return 3.14 * self.radius ** 2


              class Pizza:
                  def __init__(self, topping, radius):
                      self.topping = topping
                      self.radius = radius


              pizza = Pizza("pepperoni", 15)
              for shape in [Circle(4), pizza]:
                  print(f"{shape.area()}cm²")
          ''',
          hints=["class Pizza(Circle):", "Replace `self.radius = radius` with super().__init__(radius)."],
          tests=[T(expect=["50.24cm²", "706.5cm²"]),
                 T(check="isinstance(pizza, Shape) and pizza.topping == 'pepperoni'"),
                 T(check="'area' not in vars(Pizza)", name="area is inherited")],
          solution=r'''
              class Shape:
                  def area(self):
                      pass


              class Circle(Shape):
                  def __init__(self, radius):
                      self.radius = radius

                  def area(self):
                      return 3.14 * self.radius ** 2


              class Pizza(Circle):
                  def __init__(self, topping, radius):
                      super().__init__(radius)
                      self.topping = topping


              pizza = Pizza("pepperoni", 15)
              for shape in [Circle(4), pizza]:
                  print(f"{shape.area()}cm²")
          ''',
          explain="As a Circle, Pizza inherits area(); super().__init__ stores the radius where Circle's area() expects it. The pizza now has three forms: Pizza, Circle and Shape."),
        E("problem", "Shape statistics",
          objective="Write functions that work for any Shape.",
          prompt="""
              Write two functions that work for **any** list of shapes:
              - `total_area(shapes)` returns the sum of all areas, rounded to 2 decimals
              - `largest(shapes)` returns the shape **object** with the biggest area
          """,
          example_in="[Circle(1), Square(3), Triangle(4, 5)]", example_out="total_area → 22.14, largest → the Triangle",
          starter=SHAPES_POLY + r'''

    def total_area(shapes):
        return 0


    def largest(shapes):
        return shapes[0]


    shapes = [Circle(1), Square(3), Triangle(4, 5)]
''',
          hints=["total_area: add up shape.area() in a loop, then round(total, 2).",
                 "largest: remember the best shape so far; replace it when another has a bigger area.",
                 "(max(shapes, key=...) is a shortcut you'll meet in the lambda lesson.)"],
          tests=[T(check="total_area(shapes) == 22.14"),
                 T(check="largest(shapes) is shapes[2]", name="returns the triangle object"),
                 T(check="largest([Square(2), Circle(2)]).radius == 2", name="works for any mix"),
                 T(check="total_area([]) == 0")],
          solution=SHAPES_POLY + r'''

    def total_area(shapes):
        total = 0
        for shape in shapes:
            total += shape.area()
        return round(total, 2)


    def largest(shapes):
        best = shapes[0]
        for shape in shapes:
            if shape.area() > best.area():
                best = shape
        return best


    shapes = [Circle(1), Square(3), Triangle(4, 5)]
''',
          explain="Neither function mentions Circle, Square or Triangle. They only rely on every Shape having area(), so they'll keep working for shapes added later."),
        E("challenge", "Rectangles and squares",
          objective="Use inheritance between concrete shapes and extend the abstract interface.",
          prompt="""
              Extend the family:
              - `Shape` gets a second abstract method, `perimeter()`
              - add `Rectangle(width, height)` with area and perimeter
              - `Square(side)` becomes a **Rectangle** with equal sides: call `super().__init__(side, side)`
                and don't write area() or perimeter() in it
              - `Circle(radius)`: perimeter is 2 × 3.14 × radius
          """,
          example_in="Square(3).perimeter()", example_out="12",
          starter=r'''
              from abc import ABC, abstractmethod


              class Shape(ABC):
                  @abstractmethod
                  def area(self):
                      pass


              class Circle(Shape):
                  def __init__(self, radius):
                      self.radius = radius

                  def area(self):
                      return 3.14 * self.radius ** 2


              class Square(Shape):
                  def __init__(self, side):
                      self.side = side

                  def area(self):
                      return self.side ** 2
          ''',
          hints=["Add @abstractmethod def perimeter(self): pass to Shape. Now Circle must implement it too.",
                 "Rectangle: area = width * height, perimeter = 2 * (width + height).",
                 "class Square(Rectangle): with only __init__ calling super().__init__(side, side)."],
          tests=[T(check="raises(TypeError, Shape)"),
                 T(check="Rectangle(2, 5).area() == 10 and Rectangle(2, 5).perimeter() == 14"),
                 T(check="Square(3).area() == 9 and Square(3).perimeter() == 12"),
                 T(check="isinstance(Square(3), Rectangle) and isinstance(Square(3), Shape)", name="a square is a rectangle"),
                 T(check="'area' not in vars(Square) and 'perimeter' not in vars(Square)", name="Square inherits the formulas"),
                 T(check="Circle(1).perimeter() == 6.28 and Circle(1).area() == 3.14")],
          solution=r'''
              from abc import ABC, abstractmethod


              class Shape(ABC):
                  @abstractmethod
                  def area(self):
                      pass

                  @abstractmethod
                  def perimeter(self):
                      pass


              class Circle(Shape):
                  def __init__(self, radius):
                      self.radius = radius

                  def area(self):
                      return 3.14 * self.radius ** 2

                  def perimeter(self):
                      return 2 * 3.14 * self.radius


              class Rectangle(Shape):
                  def __init__(self, width, height):
                      self.width = width
                      self.height = height

                  def area(self):
                      return self.width * self.height

                  def perimeter(self):
                      return 2 * (self.width + self.height)


              class Square(Rectangle):
                  def __init__(self, side):
                      super().__init__(side, side)
          ''',
          explain="A square really is a rectangle whose sides are equal, so it inherits both formulas and only adapts the constructor. The new abstract perimeter() forces every shape, including the old Circle, to support it."),
    ],
)

# ---------------------------------------------------------------- 054
lesson(
    54,
    summary="""
        Duck typing is the second way to achieve polymorphism besides inheritance: an object can be treated
        as another type as long as it has the minimum necessary attributes and methods. "If it looks like a
        duck and quacks like a duck, it must be a duck." In the video, `Animal` has a class attribute
        `alive = True`; Dog and Cat inherit it and each has a speak() method. A loop calls speak() on every
        item in a list of animals. Adding a Car with only a horn() method gives AttributeError (no speak).
        Renaming horn() to speak() makes it work, even though Car has nothing to do with Animal. Printing
        `animal.alive` then fails for the car until it gets its own `alive = False` attribute.
    """,
    objectives=[
        "Explain duck typing and how it differs from polymorphism through inheritance",
        "Make an unrelated class work with existing code by giving it the expected methods/attributes",
        "Identify the 'minimum necessary' interface a piece of code uses",
        "Use hasattr()/getattr() to handle objects that might not quack",
    ],
    why="""
        Python code rarely checks types; it just calls methods. That's why you can pass a file, a network
        socket or your own class to the same function, as long as it has the method being used. Knowing what
        a function actually needs from its arguments is key to reusing it.
    """,
    terms=["duck typing", "interface", "class attribute", "AttributeError", "hasattr()", "getattr()"],
    concepts=[
        C("Duck typing", "Python doesn't check *what* an object is, only whether it has what's used. Any object with speak() can be used where speak() is called."),
        C("Minimum necessary interface", "The loop `animal.speak(); print(animal.alive)` needs exactly two things: a speak() method and an alive attribute. Anything providing both fits."),
        C("No inheritance required", "Car doesn't inherit from Animal, yet it works in the list once it has speak() and alive."),
        C("When it doesn't quack", "Missing method → AttributeError at the moment it's used. hasattr(obj, \"speak\") lets you check first."),
    ],
    examples=[
        X("A car that speaks", r'''
            class Animal:
                alive = True


            class Dog(Animal):
                def speak(self):
                    print("WOOF!")


            class Cat(Animal):
                def speak(self):
                    print("MEOW!")


            class Car:
                alive = False

                def speak(self):
                    print("HONK!")


            animals = [Dog(), Cat(), Car()]

            for animal in animals:
                animal.speak()
                print(animal.alive)
        ''', "Car isn't an Animal, but it has speak() and alive, which is all the loop uses."),
        X("Built-in duck typing", r'''
            import sys


            def write_report(out, lines):
                for line in lines:
                    out.write(line + "\n")


            write_report(sys.stdout, ["Report", "All good"])
        ''', "write_report only needs a .write() method. sys.stdout (the screen) has one, and so do open files and many other objects."),
    ],
    syntax=[
        S("for thing in things:\n    thing.speak()", "Works for any object with speak()"),
        S('hasattr(thing, "speak")', "Check before calling"),
        S('getattr(thing, "alive", False)', "Read an attribute with a default if it's missing"),
        S("class Car:\n    alive = False", "Provide the attribute the code expects"),
    ],
    mistakes=[
        M("Same idea, different method name.", "horn() and speak() are different names; the loop calls speak(). Duck typing needs the exact name."),
        M("Forgetting an attribute the code also uses.", "The loop also reads .alive; Car needs it too, or the second line fails."),
        M("Using isinstance checks everywhere.", "`if isinstance(x, Animal)` rejects a perfectly good duck. Prefer calling the method (or hasattr) unless you really need the type."),
    ],
    accuracy=[
        "Duck typing trades early errors for flexibility: a missing method is only discovered when that line runs. Abstract classes (lesson 51) are the opposite: strict checks when the object is created.",
        "getattr(obj, \"name\", default) returns the default instead of raising AttributeError, which is handy for optional attributes.",
    ],
    guided=[
        G("Give Robot what the loop needs so the program prints `Woof!` then `Beep!`.",
          'class Dog:\n    def speak(self):\n        return "Woof!"\n\n\nclass Robot:\n    def ___(self):\n        return "Beep!"\n\n\nfor thing in [Dog(), Robot()]:\n    print(thing.speak())',
          'class Dog:\n    def speak(self):\n        return "Woof!"\n\n\nclass Robot:\n    def speak(self):\n        return "Beep!"\n\n\nfor thing in [Dog(), Robot()]:\n    print(thing.speak())',
          "The loop calls one method name. Robot needs a method with exactly that name."),
    ],
    check=[
        Q("predict", "What is printed?", "Quack\nI'm quacking!",
          'class Duck:\n    def quack(self):\n        print("Quack")\n\nclass Person:\n    def quack(self):\n        print("I\'m quacking!")\n\nfor x in [Duck(), Person()]:\n    x.quack()'),
        Q("predict", "What is printed?", "True\nFalse",
          'class Car:\n    def horn(self):\n        pass\n\nprint(hasattr(Car(), "horn"))\nprint(hasattr(Car(), "speak"))'),
        Q("concept", "How is duck typing different from polymorphism through inheritance?", "Inheritance: an object fits because it IS a subclass of the expected type. Duck typing: it fits simply because it HAS the methods/attributes the code uses, whatever its class."),
    ],
    takeaways=[
        "If it has the methods and attributes the code uses, it works.",
        "No common parent class is needed.",
        "Find the minimum interface a loop or function relies on.",
        "hasattr/getattr handle objects that may not fit.",
    ],
    cards=[
        Card("concept", "What is duck typing?", "Treating an object as a type because it has the needed methods/attributes, regardless of its class. 'If it looks like a duck and quacks like a duck...'"),
        Card("predict", "What is printed?", "Honk", 'class Car:\n    def speak(self):\n        return "Honk"\n\ndef talk(thing):\n    return thing.speak()\n\nprint(talk(Car()))'),
        Card("predict", "What is printed?", "False", 'class Rock:\n    pass\n\nprint(getattr(Rock(), "alive", False))'),
        Card("debug", "The loop fails with AttributeError: 'Car' object has no attribute 'speak'. Fix Car.", "Rename horn() to speak(): the loop calls speak(), so that exact method must exist.",
             'class Car:\n    def horn(self):\n        print("HONK!")'),
        Card("explain", "Why can you pass sys.stdout, an open file or your own class to the same write_report(out, lines) function?", "The function only calls out.write(...). Any object with a write method works; that's duck typing."),
        Card("apply", "A function calls item.price and item.name. What must your new Gift class have to be used with it?", "A price attribute and a name attribute (inheritance isn't required)."),
    ],
    exercises=[
        E("beginner", "The car that quacks",
          objective="Give an unrelated class the methods and attributes a loop needs.",
          prompt="""
              Make Car work in the loop without making it inherit from Animal. Expected output:

                  Woof!
                  True
                  Meow!
                  True
                  Honk!
                  False
          """,
          example_in="(no input)", example_out="Woof!\nTrue\nMeow!\nTrue\nHonk!\nFalse",
          starter=r'''
              class Animal:
                  alive = True


              class Dog(Animal):
                  def speak(self):
                      print("Woof!")


              class Cat(Animal):
                  def speak(self):
                      print("Meow!")


              class Car:
                  def horn(self):
                      print("Honk!")


              for thing in [Dog(), Cat(), Car()]:
                  thing.speak()
                  print(thing.alive)
          ''',
          hints=["The loop uses speak() and alive.", "Rename horn to speak, and add the class attribute alive = False to Car."],
          tests=[T(expect=["Woof!", "True", "Meow!", "True", "Honk!", "False"]),
                 T(check="not issubclass(Car, Animal)", name="no inheritance needed")],
          solution=r'''
              class Animal:
                  alive = True


              class Dog(Animal):
                  def speak(self):
                      print("Woof!")


              class Cat(Animal):
                  def speak(self):
                      print("Meow!")


              class Car:
                  alive = False

                  def speak(self):
                      print("Honk!")


              for thing in [Dog(), Cat(), Car()]:
                  thing.speak()
                  print(thing.alive)
          ''',
          explain="The loop's 'interface' is speak() plus alive. Car provides both, so it fits, even though it's not an Animal."),
        E("intermediate", "Make some noise",
          objective="Write a function that works for anything with speak().",
          prompt="""
              1. Write `make_noise(things)` that returns a list of what each thing's `speak()` returns.
              2. Write a class `Robot` (not an Animal) whose speak() returns `"Beep boop"`.
          """,
          example_in="make_noise([Dog(), Robot()])", example_out="['Woof!', 'Beep boop']",
          starter=r'''
              class Animal:
                  alive = True


              class Dog(Animal):
                  def speak(self):
                      return "Woof!"


              class Cat(Animal):
                  def speak(self):
                      return "Meow!"


              def make_noise(things):
                  return []
          ''',
          hints=["make_noise: `return [thing.speak() for thing in things]`.",
                 'class Robot:\n    def speak(self):\n        return "Beep boop"'],
          tests=[T(check="make_noise([Dog(), Cat()]) == ['Woof!', 'Meow!']"),
                 T(check="make_noise([Dog(), Robot()]) == ['Woof!', 'Beep boop']"),
                 T(check="not isinstance(Robot(), Animal)", name="Robot is not an Animal"),
                 T(check="make_noise([]) == []")],
          solution=r'''
              class Animal:
                  alive = True


              class Dog(Animal):
                  def speak(self):
                      return "Woof!"


              class Cat(Animal):
                  def speak(self):
                      return "Meow!"


              class Robot:
                  def speak(self):
                      return "Beep boop"


              def make_noise(things):
                  return [thing.speak() for thing in things]
          ''',
          explain="make_noise never checks types; it calls speak() and trusts the object. Robot works because it has that method."),
        E("problem", "Quacks like a file",
          objective="Write a class that satisfies an existing function's interface.",
          prompt="""
              `write_report(out, lines)` (given) works with anything that has a `write(text)` method.
              Write a class `Recorder` that **remembers** what was written instead of printing it:
              - `lines` is a list of every text passed to write(), in order
              - `text()` returns everything joined into one string
          """,
          example_in='write_report(rec, ["Hello", "World"])', example_out="rec.lines == ['Hello\\n', 'World\\n']",
          starter=r'''
              def write_report(out, lines):
                  for line in lines:
                      out.write(line + "\n")


              class Recorder:
                  pass


              rec = Recorder()
              write_report(rec, ["Hello", "World"])
          ''',
          hints=["In __init__ create an empty list: self.lines = [].",
                 "write(self, text) appends text to self.lines.",
                 'text(self) returns "".join(self.lines).'],
          tests=[T(check=r"rec.lines == ['Hello\n', 'World\n']"),
                 T(check=r"rec.text() == 'Hello\nWorld\n'"),
                 T(check="Recorder().lines == []", name="a new recorder is empty"),
                 T(check="Recorder().lines is not Recorder().lines", name="each recorder has its own list")],
          solution=r'''
              def write_report(out, lines):
                  for line in lines:
                      out.write(line + "\n")


              class Recorder:
                  def __init__(self):
                      self.lines = []

                  def write(self, text):
                      self.lines.append(text)

                  def text(self):
                      return "".join(self.lines)


              rec = Recorder()
              write_report(rec, ["Hello", "World"])
          ''',
          explain="write_report was written for files and the screen, but it only ever calls .write(). A Recorder 'quacks like a file', so it can capture the report, which is a common trick for testing code that writes output."),
        E("challenge", "Describe anything",
          objective="Handle objects that only partly quack, with hasattr() and getattr().",
          prompt="""
              Write `describe_all(things)` returning one string per thing:
              - the text is `thing.speak()` if it has a speak method, otherwise `"..."`
              - the status is `alive` if the thing's `alive` attribute is True, otherwise `not alive`
                (a missing alive attribute counts as not alive)

              Format: `"Woof! (alive)"`, `"Honk! (not alive)"`, `"... (not alive)"`
          """,
          example_in="describe_all([Dog(), Car(), Rock()])", example_out="['Woof! (alive)', 'Honk! (not alive)', '... (not alive)']",
          starter=r'''
              class Animal:
                  alive = True


              class Dog(Animal):
                  def speak(self):
                      return "Woof!"


              class Car:
                  alive = False

                  def speak(self):
                      return "Honk!"


              class Rock:
                  pass


              class Ghost:
                  def speak(self):
                      return "Boo"


              def describe_all(things):
                  return [thing.speak() for thing in things]
          ''',
          hints=['text = thing.speak() if hasattr(thing, "speak") else "..."',
                 'getattr(thing, "alive", False) returns False when the attribute is missing.',
                 'Build f"{text} ({status})" and append it to a result list.'],
          tests=[T(check="describe_all([Dog()]) == ['Woof! (alive)']"),
                 T(check="describe_all([Car()]) == ['Honk! (not alive)']"),
                 T(check="describe_all([Rock()]) == ['... (not alive)']", name="no speak, no alive"),
                 T(check="describe_all([Ghost()]) == ['Boo (not alive)']", name="speak but no alive"),
                 T(check="describe_all([]) == []")],
          solution=r'''
              class Animal:
                  alive = True


              class Dog(Animal):
                  def speak(self):
                      return "Woof!"


              class Car:
                  alive = False

                  def speak(self):
                      return "Honk!"


              class Rock:
                  pass


              class Ghost:
                  def speak(self):
                      return "Boo"


              def describe_all(things):
                  results = []
                  for thing in things:
                      if hasattr(thing, "speak"):
                          text = thing.speak()
                      else:
                          text = "..."
                      if getattr(thing, "alive", False):
                          status = "alive"
                      else:
                          status = "not alive"
                      results.append(f"{text} ({status})")
                  return results
          ''',
          explain="Strict duck typing would crash on Rock and Ghost. hasattr() and getattr() with a default let the function cope with objects that have only part of the interface. Use them when 'missing' is a normal case, not an error."),
    ],
)

# ---------------------------------------------------------------- 055
LIBRARY = r'''
    class Library:
        def __init__(self, name):
            self.name = name
            self.books = []

        def add_book(self, book):
            self.books.append(book)

        def list_books(self):
            return [f"{book.title} by {book.author}" for book in self.books]


    class Book:
        def __init__(self, title, author):
            self.title = title
            self.author = author
'''

lesson(
    55,
    summary="""
        Aggregation is a relationship where one object (the whole, the container) contains references to one
        or more **independent** objects (the parts). The video creates a `Library` (with a name such as the
        New York Public Library) and `Book` objects (title and author: Harry Potter, The Hobbit, The Colour of
        Magic). The library and the books can each exist without the other, which is the main difference from
        composition. The library gets a `books` list in its constructor, an `add_book(book)` method that
        appends a book object created *outside* the library, and a `list_books()` method that returns a list
        comprehension of f"{book.title} by {book.author}" strings, printed with a for loop.
    """,
    objectives=[
        "Describe aggregation as a 'has-a' relationship between independent objects",
        "Store references to other objects in a list attribute",
        "Add objects created elsewhere to a container object",
        "Read the parts' attributes from the container's methods",
    ],
    why="""
        Real programs are networks of objects: a library has books, a playlist has songs, a team has players.
        Aggregation is how you connect objects that have their own life, and understanding that the container
        holds *references* (not copies) prevents surprising bugs.
    """,
    terms=["aggregation", "has-a relationship", "container", "reference", "independent object"],
    concepts=[
        C("Whole and parts", "The Library is the whole (container); Books are the parts. The library holds them in `self.books`."),
        C("Independent lifetimes", "Books are created outside the library and passed in. Deleting the library wouldn't delete the books; they still exist and could be in another library."),
        C("References, not copies", "`self.books.append(book)` stores a reference to the same Book object. Change the book through any variable and the library sees the change."),
        C("Methods over the parts", "list_books() loops over the stored objects and reads their attributes: `f\"{book.title} by {book.author}\"`."),
    ],
    examples=[
        X("A library of independent books", LIBRARY + r'''

    library = Library("New York Public Library")
    book1 = Book("Harry Potter and the Philosopher's Stone", "J. K. Rowling")
    book2 = Book("The Hobbit", "J. R. R. Tolkien")
    book3 = Book("The Colour of Magic", "Terry Pratchett")

    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)

    print(library.name)
    for book in library.list_books():
        print(book)
''', "The books exist before the library knows about them. add_book just stores references."),
        X("Same object, two places", LIBRARY + r'''

    hobbit = Book("The Hobbit", "J. R. R. Tolkien")
    city = Library("City Library")
    school = Library("School Library")
    city.add_book(hobbit)
    school.add_book(hobbit)

    hobbit.title = "The Hobbit (illustrated)"
    print(city.list_books())
    print(school.list_books())
    print(city.books[0] is school.books[0])
''', "Both libraries reference the same Book, so one change shows up in both."),
    ],
    syntax=[
        S("self.books = []", "A list attribute to hold the parts"),
        S("self.books.append(book)", "Store a reference to a part"),
        S("library.add_book(book1)", "Pass an existing object into the container"),
        S('[f"{b.title} by {b.author}" for b in self.books]', "Build strings from the parts"),
        S("a is b", "Are two names the same object?"),
    ],
    mistakes=[
        M("Creating books_list as a class variable.", "`books = []` in the class body would be shared by every library. Create it in __init__."),
        M("Appending the title instead of the object.", "`self.books.append(book.title)` loses the author and the link to the object. Store the Book itself."),
        M("Printing the list of Book objects directly.", "You'll see memory addresses. Build readable strings from their attributes (list_books)."),
    ],
    accuracy=[
        "Python never copies objects when you append or assign them; it stores another reference. That's exactly what makes aggregation work, and also why changes are visible everywhere the object is referenced.",
        "UML diagrams draw aggregation with a hollow diamond and composition (next lesson) with a filled one.",
    ],
    guided=[
        G("Finish add_book so the program prints `2`.",
          'class Library:\n    def __init__(self, name):\n        self.name = name\n        self.books = []\n\n    def add_book(self, book):\n        self.books.___(book)\n\n\nclass Book:\n    def __init__(self, title):\n        self.title = title\n\n\nlibrary = Library("City Library")\nlibrary.add_book(Book("Dune"))\nlibrary.add_book(Book("Emma"))\nprint(len(library.___))',
          'class Library:\n    def __init__(self, name):\n        self.name = name\n        self.books = []\n\n    def add_book(self, book):\n        self.books.append(book)\n\n\nclass Book:\n    def __init__(self, title):\n        self.title = title\n\n\nlibrary = Library("City Library")\nlibrary.add_book(Book("Dune"))\nlibrary.add_book(Book("Emma"))\nprint(len(library.books))',
          "Lists grow with append; the books are stored in the books attribute."),
    ],
    check=[
        Q("predict", "What is printed?", "True",
          'class Box:\n    def __init__(self):\n        self.items = []\n\nclass Item:\n    pass\n\nitem = Item()\nbox = Box()\nbox.items.append(item)\nprint(box.items[0] is item)'),
        Q("predict", "What is printed?", "['Dune by Herbert']",
          'class Book:\n    def __init__(self, title, author):\n        self.title = title\n        self.author = author\n\nbooks = [Book("Dune", "Herbert")]\nprint([f"{b.title} by {b.author}" for b in books])'),
        Q("concept", "What makes the Library/Book relationship aggregation rather than composition?", "The books are independent: they're created outside the library, can exist without it and could belong to several libraries. The library only holds references to them."),
    ],
    takeaways=[
        "Aggregation: a whole holds references to independent parts (has-a).",
        "Parts are created outside and passed in.",
        "Containers store references, not copies.",
        "Methods on the whole can loop over its parts.",
    ],
    cards=[
        Card("concept", "Define aggregation.", "One object (the whole) contains references to independent objects (the parts) that can exist without it, e.g. a Library and its Books."),
        Card("predict", "What is printed?", "Hobbit 2", 'class Book:\n    def __init__(self, title):\n        self.title = title\n\nb = Book("Hobbit")\nshelf1 = [b]\nshelf2 = [b]\nprint(shelf2[0].title, len(shelf1) + len(shelf2))'),
        Card("predict", "What is printed?", "New", 'class Book:\n    def __init__(self, title):\n        self.title = title\n\nb = Book("Old")\nlibrary = [b]\nb.title = "New"\nprint(library[0].title)'),
        Card("syntax", "Write a method add_book that stores a Book object in the list self.books.", "def add_book(self, book):\n    self.books.append(book)"),
        Card("explain", "If you delete a Library object, what happens to its Book objects in aggregation?", "They keep existing (as long as something else refers to them). The library only referenced them; it didn't own them."),
        Card("apply", "Model a Team that has Players who can also exist without the team. Which relationship and how?", "Aggregation: create Player objects separately and add them to a list attribute on Team with an add_player(player) method."),
    ],
    exercises=[
        E("beginner", "Add books to the library",
          objective="Store object references in a list attribute.",
          prompt="""
              Finish `add_book(book)` so it stores the **Book object** in `self.books`.
          """,
          example_in="library.add_book(book1)", example_out="len(library.books) == 1",
          starter=r'''
              class Library:
                  def __init__(self, name):
                      self.name = name
                      self.books = []

                  def add_book(self, book):
                      pass


              class Book:
                  def __init__(self, title, author):
                      self.title = title
                      self.author = author


              library = Library("New York Public Library")
              book1 = Book("The Hobbit", "J. R. R. Tolkien")
              book2 = Book("The Colour of Magic", "Terry Pratchett")
              library.add_book(book1)
              library.add_book(book2)
          ''',
          hints=["Lists have append().", "self.books.append(book)"],
          tests=[T(check="len(library.books) == 2"),
                 T(check="library.books[0] is book1 and library.books[1] is book2", name="stores the objects themselves"),
                 T(check="Library('Empty').books == []")],
          solution=r'''
              class Library:
                  def __init__(self, name):
                      self.name = name
                      self.books = []

                  def add_book(self, book):
                      self.books.append(book)


              class Book:
                  def __init__(self, title, author):
                      self.title = title
                      self.author = author


              library = Library("New York Public Library")
              book1 = Book("The Hobbit", "J. R. R. Tolkien")
              book2 = Book("The Colour of Magic", "Terry Pratchett")
              library.add_book(book1)
              library.add_book(book2)
          ''',
          explain="`is` confirms the library holds the very same objects as book1 and book2, not copies. That's aggregation."),
        E("intermediate", "List the books",
          objective="Build strings from the parts with a list comprehension.",
          prompt="""
              Write `list_books()` returning strings like `"The Hobbit by J. R. R. Tolkien"`, then print
              the library's name and each book on its own line.
          """,
          example_in="(no input)", example_out="New York Public Library\nThe Hobbit by J. R. R. Tolkien\nThe Colour of Magic by Terry Pratchett",
          starter=r'''
              class Library:
                  def __init__(self, name):
                      self.name = name
                      self.books = []

                  def add_book(self, book):
                      self.books.append(book)


              class Book:
                  def __init__(self, title, author):
                      self.title = title
                      self.author = author


              library = Library("New York Public Library")
              library.add_book(Book("The Hobbit", "J. R. R. Tolkien"))
              library.add_book(Book("The Colour of Magic", "Terry Pratchett"))
              print(library.books)
          ''',
          hints=['return [f"{book.title} by {book.author}" for book in self.books]',
                 "Print library.name, then `for book in library.list_books(): print(book)`."],
          tests=[T(expect=["New York Public Library", "The Hobbit by J. R. R. Tolkien", "The Colour of Magic by Terry Pratchett"], absent=["object at"]),
                 T(check="library.list_books() == ['The Hobbit by J. R. R. Tolkien', 'The Colour of Magic by Terry Pratchett']")],
          solution=LIBRARY + r'''

    library = Library("New York Public Library")
    library.add_book(Book("The Hobbit", "J. R. R. Tolkien"))
    library.add_book(Book("The Colour of Magic", "Terry Pratchett"))

    print(library.name)
    for book in library.list_books():
        print(book)
''',
          explain="Printing the list of Book objects shows memory addresses. The container's method turns each part into readable text using the parts' own attributes."),
        E("problem", "Lend and search",
          objective="Remove and search parts without destroying them.",
          prompt="""
              Add two methods to Library:
              - `remove_book(title)` removes the book with that title from the library and **returns the
                Book object** (or None if it isn't there)
              - `books_by(author)` returns a list of the titles by that author

              The removed book must still exist afterwards; it just isn't in the library.
          """,
          example_in='library.remove_book("The Hobbit")', example_out="<the Hobbit Book object>",
          starter=LIBRARY + r'''

    library = Library("City Library")
    hobbit = Book("The Hobbit", "J. R. R. Tolkien")
    rings = Book("The Fellowship of the Ring", "J. R. R. Tolkien")
    magic = Book("The Colour of Magic", "Terry Pratchett")
    for book in (hobbit, rings, magic):
        library.add_book(book)

    lent = library.remove_book("The Hobbit")
    missing = library.remove_book("Dune")
''',
          hints=["remove_book: loop over self.books; when book.title == title, self.books.remove(book) and return book.",
                 "After the loop, return None.",
                 "books_by: [book.title for book in self.books if book.author == author]"],
          tests=[T(check="lent is hobbit", name="returns the removed object"),
                 T(check="missing is None"),
                 T(check="hobbit not in library.books and len(library.books) == 2"),
                 T(check="lent.title == 'The Hobbit'", name="the book still exists"),
                 T(check="library.books_by('J. R. R. Tolkien') == ['The Fellowship of the Ring']"),
                 T(check="library.books_by('Nobody') == []")],
          solution=LIBRARY.replace(
              '''            return [f"{book.title} by {book.author}" for book in self.books]
''',
              '''            return [f"{book.title} by {book.author}" for book in self.books]

        def remove_book(self, title):
            for book in self.books:
                if book.title == title:
                    self.books.remove(book)
                    return book
            return None

        def books_by(self, author):
            return [book.title for book in self.books if book.author == author]
''') + r'''

    library = Library("City Library")
    hobbit = Book("The Hobbit", "J. R. R. Tolkien")
    rings = Book("The Fellowship of the Ring", "J. R. R. Tolkien")
    magic = Book("The Colour of Magic", "Terry Pratchett")
    for book in (hobbit, rings, magic):
        library.add_book(book)

    lent = library.remove_book("The Hobbit")
    missing = library.remove_book("Dune")
''',
          explain="Removing a book only removes the library's reference. The Book object lives on (lent and hobbit still point to it): the parts are independent of the whole. Returning immediately after remove() also avoids changing the list while looping on."),
        E("challenge", "Shared songs",
          objective="Model parts that belong to several containers.",
          prompt="""
              Write `Song(title, seconds)` and `Playlist(name)` with:
              - `add(song)` stores the song
              - `titles()` returns the song titles in order
              - `total_duration()` returns the total length as `"m:ss"`, e.g. 215 seconds → `"3:35"`

              One song can be in several playlists. Renaming the song must show up in all of them.
          """,
          example_in="Intro (90 s) + Outro (125 s)", example_out='"3:35"',
          starter=r'''
              class Song:
                  pass


              class Playlist:
                  pass


              intro = Song("Intro", 90)
              outro = Song("Outro", 125)
              road_trip = Playlist("Road trip")
              chill = Playlist("Chill")
              road_trip.add(intro)
              road_trip.add(outro)
              chill.add(outro)
              outro.title = "Finale"
          ''',
          hints=["Playlist.__init__ stores the name and an empty songs list.",
                 "total_duration: add up song.seconds, then minutes = total // 60, seconds = total % 60.",
                 'Format with f"{minutes}:{seconds:02d}" so 5 seconds shows as 05.'],
          tests=[T(check="road_trip.titles() == ['Intro', 'Finale']", name="rename visible in road_trip"),
                 T(check="chill.titles() == ['Finale']", name="rename visible in chill"),
                 T(check="road_trip.total_duration() == '3:35'"),
                 T(check="chill.total_duration() == '2:05'", name="zero-padded seconds"),
                 T(check="road_trip.songs[1] is chill.songs[0]", name="one shared Song object"),
                 T(check="Playlist('Empty').total_duration() == '0:00'")],
          solution=r'''
              class Song:
                  def __init__(self, title, seconds):
                      self.title = title
                      self.seconds = seconds


              class Playlist:
                  def __init__(self, name):
                      self.name = name
                      self.songs = []

                  def add(self, song):
                      self.songs.append(song)

                  def titles(self):
                      return [song.title for song in self.songs]

                  def total_duration(self):
                      total = 0
                      for song in self.songs:
                          total += song.seconds
                      return f"{total // 60}:{total % 60:02d}"


              intro = Song("Intro", 90)
              outro = Song("Outro", 125)
              road_trip = Playlist("Road trip")
              chill = Playlist("Chill")
              road_trip.add(intro)
              road_trip.add(outro)
              chill.add(outro)
              outro.title = "Finale"
          ''',
          explain="Both playlists reference the same Song object, so there's exactly one title to change. That shared, independent part is the hallmark of aggregation (a playlist can be deleted without deleting its songs)."),
    ],
)

# ---------------------------------------------------------------- 056
CAR_COMPOSITION = r'''
    class Engine:
        def __init__(self, horsepower):
            self.horsepower = horsepower


    class Wheel:
        def __init__(self, size):
            self.size = size


    class Car:
        def __init__(self, make, model, horsepower, wheel_size):
            self.make = make
            self.model = model
            self.engine = Engine(horsepower)
            self.wheels = [Wheel(wheel_size) for wheel in range(4)]

        def display_car(self):
            return f"{self.make} {self.model} {self.engine.horsepower}hp {self.wheels[0].size}in"
'''

lesson(
    56,
    summary="""
        Composition is when the composed object directly **owns** its components, which can't exist
        independently ("owns-a" instead of aggregation's "has-a"; like owning versus renting). The video
        writes `Engine(horsepower)` and `Wheel(size)`, then a `Car(make, model, horsepower, wheel_size)` whose
        constructor *creates* its parts: `self.engine = Engine(horsepower)` and four wheels with the list
        comprehension `[Wheel(wheel_size) for wheel in range(4)]`. Cars are created with keyword arguments.
        display_car() returns an f-string that reaches into the parts: `self.engine.horsepower` and, after the
        error "'list' object has no attribute 'size'", `self.wheels[0].size`. Two cars are shown (Ford Mustang
        500 hp 18 in, Chevrolet Corvette 670 hp 19 in). Deleting a car would also make its engine and wheels
        stop existing, unlike the books in the library.
    """,
    objectives=[
        "Explain composition and contrast it with aggregation",
        "Create component objects inside a constructor",
        "Build several components with a list comprehension",
        "Reach into components with chained attribute access (self.engine.horsepower)",
    ],
    why="""
        Big objects are easier to build and change when they're made of smaller ones: a car from an engine
        and wheels, a game from a board and pieces. Composition keeps each part simple and lets the whole
        control its parts' lifetime.
    """,
    terms=["composition", "owns-a relationship", "component", "aggregation vs composition", "chained attribute access"],
    concepts=[
        C("Owns-a", "The Car creates its Engine and Wheels itself. They belong to that car only and disappear with it."),
        C("Components inside __init__", "`self.engine = Engine(horsepower)`: the car passes the data its component needs to the component's constructor."),
        C("Many components", "`[Wheel(wheel_size) for wheel in range(4)]` calls Wheel(...) four times, giving four separate wheel objects."),
        C("Chained access", "`self.engine.horsepower` = this car → its engine → that engine's horsepower. For a list of parts, index first: `self.wheels[0].size`."),
        C("Aggregation vs composition", "Library has books created elsewhere (they survive without it). Car owns an engine it created (it doesn't)."),
    ],
    examples=[
        X("A car made of parts", CAR_COMPOSITION + r'''

    car1 = Car(make="Ford", model="Mustang", horsepower=500, wheel_size=18)
    car2 = Car(make="Chevrolet", model="Corvette", horsepower=670, wheel_size=19)

    print(car1.display_car())
    print(car2.display_car())
    print(len(car1.wheels))
''', "Each Car builds its own Engine and four Wheels. Nobody outside the car created them."),
        X("Why `[Wheel(size)] * 4` is a trap", r'''
            class Wheel:
                def __init__(self, size):
                    self.size = size


            good = [Wheel(18) for wheel in range(4)]
            bad = [Wheel(18)] * 4

            bad[0].size = 20
            print([w.size for w in bad])
            print([w.size for w in good])
        ''', "Multiplying a list repeats the *reference*: bad holds one wheel four times. The comprehension creates four separate wheels."),
    ],
    syntax=[
        S("self.engine = Engine(horsepower)", "Create a component inside the constructor"),
        S("[Wheel(size) for wheel in range(4)]", "Create several separate components"),
        S("self.engine.horsepower", "Read a component's attribute"),
        S("self.wheels[0].size", "Index into a list of components first"),
    ],
    mistakes=[
        M("`self.wheels.size` on a list of wheels.", "A list has no size attribute ('list' object has no attribute 'size'). Pick a wheel: self.wheels[0].size."),
        M("`[Wheel(size)] * 4`.", "That's one Wheel referenced four times. Use a comprehension so each wheel is its own object."),
        M("Creating components outside and passing them in, then calling it composition.", "That's aggregation. In composition the whole creates (owns) its parts."),
    ],
    accuracy=[
        "Python frees objects when nothing references them any more. A car's engine 'stops existing' when the car does only if nothing else kept a reference to that engine, so composition is mostly a design rule about who creates and owns the parts.",
        "'Favour composition over inheritance' is common design advice: a Car *has* an Engine rather than *being* one, which keeps class hierarchies shallow.",
    ],
    guided=[
        G("Make the Robot create its own Battery so the program prints `100`.",
          'class Battery:\n    def __init__(self, charge):\n        self.charge = charge\n\n\nclass Robot:\n    def __init__(self, name):\n        self.name = name\n        self.battery = ___(100)\n\n\nrobot = Robot("R2")\nprint(robot.___.charge)',
          'class Battery:\n    def __init__(self, charge):\n        self.charge = charge\n\n\nclass Robot:\n    def __init__(self, name):\n        self.name = name\n        self.battery = Battery(100)\n\n\nrobot = Robot("R2")\nprint(robot.battery.charge)',
          "Call the component's constructor inside Robot's, then chain the attribute access."),
    ],
    check=[
        Q("predict", "What is printed?", "500",
          'class Engine:\n    def __init__(self, horsepower):\n        self.horsepower = horsepower\n\nclass Car:\n    def __init__(self, horsepower):\n        self.engine = Engine(horsepower)\n\nprint(Car(500).engine.horsepower)'),
        Q("predict", "What is printed?", "[20, 20, 20]",
          'class Wheel:\n    def __init__(self, size):\n        self.size = size\n\nwheels = [Wheel(18)] * 3\nwheels[0].size = 20\nprint([w.size for w in wheels])'),
        Q("debug", "This raises AttributeError: 'list' object has no attribute 'size'. Fix it.", "self.wheels is a list; choose one wheel first: self.wheels[0].size.",
          'return f"{self.wheels.size}in"'),
    ],
    takeaways=[
        "Composition: the whole creates and owns its parts (owns-a).",
        "Aggregation: the whole only refers to independent parts (has-a).",
        "Create several parts with a comprehension, never `[Part()] * n`.",
        "Chain dots (and indexes) to reach into parts.",
    ],
    cards=[
        Card("concept", "Composition vs aggregation in one sentence each.", "Composition: the object creates and owns its components, which can't exist without it (Car → Engine). Aggregation: it holds references to independent objects (Library → Books)."),
        Card("predict", "What is printed?", "4", 'class Wheel:\n    pass\n\nclass Car:\n    def __init__(self):\n        self.wheels = [Wheel() for wheel in range(4)]\n\nprint(len(Car().wheels))'),
        Card("predict", "What is printed?", "False", 'class Wheel:\n    pass\n\nwheels = [Wheel() for i in range(2)]\nprint(wheels[0] is wheels[1])'),
        Card("syntax", "Inside Car.__init__, create an Engine with the parameter horsepower and store it.", "self.engine = Engine(horsepower)"),
        Card("debug", "Why do all four wheels change size together?", "`[Wheel(18)] * 4` repeats one Wheel object. Use [Wheel(18) for wheel in range(4)].",
             "self.wheels = [Wheel(18)] * 4\nself.wheels[0].size = 20"),
        Card("apply", "A House has Rooms that only exist as part of that house. How do you build it?", "Composition: create the Room objects inside House.__init__ (e.g. self.rooms = [Room(name) for name in room_names])."),
    ],
    exercises=[
        E("beginner", "The car owns an engine",
          objective="Create a component inside the constructor.",
          prompt="""
              Change Car so it **creates** an `Engine` object from the horsepower and stores it as
              `self.engine`, then print `500hp` using `car.engine.horsepower`.
          """,
          example_in="(no input)", example_out="500hp",
          starter=r'''
              class Engine:
                  def __init__(self, horsepower):
                      self.horsepower = horsepower


              class Car:
                  def __init__(self, make, model, horsepower):
                      self.make = make
                      self.model = model
                      self.horsepower = horsepower


              car = Car("Ford", "Mustang", 500)
          ''',
          hints=["self.engine = Engine(horsepower)", 'print(f"{car.engine.horsepower}hp")'],
          tests=[T(expect=["500hp"]),
                 T(check="isinstance(car.engine, Engine) and car.engine.horsepower == 500"),
                 T(check="Car('A', 'B', 1).engine is not Car('A', 'B', 1).engine", name="each car owns its own engine")],
          solution=r'''
              class Engine:
                  def __init__(self, horsepower):
                      self.horsepower = horsepower


              class Car:
                  def __init__(self, make, model, horsepower):
                      self.make = make
                      self.model = model
                      self.engine = Engine(horsepower)


              car = Car("Ford", "Mustang", 500)
              print(f"{car.engine.horsepower}hp")
          ''',
          explain="The car receives plain data (a number) and builds its own Engine from it. Every car therefore owns a separate engine."),
        E("intermediate", "Four separate wheels",
          objective="Create several distinct components.",
          prompt="""
              The wheels are created with `[Wheel(wheel_size)] * 4`, so changing one wheel changes all of
              them. Create four **separate** Wheel objects instead.
          """,
          example_in="car.wheels[0].size = 20", example_out="[20, 18, 18, 18]",
          starter=r'''
              class Wheel:
                  def __init__(self, size):
                      self.size = size


              class Car:
                  def __init__(self, make, model, wheel_size):
                      self.make = make
                      self.model = model
                      self.wheels = [Wheel(wheel_size)] * 4


              car = Car("Ford", "Mustang", 18)
              car.wheels[0].size = 20
              print([wheel.size for wheel in car.wheels])
          ''',
          hints=["A list comprehension calls Wheel(...) once per iteration.",
                 "self.wheels = [Wheel(wheel_size) for wheel in range(4)]"],
          tests=[T(expect=["[20, 18, 18, 18]"]),
                 T(check="len(car.wheels) == 4 and all(isinstance(w, Wheel) for w in car.wheels)"),
                 T(check="len({id(w) for w in car.wheels}) == 4", name="four different objects")],
          solution=r'''
              class Wheel:
                  def __init__(self, size):
                      self.size = size


              class Car:
                  def __init__(self, make, model, wheel_size):
                      self.make = make
                      self.model = model
                      self.wheels = [Wheel(wheel_size) for wheel in range(4)]


              car = Car("Ford", "Mustang", 18)
              car.wheels[0].size = 20
              print([wheel.size for wheel in car.wheels])
          ''',
          explain="`[x] * 4` copies the reference, not the object. The comprehension runs Wheel(wheel_size) four times, so each wheel is its own object, as real wheels are."),
        E("problem", "Display the car",
          objective="Reach into components with chained attribute access.",
          prompt="""
              Fix `display_car()` (it crashes, as in the video) so it returns
              `"Ford Mustang 500hp 18in"`.
          """,
          example_in="car1.display_car()", example_out="Ford Mustang 500hp 18in",
          starter=r'''
              class Engine:
                  def __init__(self, horsepower):
                      self.horsepower = horsepower


              class Wheel:
                  def __init__(self, size):
                      self.size = size


              class Car:
                  def __init__(self, make, model, horsepower, wheel_size):
                      self.make = make
                      self.model = model
                      self.engine = Engine(horsepower)
                      self.wheels = [Wheel(wheel_size) for wheel in range(4)]

                  def display_car(self):
                      return f"{self.make} {self.model} {self.horsepower}hp {self.wheels.size}in"


              car1 = Car(make="Ford", model="Mustang", horsepower=500, wheel_size=18)
              car2 = Car(make="Chevrolet", model="Corvette", horsepower=670, wheel_size=19)
              print(car1.display_car())
              print(car2.display_car())
          ''',
          hints=["The car has no horsepower attribute; its engine does.",
                 "self.wheels is a list, so pick one wheel: self.wheels[0].size."],
          tests=[T(expect=["Ford Mustang 500hp 18in", "Chevrolet Corvette 670hp 19in"]),
                 T(check="car1.display_car() == 'Ford Mustang 500hp 18in'")],
          solution=CAR_COMPOSITION + r'''

    car1 = Car(make="Ford", model="Mustang", horsepower=500, wheel_size=18)
    car2 = Car(make="Chevrolet", model="Corvette", horsepower=670, wheel_size=19)
    print(car1.display_car())
    print(car2.display_car())
''',
          explain="Follow the ownership chain: self (the car) → .engine → .horsepower, and self → .wheels → [0] → .size."),
        E("challenge", "Build a computer",
          objective="Design a composed object that manages its own components.",
          prompt="""
              Write `CPU(cores)`, `Memory(gb)`, `Disk(gb)` and `Computer(name, cores, memory_gb, disk_sizes)`:
              - the computer creates one CPU, one Memory and one Disk per size in the `disk_sizes` list
              - `total_storage()` returns the sum of all disk sizes
              - `upgrade_memory(gb)` replaces the memory with a **new** Memory object
              - `spec()` returns e.g. `"Office PC: 4 cores, 16GB RAM, 1500GB storage"`
          """,
          example_in='Computer("Office PC", 4, 16, [500, 1000]).spec()', example_out="Office PC: 4 cores, 16GB RAM, 1500GB storage",
          starter=r'''
              class CPU:
                  def __init__(self, cores):
                      self.cores = cores


              class Memory:
                  def __init__(self, gb):
                      self.gb = gb


              class Disk:
                  def __init__(self, gb):
                      self.gb = gb


              class Computer:
                  def __init__(self, name, cores, memory_gb, disk_sizes):
                      self.name = name


              pc = Computer("Office PC", 4, 16, [500, 1000])
              old_memory = pc.memory
              pc.upgrade_memory(32)
          ''',
          hints=["In __init__: self.cpu = CPU(cores), self.memory = Memory(memory_gb), self.disks = [Disk(gb) for gb in disk_sizes].",
                 "total_storage: add up disk.gb for every disk.",
                 'spec: f"{self.name}: {self.cpu.cores} cores, {self.memory.gb}GB RAM, {self.total_storage()}GB storage"'],
          tests=[T(check="isinstance(pc.cpu, CPU) and all(isinstance(d, Disk) for d in pc.disks) and len(pc.disks) == 2"),
                 T(check="pc.total_storage() == 1500"),
                 T(check="pc.memory.gb == 32 and pc.memory is not old_memory", name="upgrade creates a new Memory"),
                 T(check="pc.spec() == 'Office PC: 4 cores, 32GB RAM, 1500GB storage'"),
                 T(check="Computer('Laptop', 8, 16, [256]).spec() == 'Laptop: 8 cores, 16GB RAM, 256GB storage'"),
                 T(check="Computer('A', 1, 1, [1]).cpu is not Computer('B', 1, 1, [1]).cpu", name="components aren't shared")],
          solution=r'''
              class CPU:
                  def __init__(self, cores):
                      self.cores = cores


              class Memory:
                  def __init__(self, gb):
                      self.gb = gb


              class Disk:
                  def __init__(self, gb):
                      self.gb = gb


              class Computer:
                  def __init__(self, name, cores, memory_gb, disk_sizes):
                      self.name = name
                      self.cpu = CPU(cores)
                      self.memory = Memory(memory_gb)
                      self.disks = [Disk(gb) for gb in disk_sizes]

                  def total_storage(self):
                      total = 0
                      for disk in self.disks:
                          total += disk.gb
                      return total

                  def upgrade_memory(self, gb):
                      self.memory = Memory(gb)

                  def spec(self):
                      return f"{self.name}: {self.cpu.cores} cores, {self.memory.gb}GB RAM, {self.total_storage()}GB storage"


              pc = Computer("Office PC", 4, 16, [500, 1000])
              old_memory = pc.memory
              pc.upgrade_memory(32)
          ''',
          explain="The computer is in charge of its parts: it builds them from plain numbers, swaps one out on upgrade, and summarises them in spec(). Code using a Computer never has to create a CPU or Disk itself."),
    ],
)
