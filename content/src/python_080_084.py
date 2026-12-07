from dsl import lesson, C, X, S, M, G, Q, Card, T, E

QT_NOTE = ("PyQt5 can't open windows inside the browser, so the runnable examples and exercises import the same "
           "class names from `qtsim`, a small stand-in that ships with PyLearn. Your code is identical to real PyQt5 "
           "code except for the import line; on your computer use `from PyQt5.QtWidgets import ...` (and QtGui / "
           "QtCore) instead. qtsim doesn't draw anything: tests simulate clicks with `button.click()`.")

# ---------------------------------------------------------------- 080
lesson(
    80,
    summary="""
        Getting started with the PyQt5 graphical user interface (GUI). Install it with `pip install PyQt5`. Import
        `sys` (variables used and maintained by the Python interpreter) and, from PyQt5.QtWidgets (widgets are the
        building blocks of a PyQt5 app and start with Q), QApplication and QMainWindow. Boilerplate: a class
        MainWindow(QMainWindow) whose constructor calls super().__init__(); a main() function that creates
        `app = QApplication(sys.argv)` (lets PyQt process command-line arguments), `window = MainWindow()`,
        calls `window.show()` (windows are hidden by default) and `sys.exit(app.exec_())`: exec_ waits for user
        input and handles events such as clicks, key presses and closing, so the window stays open; sys.exit
        ensures a clean exit. main() runs only `if __name__ == "__main__"`. In the constructor:
        `self.setWindowTitle("My cool first GUI")`, `self.setGeometry(x, y, width, height)` (0, 0 is the top-left
        corner of the screen; 700, 300, 500, 500 is roughly centred) and, with `from PyQt5.QtGui import QIcon`,
        `self.setWindowIcon(QIcon("profile_pic.jpg"))` using a relative or absolute path.
    """,
    objectives=[
        "Install PyQt5 and write the basic application boilerplate",
        "Explain what QApplication(sys.argv), show() and sys.exit(app.exec_()) do",
        "Subclass QMainWindow and set the title and geometry",
        "Set a window icon with QIcon",
    ],
    why="""
        Desktop GUIs turn scripts into tools other people can use without a terminal. The window/event-loop
        structure you learn here is the same in almost every GUI framework.
    """,
    terms=["GUI", "PyQt5", "widget", "QApplication", "QMainWindow", "sys.argv", "show()", "exec_()", "event loop",
           "sys.exit", "setWindowTitle", "setGeometry", "QIcon"],
    concepts=[
        C("Widgets", "The building blocks of a PyQt5 app (windows, labels, buttons...). Their class names start with Q."),
        C("QApplication(sys.argv)", "Every PyQt5 program needs exactly one application object. sys.argv passes any command-line arguments to Qt (future-proofing)."),
        C("Subclassing QMainWindow", "class MainWindow(QMainWindow) inherits everything a window can do; you customise it in __init__ after calling super().__init__()."),
        C("show() and exec_()", "Windows start hidden, so call window.show(). app.exec_() starts the event loop: it waits for clicks, key presses and closing. Without it the window flashes and disappears."),
        C("sys.exit(app.exec_())", "Passes the application's exit code to sys.exit for a clean exit."),
        C("setGeometry(x, y, w, h)", "Position (from the top-left corner of the screen) and size in pixels."),
    ],
    examples=[
        X("The complete basic window", r'''
            import sys
            from PyQt5.QtWidgets import QApplication, QMainWindow
            from PyQt5.QtGui import QIcon


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.setWindowTitle("My cool first GUI")
                    self.setGeometry(700, 300, 500, 500)
                    self.setWindowIcon(QIcon("profile_pic.jpg"))


            def main():
                app = QApplication(sys.argv)
                window = MainWindow()
                window.show()
                sys.exit(app.exec_())


            if __name__ == "__main__":
                main()
        ''', "Put an image called profile_pic.jpg next to main.py (or change the name) for the icon.", desktop="PyQt5"),
        X("The same window with qtsim (runs here)", r'''
            import sys
            from qtsim import QApplication, QMainWindow, QIcon


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.setWindowTitle("My cool first GUI")
                    self.setGeometry(700, 300, 500, 500)
                    self.setWindowIcon(QIcon("profile_pic.jpg"))


            app = QApplication(sys.argv)
            window = MainWindow()
            window.show()
            print(window.windowTitle())
            print(window.x(), window.y(), window.width(), window.height())
            print(window.isVisible())
        ''', "qtsim can't draw, but it remembers what you set, so you can print it. " + QT_NOTE),
    ],
    syntax=[
        S("pip install PyQt5", "Install (in a terminal)"),
        S("from PyQt5.QtWidgets import QApplication, QMainWindow", "Imports (mind the capitals)"),
        S("app = QApplication(sys.argv)", "The application object"),
        S("window.show()", "Make the window visible"),
        S("sys.exit(app.exec_())", "Run the event loop, then exit cleanly"),
        S('self.setWindowTitle("My cool first GUI")', "Window title"),
        S("self.setGeometry(700, 300, 500, 500)", "x, y, width, height"),
        S('self.setWindowIcon(QIcon("profile_pic.jpg"))', "Window icon (from PyQt5.QtGui)"),
    ],
    mistakes=[
        M("Wrong capitalisation in the import.", "It's PyQt5.QtWidgets, QMainWindow, QApplication. pyqt5 or QtWidgets with a lowercase t won't import."),
        M("Forgetting window.show().", "The window exists but stays hidden."),
        M("Forgetting app.exec_().", "The window appears for a split second and the program ends."),
        M("Not calling super().__init__().", "The QMainWindow part of your object is never set up; PyQt raises an error when you use it."),
        M("A wrong icon path.", "No error, just no icon. Check the file name, extension and folder."),
    ],
    accuracy=[
        "exec_() has an underscore because exec was a reserved word in Python 2; in recent PyQt5 versions app.exec() works too.",
        "To centre a window exactly you can compute (screen width - window width) // 2; this lesson's exercises do it with plain arithmetic.",
        QT_NOTE,
    ],
    guided=[
        G("Give the window its title and a 500 x 500 size at (700, 300). Expected output: `My cool first GUI (700, 300, 500, 500)`.",
          'from qtsim import QMainWindow\n\n\nclass MainWindow(QMainWindow):\n    def __init__(self):\n        super().__init__()\n        self.___("My cool first GUI")\n        self.___(700, 300, 500, 500)\n\n\nwindow = MainWindow()\nprint(window.windowTitle(), (window.x(), window.y(), window.width(), window.height()))',
          'from qtsim import QMainWindow\n\n\nclass MainWindow(QMainWindow):\n    def __init__(self):\n        super().__init__()\n        self.setWindowTitle("My cool first GUI")\n        self.setGeometry(700, 300, 500, 500)\n\n\nwindow = MainWindow()\nprint(window.windowTitle(), (window.x(), window.y(), window.width(), window.height()))',
          "setWindowTitle and setGeometry."),
    ],
    check=[
        Q("concept", "What happens if you call window.show() but never app.exec_()?", "The window appears for a brief moment and the program ends, because no event loop keeps it running."),
        Q("concept", "In setGeometry(0, 0, 500, 500), what do the four numbers mean?", "x = 0 and y = 0 put the window in the top-left corner of the screen; it is 500 pixels wide and 500 pixels high."),
        Q("predict", "What is printed?", "200 100", 'from qtsim import QMainWindow\nw = QMainWindow()\nw.setGeometry(200, 100, 400, 300)\nprint(w.x(), w.y())'),
    ],
    takeaways=[
        "pip install PyQt5; widgets start with Q.",
        "QApplication(sys.argv) -> window -> show() -> sys.exit(app.exec_()).",
        "Subclass QMainWindow and customise it in __init__ after super().__init__().",
        "setWindowTitle, setGeometry(x, y, w, h), setWindowIcon(QIcon(path)).",
    ],
    cards=[
        Card("concept", "What does app.exec_() do?", "Starts the event loop: it waits for user input and handles events like clicks, key presses and closing the window."),
        Card("syntax", "The four lines inside main() of a basic PyQt5 app.", "app = QApplication(sys.argv)\nwindow = MainWindow()\nwindow.show()\nsys.exit(app.exec_())"),
        Card("syntax", "Set the window icon to logo.png.", 'self.setWindowIcon(QIcon("logo.png"))  # from PyQt5.QtGui import QIcon'),
        Card("debug", "The window flashes and disappears immediately. What's missing?", "The event loop: sys.exit(app.exec_()) after window.show()."),
        Card("explain", "Why does MainWindow inherit from QMainWindow?", "It gets all the behaviour of a main window for free and lets you customise your own (title, size, widgets) in its constructor."),
        Card("apply", "Place a 400 x 300 window in the top-left corner of the screen.", "self.setGeometry(0, 0, 400, 300)"),
    ],
    exercises=[
        E("beginner", "My cool first GUI",
          objective="Subclass QMainWindow and set its title and geometry.",
          prompt="""
              In the constructor, set the title to `My cool first GUI` and the geometry to x=700, y=300, width=500,
              height=500.
          """,
          example_in="MainWindow()", example_out="title 'My cool first GUI', geometry (700, 300, 500, 500)",
          starter=r'''
              from qtsim import QMainWindow   # on your computer: from PyQt5.QtWidgets import QMainWindow


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()


              window = MainWindow()
              print(window.windowTitle())
          ''',
          hints=['self.setWindowTitle("My cool first GUI")', "self.setGeometry(700, 300, 500, 500)"],
          tests=[T(expect=["My cool first GUI"]),
                 T(check="(MainWindow().x(), MainWindow().y(), MainWindow().width(), MainWindow().height()) == (700, 300, 500, 500)")],
          solution=r'''
              from qtsim import QMainWindow   # on your computer: from PyQt5.QtWidgets import QMainWindow


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.setWindowTitle("My cool first GUI")
                      self.setGeometry(700, 300, 500, 500)


              window = MainWindow()
              print(window.windowTitle())
          ''',
          explain="Everything that describes the window goes in its constructor, after the parent is initialised."),
        E("intermediate", "The boilerplate",
          objective="Write main() and the __name__ guard.",
          prompt="""
              Complete `main()` so it creates `app = QApplication(sys.argv)`, creates a MainWindow, shows it and
              ends with `sys.exit(app.exec_())`. Call main() only when the file is run directly.
          """,
          example_in="(run the file)", example_out="(a window is shown; nothing happens when imported)",
          starter=r'''
              import sys
              from qtsim import QApplication, QMainWindow


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.setWindowTitle("My cool first GUI")


              def main():
                  pass


              main()
          ''',
          hints=["Inside main: app = QApplication(sys.argv), window = MainWindow(), window.show(), sys.exit(app.exec_())",
                 'Replace the last line with: if __name__ == "__main__":\n    main()'],
          tests=[T(check="raises(SystemExit, main)", name="main() ends with sys.exit"),
                 T(check="(lambda before: (raises(SystemExit, main), isinstance(__import__('qtsim')._shown[-1], MainWindow) and len(__import__('qtsim')._shown) > before)[1])(len(__import__('qtsim')._shown))", name="main() shows a MainWindow"),
                 T(check="imported_output() == ''", name="main() doesn't run on import")],
          solution=r'''
              import sys
              from qtsim import QApplication, QMainWindow


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.setWindowTitle("My cool first GUI")


              def main():
                  app = QApplication(sys.argv)
                  window = MainWindow()
                  window.show()
                  sys.exit(app.exec_())


              if __name__ == "__main__":
                  main()
          ''',
          explain="This is the skeleton of every PyQt5 program in the series: app, window, show, event loop, clean exit."),
        E("problem", "Centre the window",
          objective="Compute a centred position with integer division.",
          prompt="""
              Write `centered(screen_w, screen_h, w, h)` returning `(x, y, w, h)` so a w x h window sits in the
              middle of the screen (use // so the pixels are whole numbers). Use it in the constructor of
              MainWindow, which receives the screen size.
          """,
          example_in="centered(1920, 1080, 500, 500)", example_out="(710, 290, 500, 500)",
          starter=r'''
              from qtsim import QMainWindow


              def centered(screen_w, screen_h, w, h):
                  return (0, 0, w, h)


              class MainWindow(QMainWindow):
                  def __init__(self, screen_w, screen_h):
                      super().__init__()
                      self.setWindowTitle("Centred")


              print(centered(1920, 1080, 500, 500))
          ''',
          hints=["x = (screen_w - w) // 2 and y = (screen_h - h) // 2",
                 "In __init__: self.setGeometry(*centered(screen_w, screen_h, 500, 500))"],
          tests=[T(expect=["(710, 290, 500, 500)"]),
                 T(check="centered(1366, 768, 301, 100) == (532, 334, 301, 100)"),
                 T(check="(lambda w: (w.x(), w.y(), w.width()))(MainWindow(1280, 720)) == (390, 110, 500)", name="window uses it")],
          solution=r'''
              from qtsim import QMainWindow


              def centered(screen_w, screen_h, w, h):
                  x = (screen_w - w) // 2
                  y = (screen_h - h) // 2
                  return (x, y, w, h)


              class MainWindow(QMainWindow):
                  def __init__(self, screen_w, screen_h):
                      super().__init__()
                      self.setWindowTitle("Centred")
                      self.setGeometry(*centered(screen_w, screen_h, 500, 500))


              print(centered(1920, 1080, 500, 500))
          ''',
          explain="Half of the leftover space goes on each side. setGeometry needs ints, hence //. The * unpacks the tuple into four arguments."),
        E("challenge", "An icon with a fallback",
          objective="Use QIcon and file paths safely.",
          prompt="""
              Write `pick_icon(path, default="default_icon.png")` that returns path if that file exists, otherwise
              default. In MainWindow's constructor (which receives icon_path) set the window icon to
              `QIcon(pick_icon(icon_path))`.
          """,
          example_in='pick_icon("missing.jpg")', example_out="'default_icon.png'",
          starter=r'''
              import os
              from qtsim import QMainWindow, QIcon

              with open("profile_pic.jpg", "w") as f:   # setup: a pretend image file
                  f.write("pretend this is a picture")


              def pick_icon(path, default="default_icon.png"):
                  return path


              class MainWindow(QMainWindow):
                  def __init__(self, icon_path):
                      super().__init__()


              print(pick_icon("profile_pic.jpg"), pick_icon("missing.jpg"))
          ''',
          hints=["os.path.exists(path) tells you if the file is there.",
                 "return path if os.path.exists(path) else default",
                 "self.setWindowIcon(QIcon(pick_icon(icon_path)))"],
          tests=[T(expect=["profile_pic.jpg default_icon.png"]),
                 T(check="MainWindow('profile_pic.jpg').windowIcon().path() == 'profile_pic.jpg'"),
                 T(check="MainWindow('nope.png').windowIcon().path() == 'default_icon.png'")],
          solution=r'''
              import os
              from qtsim import QMainWindow, QIcon

              with open("profile_pic.jpg", "w") as f:   # setup: a pretend image file
                  f.write("pretend this is a picture")


              def pick_icon(path, default="default_icon.png"):
                  return path if os.path.exists(path) else default


              class MainWindow(QMainWindow):
                  def __init__(self, icon_path):
                      super().__init__()
                      self.setWindowIcon(QIcon(pick_icon(icon_path)))


              print(pick_icon("profile_pic.jpg"), pick_icon("missing.jpg"))
          ''',
          explain="A wrong icon path fails silently in PyQt5, so checking the file first makes the problem visible and gives a sensible default."),
    ],
)

# ---------------------------------------------------------------- 081
lesson(
    81,
    summary="""
        Labels with PyQt5: QLabel (from QtWidgets) displays text or images. In the main window's constructor,
        `label = QLabel("Hello", self)`: the text, then the parent widget (self, the window). The default font is
        tiny, so `from PyQt5.QtGui import QFont` and `label.setFont(QFont("Arial", 40))`. Position and size with
        `label.setGeometry(0, 0, 500, 100)`. `label.setStyleSheet(...)` takes CSS-like properties, each ending in
        a semicolon: color (names, hexadecimal or RGB values from a colour picker), background-color,
        font-weight: bold, font-style: italic, text-decoration: underline. Alignment needs
        `from PyQt5.QtCore import Qt`: `label.setAlignment(Qt.AlignTop)`, AlignBottom, AlignVCenter (vertical),
        AlignRight, AlignHCenter, AlignLeft (horizontal). Combine a horizontal and a vertical flag with the
        bitwise OR operator `|`, e.g. Qt.AlignHCenter | Qt.AlignTop. Qt.AlignCenter is the shortcut for
        AlignHCenter | AlignVCenter.
    """,
    objectives=[
        "Create a QLabel on a window and set its font and geometry",
        "Style a label with CSS-like properties in setStyleSheet",
        "Align text with Qt alignment flags",
        "Combine flags with the | operator",
    ],
    why="""
        Labels are how a GUI talks to the user: titles, instructions, results, errors. Styling and alignment are
        what make an interface readable.
    """,
    terms=["QLabel", "parent widget", "QFont", "setGeometry", "setStyleSheet", "CSS-like property", "hexadecimal colour",
           "Qt", "setAlignment", "flag", "bitwise OR"],
    concepts=[
        C("QLabel(text, parent)", "A widget that shows text (or an image). Passing self makes the window its parent, so it appears inside the window."),
        C("QFont(family, size)", "From PyQt5.QtGui. label.setFont(QFont(\"Arial\", 40)) sets the font family and size."),
        C("Style sheets", "label.setStyleSheet(\"color: #292929; background-color: #6fdcf7; font-weight: bold;\") uses CSS-like properties, each ending with ;"),
        C("Alignment flags", "Qt.AlignTop / AlignVCenter / AlignBottom (vertical), Qt.AlignLeft / AlignHCenter / AlignRight (horizontal)."),
        C("Combining flags", "Flags are numbers with one bit each, so the bitwise OR | combines them: Qt.AlignHCenter | Qt.AlignTop. Qt.AlignCenter = both centres."),
    ],
    examples=[
        X("A styled, centred label", r'''
            import sys
            from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
            from PyQt5.QtGui import QFont
            from PyQt5.QtCore import Qt


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.setGeometry(700, 300, 500, 500)

                    label = QLabel("Hello", self)
                    label.setFont(QFont("Arial", 40))
                    label.setGeometry(0, 0, 500, 100)
                    label.setStyleSheet("color: #292929;"
                                        "background-color: #6fdcf7;"
                                        "font-weight: bold;"
                                        "font-style: italic;"
                                        "text-decoration: underline;")
                    label.setAlignment(Qt.AlignCenter)


            def main():
                app = QApplication(sys.argv)
                window = MainWindow()
                window.show()
                sys.exit(app.exec_())


            if __name__ == "__main__":
                main()
        ''', "Adjacent string literals are joined, so the style sheet is one long string.", desktop="PyQt5"),
        X("Flags are numbers you can combine", r'''
            from qtsim import QMainWindow, QLabel, QFont, Qt

            window = QMainWindow()
            label = QLabel("Hello", window)
            label.setFont(QFont("Arial", 40))
            label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)

            print(label.text(), label.font().family(), label.font().pointSize())
            print(label.alignment() == Qt.AlignHCenter | Qt.AlignTop)
            print(Qt.AlignCenter == Qt.AlignHCenter | Qt.AlignVCenter)
            print(bin(Qt.AlignHCenter), bin(Qt.AlignTop), bin(Qt.AlignHCenter | Qt.AlignTop))
        ''', "Each flag is a different bit, so | merges them without losing either. " + QT_NOTE),
    ],
    syntax=[
        S('label = QLabel("Hello", self)', "Text + parent"),
        S('label.setFont(QFont("Arial", 40))', "Font family and size"),
        S("label.setGeometry(0, 0, 500, 100)", "x, y, width, height inside the window"),
        S('label.setStyleSheet("color: blue; background-color: #6fdcf7;")', "CSS-like styling"),
        S("label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)", "Combine horizontal and vertical"),
        S("label.setAlignment(Qt.AlignCenter)", "Centre both ways"),
    ],
    mistakes=[
        M("Forgetting self as the parent.", "QLabel(\"Hello\") with no parent isn't placed in the window, so you don't see it."),
        M("Missing semicolons between properties.", "\"color: blue background-color: red\" is one invalid property. End each with ;"),
        M("Using + or and to combine flags.", "Use the bitwise OR |. and returns just one of the values."),
        M("Two horizontal flags at once.", "AlignLeft | AlignRight makes no sense; pick one horizontal and one vertical flag."),
        M("Writing background color without the hyphen.", "The property is background-color."),
    ],
    accuracy=[
        "Qt flag values are powers of two (AlignLeft = 1, AlignRight = 2, AlignHCenter = 4, AlignTop = 32, AlignBottom = 64, AlignVCenter = 128), which is why | can combine them.",
        QT_NOTE,
    ],
    guided=[
        G("Align the label horizontally centred and at the bottom. Expected output: `True`.",
          "from qtsim import QLabel, Qt\n\nlabel = QLabel(\"Hello\")\nlabel.setAlignment(Qt.AlignHCenter ___ Qt.AlignBottom)\nprint(label.alignment() == 4 + 64)",
          "from qtsim import QLabel, Qt\n\nlabel = QLabel(\"Hello\")\nlabel.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)\nprint(label.alignment() == 4 + 64)",
          "Which operator combines flags?"),
    ],
    check=[
        Q("predict", "What is printed?", "True", "from qtsim import Qt\nprint(Qt.AlignCenter == Qt.AlignHCenter | Qt.AlignVCenter)"),
        Q("concept", "What does the second argument in QLabel(\"Hello\", self) do?", "It sets the parent widget: the window (self), so the label is displayed inside that window."),
        Q("concept", "Which CSS-like properties make text bold, italic and underlined?", "font-weight: bold; font-style: italic; text-decoration: underline;"),
    ],
    takeaways=[
        "QLabel(text, self) puts a label in the window.",
        "setFont(QFont(family, size)) and setGeometry(x, y, w, h).",
        "setStyleSheet with CSS-like properties ending in ;",
        "setAlignment with Qt flags; combine with |; Qt.AlignCenter for the middle.",
    ],
    cards=[
        Card("syntax", "Create a label saying Hello inside the window and set an Arial 40 font.", 'label = QLabel("Hello", self)\nlabel.setFont(QFont("Arial", 40))'),
        Card("concept", "What does Qt.AlignCenter combine?", "Qt.AlignHCenter | Qt.AlignVCenter: centred horizontally and vertically."),
        Card("predict", "What is printed?", "36", "from qtsim import Qt\nprint(Qt.AlignHCenter | Qt.AlignTop)"),
        Card("debug", "Only the colour is applied, not the background. Why?", "The semicolon after the first property is missing, so the rest isn't read as a separate property.",
             'label.setStyleSheet("color: blue background-color: red;")'),
        Card("explain", "Why can flags be combined with | ?", "Each flag is a different bit (a power of two); OR keeps every bit that's set in either value."),
        Card("apply", "Make a label's text dark grey on a light blue background, in bold.", 'label.setStyleSheet("color: #292929; background-color: #6fdcf7; font-weight: bold;")'),
    ],
    exercises=[
        E("beginner", "Hello, label",
          objective="Create a label with a font and geometry.",
          prompt="""
              In the constructor create `self.label` with the text `Hello` and the window as parent, set its font to
              Arial size 40 and its geometry to (0, 0, 500, 100).
          """,
          example_in="MainWindow().label", example_out="text 'Hello', Arial 40, (0, 0, 500, 100)",
          starter=r'''
              from qtsim import QMainWindow, QLabel, QFont


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.label = QLabel()


              window = MainWindow()
              print(window.label.text())
          ''',
          hints=['self.label = QLabel("Hello", self)', 'self.label.setFont(QFont("Arial", 40)) and self.label.setGeometry(0, 0, 500, 100)'],
          tests=[T(expect=["Hello"]),
                 T(check="(lambda l: (l.font().family(), l.font().pointSize(), l.x(), l.y(), l.width(), l.height()))(MainWindow().label) == ('Arial', 40, 0, 0, 500, 100)"),
                 T(check="(lambda w: w.label.parent() is w)(MainWindow())", name="the window is the parent")],
          solution=r'''
              from qtsim import QMainWindow, QLabel, QFont


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.label = QLabel("Hello", self)
                      self.label.setFont(QFont("Arial", 40))
                      self.label.setGeometry(0, 0, 500, 100)


              window = MainWindow()
              print(window.label.text())
          ''',
          explain="Text and parent go in the constructor; font and geometry are set with methods afterwards."),
        E("intermediate", "Build a style sheet",
          objective="Write CSS-like properties correctly.",
          prompt="""
              Write `label_style(color, background, bold=False, italic=False, underline=False)` that returns a style
              string such as `color: #292929; background-color: #6fdcf7; font-weight: bold;` (properties in that
              order: color, background-color, font-weight, font-style, text-decoration, each followed by `; `,
              with no trailing space at the end).
          """,
          example_in='label_style("blue", "yellow", italic=True)', example_out="'color: blue; background-color: yellow; font-style: italic;'",
          starter=r'''
              def label_style(color, background, bold=False, italic=False, underline=False):
                  return f"color: {color} background-color: {background}"


              print(label_style("#292929", "#6fdcf7", bold=True))
          ''',
          hints=["Collect the parts in a list: [f\"color: {color};\", f\"background-color: {background};\"]",
                 'Append "font-weight: bold;", "font-style: italic;" or "text-decoration: underline;" when the flag is True.',
                 '" ".join(parts)'],
          tests=[T(expect=["color: #292929; background-color: #6fdcf7; font-weight: bold;"]),
                 T(check="label_style('blue', 'yellow', italic=True) == 'color: blue; background-color: yellow; font-style: italic;'"),
                 T(check="label_style('red', 'black', True, True, True) == 'color: red; background-color: black; font-weight: bold; font-style: italic; text-decoration: underline;'"),
                 T(check="label_style('red', 'black') == 'color: red; background-color: black;'")],
          solution=r'''
              def label_style(color, background, bold=False, italic=False, underline=False):
                  parts = [f"color: {color};", f"background-color: {background};"]
                  if bold:
                      parts.append("font-weight: bold;")
                  if italic:
                      parts.append("font-style: italic;")
                  if underline:
                      parts.append("text-decoration: underline;")
                  return " ".join(parts)


              print(label_style("#292929", "#6fdcf7", bold=True))
          ''',
          explain="Each property ends with a semicolon; that's what separates them in a style sheet."),
        E("problem", "Align by name",
          objective="Map words to Qt flags and combine them with |.",
          prompt="""
              Write `align(label, horizontal, vertical)` where horizontal is "left", "center" or "right" and
              vertical is "top", "center" or "bottom". It sets the label's alignment by combining the matching
              flags with |.
          """,
          example_in='align(label, "center", "top")', example_out="label.alignment() == Qt.AlignHCenter | Qt.AlignTop",
          starter=r'''
              from qtsim import QLabel, Qt


              def align(label, horizontal, vertical):
                  label.setAlignment(Qt.AlignCenter)


              label = QLabel("Hello")
              align(label, "center", "top")
              print(label.alignment())
          ''',
          hints=['Use two dictionaries: {"left": Qt.AlignLeft, "center": Qt.AlignHCenter, "right": Qt.AlignRight}',
                 '...and {"top": Qt.AlignTop, "center": Qt.AlignVCenter, "bottom": Qt.AlignBottom}',
                 "label.setAlignment(h[horizontal] | v[vertical])"],
          tests=[T(expect=["36"]),
                 T(check="(lambda l: (align(l, 'right', 'bottom'), l.alignment())[1])(QLabel()) == Qt.AlignRight | Qt.AlignBottom"),
                 T(check="(lambda l: (align(l, 'center', 'center'), l.alignment())[1])(QLabel()) == Qt.AlignCenter"),
                 T(check="(lambda l: (align(l, 'left', 'top'), l.alignment())[1])(QLabel()) == Qt.AlignLeft | Qt.AlignTop")],
          solution=r'''
              from qtsim import QLabel, Qt

              HORIZONTAL = {"left": Qt.AlignLeft, "center": Qt.AlignHCenter, "right": Qt.AlignRight}
              VERTICAL = {"top": Qt.AlignTop, "center": Qt.AlignVCenter, "bottom": Qt.AlignBottom}


              def align(label, horizontal, vertical):
                  label.setAlignment(HORIZONTAL[horizontal] | VERTICAL[vertical])


              label = QLabel("Hello")
              align(label, "center", "top")
              print(label.alignment())
          ''',
          explain="AlignHCenter (4) | AlignTop (32) = 36. Two lookups and one | cover all nine combinations."),
        E("challenge", "Read the flags back",
          objective="Use the bitwise AND & to test which flags are set.",
          prompt="""
              Write `describe(flags)` returning a tuple `(horizontal, vertical)` of words ("left"/"center"/"right",
              "top"/"center"/"bottom") for an alignment value. Test each flag with `flags & Qt.AlignRight` etc.
          """,
          example_in="describe(Qt.AlignHCenter | Qt.AlignTop)", example_out="('center', 'top')",
          starter=r'''
              from qtsim import Qt


              def describe(flags):
                  return ("left", "top")


              print(describe(Qt.AlignHCenter | Qt.AlignTop))
          ''',
          hints=["flags & Qt.AlignRight is non-zero only when that bit is set.",
                 "Check right, then hcenter, else left; check bottom, then vcenter, else top."],
          tests=[T(expect=["('center', 'top')"]),
                 T(check="describe(Qt.AlignCenter) == ('center', 'center') and describe(Qt.AlignRight | Qt.AlignBottom) == ('right', 'bottom')"),
                 T(check="describe(Qt.AlignLeft | Qt.AlignVCenter) == ('left', 'center')")],
          solution=r'''
              from qtsim import Qt


              def describe(flags):
                  if flags & Qt.AlignRight:
                      horizontal = "right"
                  elif flags & Qt.AlignHCenter:
                      horizontal = "center"
                  else:
                      horizontal = "left"
                  if flags & Qt.AlignBottom:
                      vertical = "bottom"
                  elif flags & Qt.AlignVCenter:
                      vertical = "center"
                  else:
                      vertical = "top"
                  return (horizontal, vertical)


              print(describe(Qt.AlignHCenter | Qt.AlignTop))
          ''',
          explain="| combines bits; & tests one bit. Together they let one integer store several independent options."),
    ],
)

# ---------------------------------------------------------------- 082
lesson(
    82,
    summary="""
        Images in PyQt5: the most common approach is to put an image on a label. Import QLabel and, from
        PyQt5.QtGui, QPixmap (loads, manipulates and displays images). Create `label = QLabel(self)` (the window
        is the parent), `label.setGeometry(0, 0, 250, 250)`, then `pixmap = QPixmap("profile_pic.jpg")` (relative
        or absolute path) and `label.setPixmap(pixmap)`. `label.setScaledContents(True)` scales the image to the
        label's size. Positioning tricks use the window's and label's current sizes instead of hard-coded
        numbers: `self.width() - label.width()` moves it to the right edge, `self.height() - label.height()` to
        the bottom, 0 for the left/top; the centre is `(self.width() - label.width()) // 2` and the same for the
        height, using integer division because pixels must be whole numbers.
    """,
    objectives=[
        "Display an image on a label with QPixmap and setPixmap",
        "Scale the image to the label with setScaledContents",
        "Position a label in any corner using width() and height()",
        "Centre a label with integer division",
    ],
    why="""
        Logos, avatars, icons and previews are everywhere in real interfaces. Positioning relative to the window
        size (instead of magic numbers) keeps layouts correct when sizes change.
    """,
    terms=["QPixmap", "setPixmap", "setScaledContents", "width()", "height()", "integer division", "relative path"],
    concepts=[
        C("QPixmap", "From PyQt5.QtGui. QPixmap(\"profile_pic.jpg\") loads an image file."),
        C("Image on a label", "label.setPixmap(pixmap) shows the image on the label; nothing appears until you do this."),
        C("setScaledContents(True)", "Stretches the image to the label's width and height."),
        C("Relative positioning", "self.width() and self.height() are the window's size; label.width() and label.height() the label's. Subtract to reach the right or bottom edge."),
        C("Centring", "(self.width() - label.width()) // 2: half the leftover space; // keeps it a whole number of pixels."),
    ],
    examples=[
        X("An image in the centre of the window", r'''
            import sys
            from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
            from PyQt5.QtGui import QPixmap


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.setGeometry(700, 300, 500, 500)

                    label = QLabel(self)
                    label.setGeometry(0, 0, 250, 250)

                    pixmap = QPixmap("profile_pic.jpg")
                    label.setPixmap(pixmap)
                    label.setScaledContents(True)

                    label.setGeometry((self.width() - label.width()) // 2,
                                      (self.height() - label.height()) // 2,
                                      label.width(),
                                      label.height())


            def main():
                app = QApplication(sys.argv)
                window = MainWindow()
                window.show()
                sys.exit(app.exec_())


            if __name__ == "__main__":
                main()
        ''', "Use your own image file next to main.py.", desktop="PyQt5"),
        X("Corner positions (runs here)", r'''
            from qtsim import QMainWindow, QLabel, QPixmap

            window = QMainWindow()
            window.setGeometry(700, 300, 500, 500)
            label = QLabel(window)
            label.setGeometry(0, 0, 250, 250)
            label.setPixmap(QPixmap("profile_pic.jpg"))
            label.setScaledContents(True)

            corners = {
                "top right": (window.width() - label.width(), 0),
                "bottom right": (window.width() - label.width(), window.height() - label.height()),
                "bottom left": (0, window.height() - label.height()),
                "center": ((window.width() - label.width()) // 2, (window.height() - label.height()) // 2),
            }
            for name, (x, y) in corners.items():
                label.setGeometry(x, y, label.width(), label.height())
                print(f"{name}: x={label.x()}, y={label.y()}")
        ''', "Every position comes from the sizes, so it stays right if you resize the window or label. " + QT_NOTE),
    ],
    syntax=[
        S("from PyQt5.QtGui import QPixmap", "Import"),
        S('pixmap = QPixmap("profile_pic.jpg")', "Load an image"),
        S("label.setPixmap(pixmap)", "Show it on a label"),
        S("label.setScaledContents(True)", "Scale to the label size"),
        S("self.width() - label.width()", "x for the right edge"),
        S("(self.height() - label.height()) // 2", "y for the vertical centre"),
    ],
    mistakes=[
        M("Creating the QPixmap but never calling setPixmap.", "The label stays empty."),
        M("Using / instead of //.", "setGeometry needs whole numbers; / gives a float such as 125.0, which raises TypeError."),
        M("Hard-coding the label size twice.", "If you change one, the other is wrong. Use label.width() and label.height()."),
        M("Forgetting setScaledContents(True).", "A big picture is cropped to the label instead of shrinking to fit."),
    ],
    accuracy=[
        "A wrong image path doesn't raise an error; you just see nothing. QPixmap(path).isNull() is True when loading failed.",
        "setScaledContents stretches the image to the label even if that changes its proportions.",
        QT_NOTE,
    ],
    guided=[
        G("Put the 250 x 250 label in the bottom-right corner of the 500 x 500 window. Expected output: `250 250`.",
          "from qtsim import QMainWindow, QLabel\n\nwindow = QMainWindow()\nwindow.setGeometry(700, 300, 500, 500)\nlabel = QLabel(window)\nlabel.setGeometry(0, 0, 250, 250)\n\nlabel.setGeometry(window.width() - label.width(), ___, label.width(), label.height())\nprint(label.x(), label.y())",
          "from qtsim import QMainWindow, QLabel\n\nwindow = QMainWindow()\nwindow.setGeometry(700, 300, 500, 500)\nlabel = QLabel(window)\nlabel.setGeometry(0, 0, 250, 250)\n\nlabel.setGeometry(window.width() - label.width(), window.height() - label.height(), label.width(), label.height())\nprint(label.x(), label.y())",
          "Same idea as the x value, but with the heights."),
    ],
    check=[
        Q("predict", "What is printed?", "125 125", "window_w, window_h = 500, 500\nlabel_w, label_h = 250, 250\nprint((window_w - label_w) // 2, (window_h - label_h) // 2)"),
        Q("concept", "You created pixmap = QPixmap(\"pic.jpg\") but the label is empty. What's missing?", "label.setPixmap(pixmap): the pixmap must be added to the label."),
        Q("concept", "Why use // when centring the label?", "Pixel coordinates must be whole numbers (ints); // does integer division."),
    ],
    takeaways=[
        "QPixmap loads an image; label.setPixmap shows it.",
        "setScaledContents(True) fits it to the label.",
        "Use self.width()/height() and label.width()/height() to position.",
        "Centre with (window - label) // 2.",
    ],
    cards=[
        Card("syntax", "Show image.png on label, scaled to fit.", 'label.setPixmap(QPixmap("image.png"))\nlabel.setScaledContents(True)'),
        Card("concept", "What does the QPixmap class do?", "Handles images: it loads, manipulates and displays them (e.g. on a label)."),
        Card("predict", "What is printed?", "300", "window_w, label_w = 800, 500\nprint(window_w - label_w)"),
        Card("debug", "TypeError: setGeometry() needs whole numbers. Why?", "The / operator produced a float. Use // for pixel positions.",
             "label.setGeometry((self.width() - label.width()) / 2, 0, 250, 250)"),
        Card("explain", "Why compute positions from self.width() instead of typing 250?", "It stays correct when the window or label size changes; there's only one place to edit."),
        Card("apply", "Place the label in the bottom-left corner.", "label.setGeometry(0, self.height() - label.height(), label.width(), label.height())"),
    ],
    exercises=[
        E("beginner", "Show a picture",
          objective="Put an image on a label and scale it.",
          prompt="""
              Create `self.label` (parent: the window) with geometry (0, 0, 250, 250), load `profile_pic.jpg` into a
              QPixmap, set it on the label and turn on scaled contents.
          """,
          example_in="MainWindow().label", example_out="250 x 250 label showing profile_pic.jpg, scaled",
          starter=r'''
              from qtsim import QMainWindow, QLabel, QPixmap


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.setGeometry(700, 300, 500, 500)
                      self.label = QLabel(self)
          ''',
          hints=['self.label.setGeometry(0, 0, 250, 250) and pixmap = QPixmap("profile_pic.jpg")',
                 "self.label.setPixmap(pixmap) and self.label.setScaledContents(True)"],
          tests=[T(check="MainWindow().label.pixmap() is not None and MainWindow().label.pixmap().path() == 'profile_pic.jpg'", name="image set"),
                 T(check="MainWindow().label.hasScaledContents()", name="scaled"),
                 T(check="(lambda l: (l.width(), l.height()))(MainWindow().label) == (250, 250)")],
          solution=r'''
              from qtsim import QMainWindow, QLabel, QPixmap


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.setGeometry(700, 300, 500, 500)
                      self.label = QLabel(self)
                      self.label.setGeometry(0, 0, 250, 250)
                      pixmap = QPixmap("profile_pic.jpg")
                      self.label.setPixmap(pixmap)
                      self.label.setScaledContents(True)
          ''',
          explain="The pixmap holds the image; the label displays it; scaled contents fits it to the 250 x 250 box."),
        E("intermediate", "Corner calculator",
          objective="Compute positions from window and label sizes.",
          prompt="""
              Write `corner_position(corner, win_w, win_h, label_w, label_h)` returning (x, y) for "top left",
              "top right", "bottom left", "bottom right" and "center".
          """,
          example_in='corner_position("bottom right", 500, 500, 250, 250)', example_out="(250, 250)",
          starter=r'''
              def corner_position(corner, win_w, win_h, label_w, label_h):
                  return (0, 0)


              print(corner_position("bottom right", 500, 500, 250, 250))
          ''',
          hints=["right edge: win_w - label_w; bottom edge: win_h - label_h",
                 "center: ((win_w - label_w) // 2, (win_h - label_h) // 2)"],
          tests=[T(expect=["(250, 250)"]),
                 T(check="corner_position('top left', 500, 400, 100, 50) == (0, 0) and corner_position('top right', 500, 400, 100, 50) == (400, 0)"),
                 T(check="corner_position('bottom left', 500, 400, 100, 50) == (0, 350) and corner_position('center', 500, 400, 101, 51) == (199, 174)")],
          solution=r'''
              def corner_position(corner, win_w, win_h, label_w, label_h):
                  right = win_w - label_w
                  bottom = win_h - label_h
                  positions = {
                      "top left": (0, 0),
                      "top right": (right, 0),
                      "bottom left": (0, bottom),
                      "bottom right": (right, bottom),
                      "center": (right // 2, bottom // 2),
                  }
                  return positions[corner]


              print(corner_position("bottom right", 500, 500, 250, 250))
          ''',
          explain="The leftover space (window minus label) is all you need: all of it for right/bottom, half of it for the centre."),
        E("problem", "Centre the picture",
          objective="Use self.width(), label.width() and // inside a window class.",
          prompt="""
              After creating the 250 x 250 label, move it to the exact centre of the window using self.width(),
              self.height(), label.width() and label.height() (no hard-coded 125s). The window size is a parameter.
          """,
          example_in="MainWindow(500, 500).label", example_out="x=125, y=125",
          starter=r'''
              from qtsim import QMainWindow, QLabel, QPixmap


              class MainWindow(QMainWindow):
                  def __init__(self, w, h):
                      super().__init__()
                      self.setGeometry(700, 300, w, h)
                      self.label = QLabel(self)
                      self.label.setGeometry(0, 0, 250, 250)
                      self.label.setPixmap(QPixmap("profile_pic.jpg"))
                      self.label.setScaledContents(True)


              window = MainWindow(500, 500)
              print(window.label.x(), window.label.y())
          ''',
          hints=["x = (self.width() - self.label.width()) // 2",
                 "self.label.setGeometry(x, y, self.label.width(), self.label.height())"],
          tests=[T(expect=["125 125"]),
                 T(check="(lambda w: (w.label.x(), w.label.y(), w.label.width()))(MainWindow(801, 600)) == (275, 175, 250)")],
          solution=r'''
              from qtsim import QMainWindow, QLabel, QPixmap


              class MainWindow(QMainWindow):
                  def __init__(self, w, h):
                      super().__init__()
                      self.setGeometry(700, 300, w, h)
                      self.label = QLabel(self)
                      self.label.setGeometry(0, 0, 250, 250)
                      self.label.setPixmap(QPixmap("profile_pic.jpg"))
                      self.label.setScaledContents(True)

                      x = (self.width() - self.label.width()) // 2
                      y = (self.height() - self.label.height()) // 2
                      self.label.setGeometry(x, y, self.label.width(), self.label.height())


              window = MainWindow(500, 500)
              print(window.label.x(), window.label.y())
          ''',
          explain="Because the position is computed, the same code centres the picture in a 500 x 500 or an 801 x 600 window."),
        E("challenge", "Fit without stretching",
          objective="Keep an image's proportions when it must fit in a box.",
          prompt="""
              setScaledContents stretches images. Write `fit(img_w, img_h, box_w, box_h)` returning the largest
              (w, h) with the image's proportions that fits inside the box (whole pixels, rounded down), then
              `centered_box(img_w, img_h, box_w, box_h)` returning (x, y, w, h) that centres the fitted image in
              the box.
          """,
          example_in="fit(1000, 500, 250, 250)", example_out="(250, 125)",
          starter=r'''
              def fit(img_w, img_h, box_w, box_h):
                  return (box_w, box_h)


              def centered_box(img_w, img_h, box_w, box_h):
                  return (0, 0, box_w, box_h)


              print(fit(1000, 500, 250, 250))
              print(centered_box(1000, 500, 250, 250))
          ''',
          hints=["scale = min(box_w / img_w, box_h / img_h)",
                 "w = int(img_w * scale), h = int(img_h * scale)",
                 "x = (box_w - w) // 2, y = (box_h - h) // 2"],
          tests=[T(expect=["(250, 125)", "(0, 62, 250, 125)"]),
                 T(check="fit(300, 600, 250, 250) == (125, 250) and fit(100, 100, 250, 400) == (250, 250)"),
                 T(check="centered_box(300, 600, 250, 250) == (62, 0, 125, 250)")],
          solution=r'''
              def fit(img_w, img_h, box_w, box_h):
                  scale = min(box_w / img_w, box_h / img_h)
                  return (int(img_w * scale), int(img_h * scale))


              def centered_box(img_w, img_h, box_w, box_h):
                  w, h = fit(img_w, img_h, box_w, box_h)
                  return ((box_w - w) // 2, (box_h - h) // 2, w, h)


              print(fit(1000, 500, 250, 250))
              print(centered_box(1000, 500, 250, 250))
          ''',
          explain="The smaller of the two scale factors is the one that makes the image fit; the centring formula is the same one used for the label in the video."),
    ],
)

# ---------------------------------------------------------------- 083
lesson(
    83,
    summary="""
        Layout managers in PyQt5: vertical, horizontal and grid. Imports: QLabel, QWidget, QVBoxLayout,
        QHBoxLayout and QGridLayout (layout managers aren't widgets). A common practice is an initUI method,
        called from the constructor, that holds all user-interface code. A QMainWindow has its own structure, so
        you can't add a layout to it directly: create a generic `central_widget = QWidget()`, call
        `self.setCentralWidget(central_widget)`, add the layout to the central widget, and the central widget is
        displayed in the window. Five labels with background colours (red, yellow, green, blue, purple) overlap
        until you use a layout: `vbox = QVBoxLayout()`, `vbox.addWidget(label1)` ... `label5`, then
        `central_widget.setLayout(vbox)` arranges them vertically. QHBoxLayout arranges them horizontally.
        QGridLayout's addWidget also takes a row and a column, both starting at 0: label1 (0, 0), label2 (0, 1),
        label3 (1, 0), label4 (1, 1), label5 (1, 2), or (2, 2) to put it in a third row.
    """,
    objectives=[
        "Organise UI code in an initUI method",
        "Use a central widget to hold a layout in a QMainWindow",
        "Arrange widgets with QVBoxLayout and QHBoxLayout",
        "Place widgets in rows and columns with QGridLayout",
    ],
    why="""
        Layout managers resize and arrange widgets for you, so interfaces don't overlap and adapt to the window
        size. Almost every real GUI uses them instead of fixed coordinates.
    """,
    terms=["layout manager", "initUI", "central widget", "QWidget", "setCentralWidget", "QVBoxLayout", "QHBoxLayout",
           "QGridLayout", "addWidget", "setLayout", "row", "column"],
    concepts=[
        C("initUI", "A method called from __init__ that contains all the user-interface code, keeping the class organised."),
        C("Central widget", "QMainWindow can't take a layout directly. Create QWidget(), set it with self.setCentralWidget(...), and give the layout to that widget."),
        C("QVBoxLayout / QHBoxLayout", "addWidget(w) stacks widgets vertically / places them side by side, in the order you add them."),
        C("QGridLayout", "addWidget(w, row, column) with rows and columns starting at 0."),
        C("setLayout", "central_widget.setLayout(layout) is the last step: it applies the arrangement."),
    ],
    examples=[
        X("Five coloured labels in a grid", r'''
            import sys
            from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QWidget,
                                         QVBoxLayout, QHBoxLayout, QGridLayout)


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.setGeometry(700, 300, 500, 500)
                    self.initUI()

                def initUI(self):
                    central_widget = QWidget()
                    self.setCentralWidget(central_widget)

                    label1 = QLabel("#1", self)
                    label2 = QLabel("#2", self)
                    label3 = QLabel("#3", self)
                    label4 = QLabel("#4", self)
                    label5 = QLabel("#5", self)

                    label1.setStyleSheet("background-color: red;")
                    label2.setStyleSheet("background-color: yellow;")
                    label3.setStyleSheet("background-color: green;")
                    label4.setStyleSheet("background-color: blue;")
                    label5.setStyleSheet("background-color: purple;")

                    grid = QGridLayout()
                    grid.addWidget(label1, 0, 0)
                    grid.addWidget(label2, 0, 1)
                    grid.addWidget(label3, 1, 0)
                    grid.addWidget(label4, 1, 1)
                    grid.addWidget(label5, 2, 2)

                    central_widget.setLayout(grid)


            def main():
                app = QApplication(sys.argv)
                window = MainWindow()
                window.show()
                sys.exit(app.exec_())


            if __name__ == "__main__":
                main()
        ''', "Swap QGridLayout for QVBoxLayout or QHBoxLayout (and drop the row/column numbers) to compare.", desktop="PyQt5"),
        X("Inspecting a layout (runs here)", r'''
            from qtsim import QMainWindow, QWidget, QLabel, QVBoxLayout, QGridLayout

            window = QMainWindow()
            central_widget = QWidget()
            window.setCentralWidget(central_widget)

            labels = [QLabel(f"#{n}", window) for n in range(1, 6)]
            vbox = QVBoxLayout()
            for label in labels:
                vbox.addWidget(label)
            central_widget.setLayout(vbox)

            layout = window.centralWidget().layout()
            print(type(layout).__name__, layout.count())
            print([layout.itemAt(i).widget().text() for i in range(layout.count())])

            grid = QGridLayout()
            for label, (row, col) in zip(labels, [(0, 0), (0, 1), (1, 0), (1, 1), (2, 2)]):
                grid.addWidget(label, row, col)
            print([grid.getItemPosition(i)[:2] for i in range(grid.count())])
        ''', "count(), itemAt(i).widget() and getItemPosition(i) are real PyQt5 methods for inspecting layouts. " + QT_NOTE),
    ],
    syntax=[
        S("central_widget = QWidget()\nself.setCentralWidget(central_widget)", "Central widget"),
        S("vbox = QVBoxLayout()", "Vertical layout (QHBoxLayout for horizontal)"),
        S("vbox.addWidget(label1)", "Add a widget"),
        S("grid.addWidget(label5, 2, 2)", "Grid: row 2, column 2"),
        S("central_widget.setLayout(vbox)", "Apply the layout"),
    ],
    mistakes=[
        M("Calling self.setLayout(vbox) on the QMainWindow.", "Main windows already have a layout; use a central widget and set the layout on it."),
        M("Forgetting setLayout.", "Widgets are added to the layout object, but the layout is never applied, so they still overlap."),
        M("Counting rows and columns from 1.", "Grid rows and columns start at 0."),
        M("Putting all the UI code in __init__.", "It works but gets messy fast; an initUI method keeps it organised."),
    ],
    accuracy=[
        "Layouts can be nested: vbox.addLayout(hbox) puts a row of buttons under a label (the stopwatch in lesson 90 does this).",
        "QWidget-based windows (not QMainWindow) can call self.setLayout directly, as the clock and stopwatch lessons do.",
        QT_NOTE,
    ],
    guided=[
        G("Apply the vertical layout to the central widget. Expected output: `3`.",
          "from qtsim import QMainWindow, QWidget, QLabel, QVBoxLayout\n\nwindow = QMainWindow()\ncentral_widget = QWidget()\nwindow.setCentralWidget(central_widget)\n\nvbox = QVBoxLayout()\nfor text in [\"#1\", \"#2\", \"#3\"]:\n    vbox.addWidget(QLabel(text, window))\ncentral_widget.___(vbox)\n\nprint(window.centralWidget().layout().count())",
          "from qtsim import QMainWindow, QWidget, QLabel, QVBoxLayout\n\nwindow = QMainWindow()\ncentral_widget = QWidget()\nwindow.setCentralWidget(central_widget)\n\nvbox = QVBoxLayout()\nfor text in [\"#1\", \"#2\", \"#3\"]:\n    vbox.addWidget(QLabel(text, window))\ncentral_widget.setLayout(vbox)\n\nprint(window.centralWidget().layout().count())",
          "Which method gives a widget its layout?"),
    ],
    check=[
        Q("concept", "Why do we need a central widget to use a layout in a QMainWindow?", "A main window has its own built-in structure that isn't compatible with layout managers; you set the layout on a generic QWidget and make that the central widget."),
        Q("concept", "In a QGridLayout, where does grid.addWidget(label, 1, 0) put the label?", "Second row, first column (rows and columns start at 0)."),
        Q("predict", "What is printed?", "(1, 2)", "from qtsim import QGridLayout, QLabel\ngrid = QGridLayout()\ngrid.addWidget(QLabel('#1'), 0, 0)\ngrid.addWidget(QLabel('#5'), 1, 2)\nprint(grid.getItemPosition(1)[:2])"),
    ],
    takeaways=[
        "Main windows need a central widget to hold a layout.",
        "QVBoxLayout stacks, QHBoxLayout lines up, QGridLayout uses (row, column) from 0.",
        "addWidget for each widget, then setLayout.",
        "Keep UI code in an initUI method.",
    ],
    cards=[
        Card("syntax", "Give a QMainWindow a vertical layout.", "central_widget = QWidget()\nself.setCentralWidget(central_widget)\nvbox = QVBoxLayout()\n# vbox.addWidget(...)\ncentral_widget.setLayout(vbox)"),
        Card("concept", "Difference between QVBoxLayout and QHBoxLayout?", "QVBoxLayout arranges widgets vertically (a column); QHBoxLayout horizontally (a row)."),
        Card("predict", "What is printed?", "QHBoxLayout 2", "from qtsim import QWidget, QHBoxLayout, QLabel\nw = QWidget()\nh = QHBoxLayout()\nh.addWidget(QLabel('a'))\nh.addWidget(QLabel('b'))\nw.setLayout(h)\nprint(type(w.layout()).__name__, w.layout().count())"),
        Card("debug", "The labels still overlap after adding them to vbox. What's missing?", "central_widget.setLayout(vbox): the layout was never applied."),
        Card("explain", "Why put UI code in an initUI method?", "It keeps the constructor short and all interface code in one organised place, a common PyQt5 practice."),
        Card("apply", "Put label5 in the third row, third column of a grid.", "grid.addWidget(label5, 2, 2)"),
    ],
    exercises=[
        E("beginner", "Stack five labels",
          objective="Use a central widget and a QVBoxLayout.",
          prompt="""
              In initUI create a central widget, set it on the window, create labels "#1" to "#5" (store them in
              `self.labels`), add them to a QVBoxLayout and apply it to the central widget.
          """,
          example_in="MainWindow()", example_out="central widget with a QVBoxLayout of 5 labels",
          starter=r'''
              from qtsim import QMainWindow, QWidget, QLabel, QVBoxLayout


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.initUI()

                  def initUI(self):
                      self.labels = [QLabel(f"#{n}", self) for n in range(1, 6)]


              window = MainWindow()
          ''',
          hints=["central_widget = QWidget() and self.setCentralWidget(central_widget)",
                 "vbox = QVBoxLayout(); for label in self.labels: vbox.addWidget(label)",
                 "central_widget.setLayout(vbox)"],
          tests=[T(check="isinstance(MainWindow().centralWidget().layout(), QVBoxLayout)", name="vertical layout on the central widget"),
                 T(check="(lambda lay: [lay.itemAt(i).widget().text() for i in range(lay.count())])(MainWindow().centralWidget().layout()) == ['#1', '#2', '#3', '#4', '#5']")],
          solution=r'''
              from qtsim import QMainWindow, QWidget, QLabel, QVBoxLayout


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.initUI()

                  def initUI(self):
                      central_widget = QWidget()
                      self.setCentralWidget(central_widget)

                      self.labels = [QLabel(f"#{n}", self) for n in range(1, 6)]

                      vbox = QVBoxLayout()
                      for label in self.labels:
                          vbox.addWidget(label)
                      central_widget.setLayout(vbox)


              window = MainWindow()
          ''',
          explain="The layout lives on the central widget, which the window displays."),
        E("intermediate", "Colourful row",
          objective="Use QHBoxLayout and style sheets together.",
          prompt="""
              Give the labels the video's background colours in order (red, yellow, green, blue, purple) using
              `setStyleSheet("background-color: <colour>;")`, and arrange them horizontally.
          """,
          example_in="MainWindow()", example_out="QHBoxLayout: red, yellow, green, blue, purple",
          starter=r'''
              from qtsim import QMainWindow, QWidget, QLabel, QHBoxLayout

              COLORS = ["red", "yellow", "green", "blue", "purple"]


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.initUI()

                  def initUI(self):
                      central_widget = QWidget()
                      self.setCentralWidget(central_widget)
                      self.labels = [QLabel(f"#{n}", self) for n in range(1, 6)]
          ''',
          hints=['for label, color in zip(self.labels, COLORS): label.setStyleSheet(f"background-color: {color};")',
                 "hbox = QHBoxLayout(), addWidget each label, central_widget.setLayout(hbox)"],
          tests=[T(check="[l.styleSheet() for l in MainWindow().labels] == ['background-color: red;', 'background-color: yellow;', 'background-color: green;', 'background-color: blue;', 'background-color: purple;']"),
                 T(check="isinstance(MainWindow().centralWidget().layout(), QHBoxLayout) and MainWindow().centralWidget().layout().count() == 5")],
          solution=r'''
              from qtsim import QMainWindow, QWidget, QLabel, QHBoxLayout

              COLORS = ["red", "yellow", "green", "blue", "purple"]


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.initUI()

                  def initUI(self):
                      central_widget = QWidget()
                      self.setCentralWidget(central_widget)
                      self.labels = [QLabel(f"#{n}", self) for n in range(1, 6)]

                      hbox = QHBoxLayout()
                      for label, color in zip(self.labels, COLORS):
                          label.setStyleSheet(f"background-color: {color};")
                          hbox.addWidget(label)
                      central_widget.setLayout(hbox)
          ''',
          explain="zip pairs each label with its colour; swapping QVBoxLayout for QHBoxLayout is all it takes to change direction."),
        E("problem", "The video's grid",
          objective="Place widgets by row and column.",
          prompt="""
              Arrange the labels in a QGridLayout exactly like the end of the video: #1 (0, 0), #2 (0, 1),
              #3 (1, 0), #4 (1, 1), #5 (2, 2).
          """,
          example_in="MainWindow()", example_out="positions [(0, 0), (0, 1), (1, 0), (1, 1), (2, 2)]",
          starter=r'''
              from qtsim import QMainWindow, QWidget, QLabel, QGridLayout


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.initUI()

                  def initUI(self):
                      central_widget = QWidget()
                      self.setCentralWidget(central_widget)
                      self.labels = [QLabel(f"#{n}", self) for n in range(1, 6)]
                      grid = QGridLayout()
                      central_widget.setLayout(grid)
          ''',
          hints=["grid.addWidget(self.labels[0], 0, 0) and so on.", "Label #5 is self.labels[4], at row 2, column 2."],
          tests=[T(check="(lambda g: [(g.itemAt(i).widget().text(), g.getItemPosition(i)[:2]) for i in range(g.count())])(MainWindow().centralWidget().layout()) == [('#1', (0, 0)), ('#2', (0, 1)), ('#3', (1, 0)), ('#4', (1, 1)), ('#5', (2, 2))]")],
          solution=r'''
              from qtsim import QMainWindow, QWidget, QLabel, QGridLayout


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.initUI()

                  def initUI(self):
                      central_widget = QWidget()
                      self.setCentralWidget(central_widget)
                      self.labels = [QLabel(f"#{n}", self) for n in range(1, 6)]
                      grid = QGridLayout()
                      grid.addWidget(self.labels[0], 0, 0)
                      grid.addWidget(self.labels[1], 0, 1)
                      grid.addWidget(self.labels[2], 1, 0)
                      grid.addWidget(self.labels[3], 1, 1)
                      grid.addWidget(self.labels[4], 2, 2)
                      central_widget.setLayout(grid)
          ''',
          explain="The two extra arguments of addWidget are the row and column, counted from 0."),
        E("challenge", "Auto-fill a grid",
          objective="Compute grid positions with // and %.",
          prompt="""
              Write `grid_positions(n, columns)` returning a list of (row, column) for n widgets filled left to
              right, top to bottom. Then make `build_grid(widgets, columns)` return a QGridLayout with each widget
              added at its position.
          """,
          example_in="grid_positions(5, 2)", example_out="[(0, 0), (0, 1), (1, 0), (1, 1), (2, 0)]",
          starter=r'''
              from qtsim import QLabel, QGridLayout


              def grid_positions(n, columns):
                  return []


              def build_grid(widgets, columns):
                  grid = QGridLayout()
                  return grid


              print(grid_positions(5, 2))
          ''',
          hints=["Widget number i goes to row i // columns and column i % columns.",
                 "for widget, (row, col) in zip(widgets, grid_positions(len(widgets), columns)): grid.addWidget(widget, row, col)"],
          tests=[T(expect=["[(0, 0), (0, 1), (1, 0), (1, 1), (2, 0)]"]),
                 T(check="grid_positions(7, 3) == [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0)] and grid_positions(0, 3) == []"),
                 T(check="(lambda g: [g.getItemPosition(i)[:2] for i in range(g.count())])(build_grid([QLabel(str(i)) for i in range(4)], 3)) == [(0, 0), (0, 1), (0, 2), (1, 0)]")],
          solution=r'''
              from qtsim import QLabel, QGridLayout


              def grid_positions(n, columns):
                  return [(i // columns, i % columns) for i in range(n)]


              def build_grid(widgets, columns):
                  grid = QGridLayout()
                  for widget, (row, col) in zip(widgets, grid_positions(len(widgets), columns)):
                      grid.addWidget(widget, row, col)
                  return grid


              print(grid_positions(5, 2))
          ''',
          explain="Integer division counts full rows; the remainder is the position within the row. Useful for keypads and calculators."),
    ],
)

# ---------------------------------------------------------------- 084
lesson(
    84,
    summary="""
        Push buttons in PyQt5 (QPushButton, plus QLabel). In the window, `self.button = QPushButton("Click me!",
        self)`, `self.button.setGeometry(150, 200, 200, 100)` and `setStyleSheet("font-size: 30px;")`. To make it
        do something, define a method such as on_click(self) and connect a signal to a slot:
        `self.button.clicked.connect(self.on_click)`. A signal is emitted when a widget is interacted with
        (clicked); the slot is the action performed. Created without self, `button` is a local variable of
        initUI, so on_click can't see it and the program crashes; prefix it with self so it belongs to the
        window (and create widgets in the constructor, styling them in initUI). In on_click you can change the
        button (`self.button.setText("Clicked!")`, `self.button.setDisabled(True)`) or another widget:
        `self.label = QLabel("Hello", self)` changes to `self.label.setText("Goodbye")`.
    """,
    objectives=[
        "Create and style a QPushButton",
        "Connect the clicked signal to a slot method",
        "Explain why widgets need the self. prefix",
        "Change text, disable buttons and update other widgets from a slot",
    ],
    why="""
        Signals and slots are how every PyQt5 app reacts to the user. The same idea (events and handlers) appears in
        web pages, games and mobile apps.
    """,
    terms=["QPushButton", "signal", "slot", "clicked", "connect", "local variable", "instance attribute", "setText",
           "setDisabled"],
    concepts=[
        C("Signal", "Emitted when the user interacts with a widget, e.g. button.clicked."),
        C("Slot", "The function or method that runs in response: button.clicked.connect(self.on_click). Pass the method without parentheses."),
        C("self.button vs button", "Without self the button is a local variable of the method that created it; other methods (the slot) can't reach it. self.button makes it an attribute of the window."),
        C("Changing widgets", "Inside a slot, self.button.setText(...), self.button.setDisabled(True) or self.label.setText(...) update the interface."),
    ],
    examples=[
        X("Click to say goodbye", r'''
            import sys
            from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.setGeometry(700, 300, 500, 500)
                    self.button = QPushButton("Click me!", self)
                    self.label = QLabel("Hello", self)
                    self.initUI()

                def initUI(self):
                    self.button.setGeometry(150, 200, 200, 100)
                    self.button.setStyleSheet("font-size: 30px;")
                    self.button.clicked.connect(self.on_click)

                    self.label.setGeometry(150, 300, 200, 100)
                    self.label.setStyleSheet("font-size: 50px;")

                def on_click(self):
                    print("Button clicked!")
                    self.button.setText("Clicked!")
                    self.button.setDisabled(True)
                    self.label.setText("Goodbye")


            def main():
                app = QApplication(sys.argv)
                window = MainWindow()
                window.show()
                sys.exit(app.exec_())


            if __name__ == "__main__":
                main()
        ''', "Click the button: it prints, changes its text, disables itself and changes the label.", desktop="PyQt5"),
        X("Simulated clicks (runs here)", r'''
            from qtsim import QMainWindow, QPushButton, QLabel


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.button = QPushButton("Click me!", self)
                    self.label = QLabel("Hello", self)
                    self.button.clicked.connect(self.on_click)

                def on_click(self):
                    print("Button clicked!")
                    self.button.setText("Clicked!")
                    self.button.setDisabled(True)
                    self.label.setText("Goodbye")


            window = MainWindow()
            window.button.click()          # simulates the user clicking
            print(window.button.text(), window.label.text(), window.button.isEnabled())
            window.button.click()          # disabled: nothing happens
        ''', "click() emits the clicked signal, which calls the connected slot. The second click is ignored because the button is disabled. " + QT_NOTE),
    ],
    syntax=[
        S('self.button = QPushButton("Click me!", self)', "Create a button in the window"),
        S("self.button.clicked.connect(self.on_click)", "Connect signal to slot"),
        S("def on_click(self):", "The slot method"),
        S('self.button.setText("Clicked!")', "Change the text"),
        S("self.button.setDisabled(True)", "Disable it"),
    ],
    mistakes=[
        M("Writing connect(self.on_click()).", "That calls on_click immediately and connects its return value (None). Pass the method itself: connect(self.on_click).",
          "self.button.clicked.connect(self.on_click())"),
        M("Creating the button without self.", "on_click can't access a local variable of another method: NameError when clicked."),
        M("Forgetting connect entirely.", "The button looks fine but clicking does nothing."),
        M("Misspelling the signal.", "It's clicked (past tense), not click or onClick."),
    ],
    accuracy=[
        "The video's own habit (not a rule): create widgets in the constructor and style/position them in initUI.",
        "A slot can be any callable, including a lambda: self.button.clicked.connect(lambda: print(\"hi\")).",
        QT_NOTE,
    ],
    guided=[
        G("Connect the button so clicking prints `Button clicked!`.",
          'from qtsim import QPushButton\n\n\ndef on_click():\n    print("Button clicked!")\n\n\nbutton = QPushButton("Click me!")\nbutton.clicked.___(on_click)\nbutton.click()',
          'from qtsim import QPushButton\n\n\ndef on_click():\n    print("Button clicked!")\n\n\nbutton = QPushButton("Click me!")\nbutton.clicked.connect(on_click)\nbutton.click()',
          "Signals have a method that attaches a slot."),
    ],
    check=[
        Q("predict", "What is printed?", "Clicked!", 'from qtsim import QPushButton\nb = QPushButton("Click me!")\nb.clicked.connect(lambda: b.setText("Clicked!"))\nb.click()\nprint(b.text())'),
        Q("concept", "What are a signal and a slot?", "A signal is emitted when a widget is interacted with (e.g. clicked); a slot is the function/method connected to it that performs an action in response."),
        Q("concept", "Why does on_click crash when the button was created as `button = QPushButton(...)` in initUI?", "button is a local variable of initUI, so on_click can't access it. Use self.button so it belongs to the window object."),
    ],
    takeaways=[
        "QPushButton(text, self) creates a button.",
        "button.clicked.connect(self.method): no parentheses.",
        "Prefix widgets with self. so every method can use them.",
        "Slots can change any widget: setText, setDisabled...",
    ],
    cards=[
        Card("syntax", "Run self.on_click when self.button is clicked.", "self.button.clicked.connect(self.on_click)"),
        Card("concept", "What is a slot?", "The function or method connected to a signal; it runs when the signal is emitted."),
        Card("predict", "What is printed?", "False", 'from qtsim import QPushButton\nb = QPushButton("Go")\nb.clicked.connect(lambda: b.setDisabled(True))\nb.click()\nprint(b.isEnabled())'),
        Card("debug", "on_click runs once when the window opens, never on clicks. Why?", "connect(self.on_click()) calls the method immediately. Remove the parentheses.",
             "self.button.clicked.connect(self.on_click())"),
        Card("explain", "Why prefix widgets with self.?", "It makes them attributes of the window, reachable from every method (like the slot), not local variables of one method."),
        Card("apply", "When clicked, the button should change a label to Goodbye.", 'def on_click(self):\n    self.label.setText("Goodbye")'),
    ],
    exercises=[
        E("beginner", "Make it clickable",
          objective="Connect a signal to a slot.",
          prompt="""
              Connect the button's clicked signal to on_click so clicking prints `Button clicked!`.
          """,
          example_in="window.button.click()", example_out="Button clicked!",
          starter=r'''
              from qtsim import QMainWindow, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.button = QPushButton("Click me!", self)
                      self.initUI()

                  def initUI(self):
                      self.button.setGeometry(150, 200, 200, 100)
                      self.button.setStyleSheet("font-size: 30px;")

                  def on_click(self):
                      print("Button clicked!")


              window = MainWindow()
              window.button.click()   # simulate a click
          ''',
          hints=["In initUI: self.button.clicked.connect(...)", "Pass self.on_click without parentheses."],
          tests=[T(expect=["Button clicked!"]),
                 T(check="len(MainWindow().button.clicked._slots) == 1", name="connected exactly once")],
          solution=r'''
              from qtsim import QMainWindow, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.button = QPushButton("Click me!", self)
                      self.initUI()

                  def initUI(self):
                      self.button.setGeometry(150, 200, 200, 100)
                      self.button.setStyleSheet("font-size: 30px;")
                      self.button.clicked.connect(self.on_click)

                  def on_click(self):
                      print("Button clicked!")


              window = MainWindow()
              window.button.click()   # simulate a click
          ''',
          explain="clicked is the signal, on_click the slot; connect links them."),
        E("intermediate", "The missing self",
          objective="Fix a local-variable bug in a window class.",
          prompt="""
              Clicking crashes with NameError because `button` is local to initUI. Fix it so clicking changes the
              button's text to `Clicked!` and disables it.
          """,
          example_in="window.button.click()", example_out="text 'Clicked!', disabled",
          starter=r'''
              from qtsim import QMainWindow, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.initUI()

                  def initUI(self):
                      button = QPushButton("Click me!", self)
                      button.setGeometry(150, 200, 200, 100)
                      button.clicked.connect(self.on_click)

                  def on_click(self):
                      button.setText("Clicked!")
                      button.setDisabled(True)


              window = MainWindow()
              window.button.click()
              print(window.button.text())
          ''',
          hints=["Create it as self.button (ideally in __init__ before calling initUI).",
                 "Replace every button with self.button, including in on_click."],
          tests=[T(expect=["Clicked!"]),
                 T(check="(lambda w: (w.button.click(), w.button.isEnabled())[1])(MainWindow()) is False", name="disabled after click")],
          solution=r'''
              from qtsim import QMainWindow, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.button = QPushButton("Click me!", self)
                      self.initUI()

                  def initUI(self):
                      self.button.setGeometry(150, 200, 200, 100)
                      self.button.clicked.connect(self.on_click)

                  def on_click(self):
                      self.button.setText("Clicked!")
                      self.button.setDisabled(True)


              window = MainWindow()
              window.button.click()
              print(window.button.text())
          ''',
          explain="self.button is stored on the window object, so on_click can reach it; a plain local disappears when initUI returns."),
        E("problem", "Hello, goodbye",
          objective="Update another widget from a slot.",
          prompt="""
              Add `self.label = QLabel("Hello", self)` and make the button change the label's text to `Goodbye`.
          """,
          example_in="window.button.click()", example_out="label text: Goodbye",
          starter=r'''
              from qtsim import QMainWindow, QPushButton, QLabel


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.button = QPushButton("Click me!", self)
                      self.initUI()

                  def initUI(self):
                      self.button.setGeometry(150, 200, 200, 100)
                      self.button.clicked.connect(self.on_click)

                  def on_click(self):
                      pass


              window = MainWindow()
              print(window.label.text())
              window.button.click()
              print(window.label.text())
          ''',
          hints=['self.label = QLabel("Hello", self) in __init__', 'on_click: self.label.setText("Goodbye")'],
          tests=[T(expect=["Hello", "Goodbye"]),
                 T(check="MainWindow().label.text() == 'Hello'", name="starts with Hello")],
          solution=r'''
              from qtsim import QMainWindow, QPushButton, QLabel


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.button = QPushButton("Click me!", self)
                      self.label = QLabel("Hello", self)
                      self.initUI()

                  def initUI(self):
                      self.button.setGeometry(150, 200, 200, 100)
                      self.label.setGeometry(150, 300, 200, 100)
                      self.button.clicked.connect(self.on_click)

                  def on_click(self):
                      self.label.setText("Goodbye")


              window = MainWindow()
              print(window.label.text())
              window.button.click()
              print(window.label.text())
          ''',
          explain="The signal comes from the button, but the slot can change any widget the window owns."),
        E("challenge", "Five clicks max",
          objective="Keep state between clicks.",
          prompt="""
              Make a click counter: the label starts as `Clicked 0 times`; each click adds one and updates it
              (`Clicked 1 time` for exactly one, otherwise `times`). After the 5th click disable the button.
          """,
          example_in="3 clicks", example_out="Clicked 3 times",
          starter=r'''
              from qtsim import QMainWindow, QPushButton, QLabel


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.button = QPushButton("Click me!", self)
                      self.label = QLabel("Clicked 0 times", self)
                      self.button.clicked.connect(self.on_click)

                  def on_click(self):
                      self.label.setText("Clicked 1 times")


              window = MainWindow()
              for _ in range(3):
                  window.button.click()
              print(window.label.text())
          ''',
          hints=["Store self.count = 0 in __init__ and increase it in on_click.",
                 'word = "time" if self.count == 1 else "times"',
                 "if self.count == 5: self.button.setDisabled(True)"],
          tests=[T(expect=["Clicked 3 times"]),
                 T(check="(lambda w: (w.button.click(), w.label.text())[1])(MainWindow()) == 'Clicked 1 time'"),
                 T(check="(lambda w: ([w.button.click() for _ in range(8)], w.label.text(), w.button.isEnabled())[1:])(MainWindow()) == ('Clicked 5 times', False)", name="stops at 5")],
          solution=r'''
              from qtsim import QMainWindow, QPushButton, QLabel


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.count = 0
                      self.button = QPushButton("Click me!", self)
                      self.label = QLabel("Clicked 0 times", self)
                      self.button.clicked.connect(self.on_click)

                  def on_click(self):
                      self.count += 1
                      word = "time" if self.count == 1 else "times"
                      self.label.setText(f"Clicked {self.count} {word}")
                      if self.count == 5:
                          self.button.setDisabled(True)


              window = MainWindow()
              for _ in range(3):
                  window.button.click()
              print(window.label.text())
          ''',
          explain="An attribute (self.count) remembers state between clicks; disabled buttons ignore further clicks."),
    ],
)
