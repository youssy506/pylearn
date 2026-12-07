from dsl import lesson, C, X, S, M, G, Q, Card, T, E
from python_080_084 import QT_NOTE

# ---------------------------------------------------------------- 085
lesson(
    85,
    summary="""
        Checkboxes in PyQt5: import QCheckBox from QtWidgets and Qt from QtCore (non-GUI classes, here the check
        states). `self.checkbox = QCheckBox("Do you like food?", self)`: the text, then the parent. In initUI set a
        style sheet (font-size: 30px; font-family: Arial;) and geometry (10, 0, 500, 100). Checkboxes start
        unchecked; `self.checkbox.setChecked(True)` checks it when the window loads. To react, connect the
        stateChanged signal to a slot: `self.checkbox.stateChanged.connect(self.checkbox_changed)`, where
        `def checkbox_changed(self, state)` receives the new state: 2 when checked, 0 when unchecked (1 means
        partially checked). Comparing with 2 isn't readable, so use the constant Qt.Checked:
        `if state == Qt.Checked: print("You like food") else: print("You do not like food")`.
    """,
    objectives=[
        "Create, style and position a QCheckBox",
        "Set the initial state with setChecked",
        "Handle stateChanged with a slot that receives the state",
        "Compare states with Qt.Checked instead of magic numbers",
    ],
    why="""
        Checkboxes collect yes/no choices: settings, agreements, filters, options. Reacting to their state is the
        basis of forms that respond as you fill them in.
    """,
    terms=["QCheckBox", "QtCore", "setChecked", "isChecked", "stateChanged", "state", "Qt.Checked", "Qt.Unchecked", "magic number"],
    concepts=[
        C("QCheckBox(text, parent)", "A box the user can tick, with a text label next to it."),
        C("setChecked(True)", "Sets the initial state; checkboxes are unchecked by default."),
        C("stateChanged", "The signal emitted whenever the box is ticked or unticked. Its slot receives the new state as an argument."),
        C("Check states", "0 = Qt.Unchecked, 1 = Qt.PartiallyChecked, 2 = Qt.Checked. Use the named constants: they're more readable."),
        C("isChecked()", "Returns True or False: handy when you need the state outside the slot."),
    ],
    examples=[
        X("Do you like food?", r'''
            import sys
            from PyQt5.QtWidgets import QApplication, QMainWindow, QCheckBox
            from PyQt5.QtCore import Qt


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.setGeometry(700, 300, 500, 500)
                    self.checkbox = QCheckBox("Do you like food?", self)
                    self.initUI()

                def initUI(self):
                    self.checkbox.setStyleSheet("font-size: 30px;"
                                                "font-family: Arial;")
                    self.checkbox.setGeometry(10, 0, 500, 100)
                    self.checkbox.setChecked(False)
                    self.checkbox.stateChanged.connect(self.checkbox_changed)

                def checkbox_changed(self, state):
                    if state == Qt.Checked:
                        print("You like food")
                    else:
                        print("You do not like food")


            def main():
                app = QApplication(sys.argv)
                window = MainWindow()
                window.show()
                sys.exit(app.exec_())


            if __name__ == "__main__":
                main()
        ''', "Tick and untick the box and watch the console.", desktop="PyQt5"),
        X("States are numbers (runs here)", r'''
            from qtsim import QCheckBox, Qt


            def checkbox_changed(state):
                print(state, "You like food" if state == Qt.Checked else "You do not like food")


            checkbox = QCheckBox("Do you like food?")
            checkbox.stateChanged.connect(checkbox_changed)
            checkbox.click()          # tick
            checkbox.click()          # untick
            checkbox.setChecked(True)
            print(checkbox.isChecked(), Qt.Checked, Qt.Unchecked)
        ''', "click() toggles the box like the user would; setChecked also emits stateChanged when the state changes. " + QT_NOTE),
    ],
    syntax=[
        S('self.checkbox = QCheckBox("Do you like food?", self)', "Create"),
        S("self.checkbox.setChecked(True)", "Start checked"),
        S("self.checkbox.stateChanged.connect(self.checkbox_changed)", "React to changes"),
        S("def checkbox_changed(self, state):", "The slot receives the state"),
        S("if state == Qt.Checked:", "Readable comparison"),
    ],
    mistakes=[
        M("Forgetting the state parameter.", "PyQt5 still calls def checkbox_changed(self) (it drops arguments a slot doesn't accept), but then you can't tell checked from unchecked. Add state."),
        M("Comparing with magic numbers.", "state == 2 works but hides the meaning; use Qt.Checked."),
        M("Comparing with True.", "state is 0/1/2, not a bool. Use state == Qt.Checked or self.checkbox.isChecked()."),
        M("Forgetting from PyQt5.QtCore import Qt.", "NameError: name 'Qt' is not defined."),
    ],
    accuracy=[
        "In PyQt6 the state arrives as an int but Qt.Checked is an enum; compare with Qt.CheckState.Checked.value there (PyQt5, as in the video, compares directly).",
        "The toggled signal (beyond the video) passes True/False instead of 0/2.",
        QT_NOTE,
    ],
    guided=[
        G("Print the right message for the state. Expected output: `You like food`.",
          'from qtsim import QCheckBox, Qt\n\n\ndef checkbox_changed(state):\n    if state == ___:\n        print("You like food")\n    else:\n        print("You do not like food")\n\n\ncheckbox = QCheckBox("Do you like food?")\ncheckbox.stateChanged.connect(checkbox_changed)\ncheckbox.setChecked(True)',
          'from qtsim import QCheckBox, Qt\n\n\ndef checkbox_changed(state):\n    if state == Qt.Checked:\n        print("You like food")\n    else:\n        print("You do not like food")\n\n\ncheckbox = QCheckBox("Do you like food?")\ncheckbox.stateChanged.connect(checkbox_changed)\ncheckbox.setChecked(True)',
          "Use the readable constant from the Qt class."),
    ],
    check=[
        Q("predict", "What is printed?", "2\n0", "from qtsim import QCheckBox\nbox = QCheckBox('Food?')\nbox.stateChanged.connect(print)\nbox.click()\nbox.click()"),
        Q("concept", "What values can the state of a checkbox have in PyQt5?", "0 (Qt.Unchecked), 1 (Qt.PartiallyChecked) and 2 (Qt.Checked)."),
        Q("concept", "Which signal does the video connect for a checkbox, and what does its slot receive?", "stateChanged; the slot receives the new state as a parameter."),
    ],
    takeaways=[
        "QCheckBox(text, self); setChecked for the initial state.",
        "stateChanged.connect(slot); the slot gets the state.",
        "Compare with Qt.Checked, not 2.",
        "isChecked() returns a bool anytime.",
    ],
    cards=[
        Card("syntax", "Connect a checkbox's change signal to self.checkbox_changed.", "self.checkbox.stateChanged.connect(self.checkbox_changed)"),
        Card("concept", "What does Qt.Checked equal, and why use it?", "2. The named constant makes the code readable for other developers."),
        Card("predict", "What is printed?", "True", "from qtsim import QCheckBox\nbox = QCheckBox('x')\nbox.setChecked(True)\nprint(box.isChecked())"),
        Card("debug", "This always prints 'You like food', even when unticking. Fix?", "The slot ignores the state. Add the parameter and compare: def checkbox_changed(self, state): if state == Qt.Checked: ... else: ...", "def checkbox_changed(self):\n    print(\"You like food\")"),
        Card("explain", "Why is `if state == 2:` considered bad style?", "2 is a magic number: readers can't tell what it means. Qt.Checked says it."),
        Card("apply", "Make a checkbox start ticked.", "self.checkbox.setChecked(True)"),
    ],
    exercises=[
        E("beginner", "Do you like food?",
          objective="Create and configure a checkbox.",
          prompt="""
              Create `self.checkbox` with the text `Do you like food?` in the window, set its style sheet to
              `font-size: 30px; font-family: Arial;`, geometry (10, 0, 500, 100), and make it start checked.
          """,
          example_in="MainWindow().checkbox", example_out="checked checkbox 'Do you like food?'",
          starter=r'''
              from qtsim import QMainWindow, QCheckBox


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.initUI()

                  def initUI(self):
                      pass
          ''',
          hints=['self.checkbox = QCheckBox("Do you like food?", self) (in __init__ before initUI)',
                 'setStyleSheet("font-size: 30px; font-family: Arial;"), setGeometry(10, 0, 500, 100), setChecked(True)'],
          tests=[T(check="MainWindow().checkbox.text() == 'Do you like food?' and MainWindow().checkbox.isChecked()"),
                 T(check="MainWindow().checkbox.styleSheet().replace(' ', '') == 'font-size:30px;font-family:Arial;'"),
                 T(check="(lambda c: (c.x(), c.y(), c.width(), c.height()))(MainWindow().checkbox) == (10, 0, 500, 100)")],
          solution=r'''
              from qtsim import QMainWindow, QCheckBox


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.checkbox = QCheckBox("Do you like food?", self)
                      self.initUI()

                  def initUI(self):
                      self.checkbox.setStyleSheet("font-size: 30px; font-family: Arial;")
                      self.checkbox.setGeometry(10, 0, 500, 100)
                      self.checkbox.setChecked(True)
          ''',
          explain="Create in the constructor, configure in initUI, like the video."),
        E("intermediate", "React to the state",
          objective="Connect stateChanged and compare with Qt.Checked.",
          prompt="""
              Connect the checkbox's stateChanged signal to checkbox_changed, which prints `You like food` when
              checked and `You do not like food` when unchecked.
          """,
          example_in="click, click", example_out="You like food\nYou do not like food",
          starter=r'''
              from qtsim import QMainWindow, QCheckBox, Qt


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.checkbox = QCheckBox("Do you like food?", self)

                  def checkbox_changed(self):
                      print("You like food")


              window = MainWindow()
              window.checkbox.click()
              window.checkbox.click()
          ''',
          hints=["self.checkbox.stateChanged.connect(self.checkbox_changed) in __init__",
                 "def checkbox_changed(self, state): if state == Qt.Checked: ... else: ..."],
          tests=[T(expect=["You like food", "You do not like food"])],
          solution=r'''
              from qtsim import QMainWindow, QCheckBox, Qt


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.checkbox = QCheckBox("Do you like food?", self)
                      self.checkbox.stateChanged.connect(self.checkbox_changed)

                  def checkbox_changed(self, state):
                      if state == Qt.Checked:
                          print("You like food")
                      else:
                          print("You do not like food")


              window = MainWindow()
              window.checkbox.click()
              window.checkbox.click()
          ''',
          explain="stateChanged passes 2 when ticked and 0 when unticked; Qt.Checked names the 2."),
        E("problem", "Pizza toppings",
          objective="Use several checkboxes and isChecked().",
          prompt="""
              The window has one checkbox per topping (self.boxes) and a label. Connect every checkbox's
              stateChanged to update_summary, which sets the label to `Toppings: cheese, ham` (checked toppings in
              list order) or `Toppings: none`.
          """,
          example_in="tick cheese and ham", example_out="Toppings: cheese, ham",
          starter=r'''
              from qtsim import QMainWindow, QCheckBox, QLabel

              TOPPINGS = ["cheese", "pepperoni", "ham", "mushrooms"]


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.boxes = [QCheckBox(t, self) for t in TOPPINGS]
                      self.label = QLabel("Toppings: none", self)

                  def update_summary(self, state):
                      pass


              window = MainWindow()
              window.boxes[0].click()
              window.boxes[2].click()
              print(window.label.text())
          ''',
          hints=["for box in self.boxes: box.stateChanged.connect(self.update_summary)",
                 "chosen = [box.text() for box in self.boxes if box.isChecked()]",
                 'self.label.setText("Toppings: " + (", ".join(chosen) if chosen else "none"))'],
          tests=[T(expect=["Toppings: cheese, ham"]),
                 T(check="(lambda w: (w.boxes[3].click(), w.boxes[3].click(), w.label.text())[2])(MainWindow()) == 'Toppings: none'", name="back to none"),
                 T(check="(lambda w: (w.boxes[3].click(), w.boxes[1].click(), w.label.text())[2])(MainWindow()) == 'Toppings: pepperoni, mushrooms'", name="list order")],
          solution=r'''
              from qtsim import QMainWindow, QCheckBox, QLabel

              TOPPINGS = ["cheese", "pepperoni", "ham", "mushrooms"]


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.boxes = [QCheckBox(t, self) for t in TOPPINGS]
                      self.label = QLabel("Toppings: none", self)
                      for box in self.boxes:
                          box.stateChanged.connect(self.update_summary)

                  def update_summary(self, state):
                      chosen = [box.text() for box in self.boxes if box.isChecked()]
                      self.label.setText("Toppings: " + (", ".join(chosen) if chosen else "none"))


              window = MainWindow()
              window.boxes[0].click()
              window.boxes[2].click()
              print(window.label.text())
          ''',
          explain="One slot can serve many checkboxes: it ignores which one changed and rebuilds the summary from isChecked()."),
        E("challenge", "I agree to the terms",
          objective="Enable a button only while a checkbox is checked.",
          prompt="""
              The submit button starts disabled. Checking `I agree` enables it; unchecking disables it again.
              Clicking the enabled button sets the label to `Submitted!`.
          """,
          example_in="click submit, tick, click submit", example_out="(nothing) then Submitted!",
          starter=r'''
              from qtsim import QMainWindow, QCheckBox, QPushButton, QLabel, Qt


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.agree = QCheckBox("I agree", self)
                      self.submit = QPushButton("Submit", self)
                      self.label = QLabel("", self)
                      self.submit.clicked.connect(self.on_submit)

                  def on_submit(self):
                      self.label.setText("Submitted!")


              window = MainWindow()
              window.submit.click()
              print(repr(window.label.text()))
              window.agree.click()
              window.submit.click()
              print(repr(window.label.text()))
          ''',
          hints=["Start with self.submit.setDisabled(True).",
                 "Connect self.agree.stateChanged to a slot that calls self.submit.setEnabled(state == Qt.Checked)."],
          tests=[T(expect=["''", "'Submitted!'"]),
                 T(check="(lambda w: (w.agree.click(), w.agree.click(), w.submit.isEnabled())[2])(MainWindow()) is False", name="unchecking disables again")],
          solution=r'''
              from qtsim import QMainWindow, QCheckBox, QPushButton, QLabel, Qt


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.agree = QCheckBox("I agree", self)
                      self.submit = QPushButton("Submit", self)
                      self.label = QLabel("", self)
                      self.submit.setDisabled(True)
                      self.submit.clicked.connect(self.on_submit)
                      self.agree.stateChanged.connect(self.agree_changed)

                  def agree_changed(self, state):
                      self.submit.setEnabled(state == Qt.Checked)

                  def on_submit(self):
                      self.label.setText("Submitted!")


              window = MainWindow()
              window.submit.click()
              print(repr(window.label.text()))
              window.agree.click()
              window.submit.click()
              print(repr(window.label.text()))
          ''',
          explain="state == Qt.Checked is already a bool, so it can be passed straight to setEnabled."),
    ],
)

# ---------------------------------------------------------------- 086
lesson(
    86,
    summary="""
        Radio buttons in PyQt5: QRadioButton and QButtonGroup from QtWidgets. Three payment-type buttons,
        `self.radio1 = QRadioButton("Visa", self)`, "MasterCard" and "Gift Card", positioned in initUI with
        setGeometry(0, 0, 300, 50), then y 50 and 100. Instead of styling each widget, style a whole group with a
        selector on the window: `self.setStyleSheet("QRadioButton{font-size: 40px; font-family: Arial; padding:
        10px;}")`. Only one radio button in a group can be selected, and by default all radio buttons in the
        window are in the same group, so adding "In Store" and "Online" (payment method) deselects Visa. Fix it
        with `self.button_group1 = QButtonGroup(self)` and `button_group2`, then `button_group1.addButton(...)`
        for radio1-3 and `button_group2` for radio4-5: one choice per group. Connect each button's toggled signal
        to radio_button_changed, which gets the sending widget with `radio_button = self.sender()` and, if
        `radio_button.isChecked()`, prints f"{radio_button.text()} is selected".
    """,
    objectives=[
        "Create radio buttons and style them all with one selector",
        "Explain the default one-group behaviour",
        "Separate choices with QButtonGroup",
        "Find out which button emitted a signal with self.sender()",
    ],
    why="""
        Radio buttons are for 'pick exactly one' questions: payment type, size, difficulty. Grouping them correctly
        and knowing which one fired are everyday GUI tasks.
    """,
    terms=["QRadioButton", "QButtonGroup", "exclusive", "selector", "addButton", "toggled", "sender()", "isChecked()"],
    concepts=[
        C("Radio buttons", "Only one radio button in a group can be selected at a time."),
        C("Default group", "Radio buttons with the same parent are one group unless you say otherwise, so unrelated questions interfere."),
        C("QButtonGroup", "QButtonGroup(self) + addButton(...) makes separate groups: one selection per group."),
        C("Class selector", "self.setStyleSheet(\"QRadioButton{...}\") styles every radio button in the window at once."),
        C("toggled and sender()", "toggled is emitted when a radio button is selected or deselected. In the slot, self.sender() returns the widget that emitted the signal."),
    ],
    examples=[
        X("Two independent groups", r'''
            import sys
            from PyQt5.QtWidgets import QApplication, QMainWindow, QRadioButton, QButtonGroup


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.setGeometry(700, 300, 500, 500)
                    self.radio1 = QRadioButton("Visa", self)
                    self.radio2 = QRadioButton("MasterCard", self)
                    self.radio3 = QRadioButton("Gift Card", self)
                    self.radio4 = QRadioButton("In Store", self)
                    self.radio5 = QRadioButton("Online", self)
                    self.button_group1 = QButtonGroup(self)
                    self.button_group2 = QButtonGroup(self)
                    self.initUI()

                def initUI(self):
                    self.radio1.setGeometry(0, 0, 300, 50)
                    self.radio2.setGeometry(0, 50, 300, 50)
                    self.radio3.setGeometry(0, 100, 300, 50)
                    self.radio4.setGeometry(0, 150, 300, 50)
                    self.radio5.setGeometry(0, 200, 300, 50)

                    self.setStyleSheet("QRadioButton{"
                                       "font-size: 40px;"
                                       "font-family: Arial;"
                                       "padding: 10px;"
                                       "}")

                    self.button_group1.addButton(self.radio1)
                    self.button_group1.addButton(self.radio2)
                    self.button_group1.addButton(self.radio3)
                    self.button_group2.addButton(self.radio4)
                    self.button_group2.addButton(self.radio5)

                    for radio in (self.radio1, self.radio2, self.radio3, self.radio4, self.radio5):
                        radio.toggled.connect(self.radio_button_changed)

                def radio_button_changed(self):
                    radio_button = self.sender()
                    if radio_button.isChecked():
                        print(f"{radio_button.text()} is selected")


            def main():
                app = QApplication(sys.argv)
                window = MainWindow()
                window.show()
                sys.exit(app.exec_())


            if __name__ == "__main__":
                main()
        ''', "Remove the addButton lines to see the default behaviour: selecting In Store deselects Visa.", desktop="PyQt5"),
        X("Default group vs button groups (runs here)", r'''
            from qtsim import QMainWindow, QRadioButton, QButtonGroup

            window = QMainWindow()
            visa = QRadioButton("Visa", window)
            in_store = QRadioButton("In Store", window)
            visa.click()
            in_store.click()
            print("same group:", visa.isChecked(), in_store.isChecked())

            group1, group2 = QButtonGroup(window), QButtonGroup(window)
            group1.addButton(visa)
            group2.addButton(in_store)
            visa.click()
            in_store.click()
            print("two groups:", visa.isChecked(), in_store.isChecked())
            print(group1.checkedButton().text(), group2.checkedButton().text())
        ''', "Without groups the second choice cancels the first; with groups each question keeps its answer. " + QT_NOTE),
    ],
    syntax=[
        S('self.radio1 = QRadioButton("Visa", self)', "Create"),
        S('self.setStyleSheet("QRadioButton{font-size: 40px;}")', "Style all radio buttons"),
        S("self.button_group1 = QButtonGroup(self)", "A group"),
        S("self.button_group1.addButton(self.radio1)", "Put a button in it"),
        S("self.radio1.toggled.connect(self.radio_button_changed)", "React"),
        S("radio_button = self.sender()", "Which widget sent the signal?"),
    ],
    mistakes=[
        M("Expecting independent questions to work without groups.", "All radio buttons with the same parent share one group by default. Use QButtonGroup."),
        M("Printing in the slot without checking isChecked().", "toggled fires for the button being deselected too, so you'd print two messages per click."),
        M("Using self instead of self.sender().", "self is the window; sender() is the radio button that emitted the signal."),
        M("Forgetting the braces in a selector.", "QRadioButton{ ... } needs the curly braces around the properties."),
    ],
    accuracy=[
        "button_group.checkedButton() (beyond the video) returns the selected button of a group, or None.",
        "self.sender() only makes sense inside a slot called by a signal.",
        QT_NOTE,
    ],
    guided=[
        G("Print which radio button was selected. Expected output: `MasterCard is selected`.",
          'from qtsim import QMainWindow, QRadioButton\n\n\nclass MainWindow(QMainWindow):\n    def __init__(self):\n        super().__init__()\n        self.radio1 = QRadioButton("Visa", self)\n        self.radio2 = QRadioButton("MasterCard", self)\n        self.radio1.toggled.connect(self.radio_button_changed)\n        self.radio2.toggled.connect(self.radio_button_changed)\n\n    def radio_button_changed(self):\n        radio_button = self.___()\n        if radio_button.isChecked():\n            print(f"{radio_button.text()} is selected")\n\n\nwindow = MainWindow()\nwindow.radio2.click()',
          'from qtsim import QMainWindow, QRadioButton\n\n\nclass MainWindow(QMainWindow):\n    def __init__(self):\n        super().__init__()\n        self.radio1 = QRadioButton("Visa", self)\n        self.radio2 = QRadioButton("MasterCard", self)\n        self.radio1.toggled.connect(self.radio_button_changed)\n        self.radio2.toggled.connect(self.radio_button_changed)\n\n    def radio_button_changed(self):\n        radio_button = self.sender()\n        if radio_button.isChecked():\n            print(f"{radio_button.text()} is selected")\n\n\nwindow = MainWindow()\nwindow.radio2.click()',
          "Which method returns the widget that emitted the signal?"),
    ],
    check=[
        Q("predict", "What is printed?", "False True", "from qtsim import QMainWindow, QRadioButton\nw = QMainWindow()\na = QRadioButton('Visa', w)\nb = QRadioButton('Online', w)\na.click()\nb.click()\nprint(a.isChecked(), b.isChecked())"),
        Q("concept", "Why did selecting In Store deselect Visa in the video?", "By default all radio buttons in the window belong to the same group, and only one per group can be selected."),
        Q("concept", "Why check radio_button.isChecked() in the slot?", "toggled is emitted both when a button is selected and when it's deselected; the check keeps only the newly selected one."),
    ],
    takeaways=[
        "One selection per radio-button group.",
        "Same parent = same group, unless you use QButtonGroup.",
        "Style every radio button with a QRadioButton{...} selector.",
        "toggled + self.sender() + isChecked() tells you what was picked.",
    ],
    cards=[
        Card("syntax", "Put radio4 and radio5 in their own group.", "self.button_group2 = QButtonGroup(self)\nself.button_group2.addButton(self.radio4)\nself.button_group2.addButton(self.radio5)"),
        Card("concept", "What does self.sender() return inside a slot?", "The widget that emitted the signal (e.g. the radio button that was toggled)."),
        Card("predict", "What is printed?", "True True", "from qtsim import QMainWindow, QRadioButton, QButtonGroup\nw = QMainWindow()\na, b = QRadioButton('Visa', w), QRadioButton('Online', w)\ng1, g2 = QButtonGroup(w), QButtonGroup(w)\ng1.addButton(a)\ng2.addButton(b)\na.click()\nb.click()\nprint(a.isChecked(), b.isChecked())"),
        Card("debug", "Each click prints two lines: the new and the old choice. Fix?", "Only print when the sender is checked: if radio_button.isChecked(): ...",
             "def radio_button_changed(self):\n    print(f\"{self.sender().text()} is selected\")"),
        Card("explain", "Why style through self.setStyleSheet(\"QRadioButton{...}\")?", "One rule applies to every radio button in the window, instead of repeating setStyleSheet for each."),
        Card("apply", "Which radio button of button_group1 is selected?", "self.button_group1.checkedButton()  # None if nothing is selected"),
    ],
    exercises=[
        E("beginner", "Payment types",
          objective="Create radio buttons and a group style sheet.",
          prompt="""
              Create `self.radio1`, `self.radio2`, `self.radio3` with the texts Visa, MasterCard and Gift Card (parent:
              the window) at y = 0, 50 and 100 (x 0, width 300, height 50), and style all radio buttons with
              `QRadioButton{font-size: 40px; font-family: Arial; padding: 10px;}` on the window.
          """,
          example_in="MainWindow()", example_out="3 radio buttons; window style sheet starts with QRadioButton{",
          starter=r'''
              from qtsim import QMainWindow, QRadioButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.initUI()

                  def initUI(self):
                      pass
          ''',
          hints=['self.radio1 = QRadioButton("Visa", self) etc. and setGeometry(0, 50, 300, 50) for the second',
                 'self.setStyleSheet("QRadioButton{font-size: 40px; font-family: Arial; padding: 10px;}")'],
          tests=[T(check="(lambda w: [(r.text(), r.y()) for r in (w.radio1, w.radio2, w.radio3)])(MainWindow()) == [('Visa', 0), ('MasterCard', 50), ('Gift Card', 100)]"),
                 T(check="MainWindow().styleSheet().replace(' ', '') == 'QRadioButton{font-size:40px;font-family:Arial;padding:10px;}'"),
                 T(check="(lambda w: (w.radio1.click(), w.radio3.click(), [r.isChecked() for r in (w.radio1, w.radio2, w.radio3)])[2])(MainWindow()) == [False, False, True]", name="only one selected")],
          solution=r'''
              from qtsim import QMainWindow, QRadioButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.radio1 = QRadioButton("Visa", self)
                      self.radio2 = QRadioButton("MasterCard", self)
                      self.radio3 = QRadioButton("Gift Card", self)
                      self.initUI()

                  def initUI(self):
                      self.radio1.setGeometry(0, 0, 300, 50)
                      self.radio2.setGeometry(0, 50, 300, 50)
                      self.radio3.setGeometry(0, 100, 300, 50)
                      self.setStyleSheet("QRadioButton{font-size: 40px; font-family: Arial; padding: 10px;}")
          ''',
          explain="The selector QRadioButton{...} styles all three at once; they're automatically one exclusive group."),
        E("intermediate", "Type and method",
          objective="Split radio buttons into two QButtonGroups.",
          prompt="""
              Add the radio buttons to two groups: `self.button_group1` (Visa, MasterCard, Gift Card) and
              `self.button_group2` (In Store, Online), so one of each can be selected.
          """,
          example_in="click Visa, then In Store", example_out="both stay selected",
          starter=r'''
              from qtsim import QMainWindow, QRadioButton, QButtonGroup


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.radios = [QRadioButton(t, self) for t in ["Visa", "MasterCard", "Gift Card", "In Store", "Online"]]


              window = MainWindow()
              window.radios[0].click()
              window.radios[3].click()
              print(window.radios[0].isChecked(), window.radios[3].isChecked())
          ''',
          hints=["self.button_group1 = QButtonGroup(self) and self.button_group2 = QButtonGroup(self)",
                 "for radio in self.radios[:3]: self.button_group1.addButton(radio) and the rest go to group 2"],
          tests=[T(expect=["True True"]),
                 T(check="[b.text() for b in MainWindow().button_group1.buttons()] == ['Visa', 'MasterCard', 'Gift Card']"),
                 T(check="[b.text() for b in MainWindow().button_group2.buttons()] == ['In Store', 'Online']"),
                 T(check="(lambda w: (w.radios[0].click(), w.radios[1].click(), w.radios[0].isChecked())[2])(MainWindow()) is False", name="still one per group")],
          solution=r'''
              from qtsim import QMainWindow, QRadioButton, QButtonGroup


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.radios = [QRadioButton(t, self) for t in ["Visa", "MasterCard", "Gift Card", "In Store", "Online"]]
                      self.button_group1 = QButtonGroup(self)
                      self.button_group2 = QButtonGroup(self)
                      for radio in self.radios[:3]:
                          self.button_group1.addButton(radio)
                      for radio in self.radios[3:]:
                          self.button_group2.addButton(radio)


              window = MainWindow()
              window.radios[0].click()
              window.radios[3].click()
              print(window.radios[0].isChecked(), window.radios[3].isChecked())
          ''',
          explain="Groups make exclusivity per question instead of per window."),
        E("problem", "Who sent it?",
          objective="Use toggled, self.sender() and isChecked().",
          prompt="""
              Connect every radio button's toggled signal to radio_button_changed, which prints
              `<text> is selected` for the newly selected button only.
          """,
          example_in="click Visa, then MasterCard", example_out="Visa is selected\nMasterCard is selected",
          starter=r'''
              from qtsim import QMainWindow, QRadioButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.radios = [QRadioButton(t, self) for t in ["Visa", "MasterCard", "Gift Card"]]
                      for radio in self.radios:
                          radio.toggled.connect(self.radio_button_changed)

                  def radio_button_changed(self):
                      print("You selected something")


              window = MainWindow()
              window.radios[0].click()
              window.radios[1].click()
          ''',
          hints=["radio_button = self.sender()", 'if radio_button.isChecked(): print(f"{radio_button.text()} is selected")'],
          tests=[T(expect=["Visa is selected", "MasterCard is selected"], absent=["You selected something", "Gift Card"]),
                 T(check="True", name="(and no extra lines)")],
          solution=r'''
              from qtsim import QMainWindow, QRadioButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.radios = [QRadioButton(t, self) for t in ["Visa", "MasterCard", "Gift Card"]]
                      for radio in self.radios:
                          radio.toggled.connect(self.radio_button_changed)

                  def radio_button_changed(self):
                      radio_button = self.sender()
                      if radio_button.isChecked():
                          print(f"{radio_button.text()} is selected")


              window = MainWindow()
              window.radios[0].click()
              window.radios[1].click()
          ''',
          explain="Clicking MasterCard toggles Visa off and MasterCard on; isChecked() filters out the 'off' signal."),
        E("challenge", "Order summary",
          objective="Read the selection of two groups with checkedButton().",
          prompt="""
              Write `summary(self)` returning `Pay with <type> <method>` (e.g. `Pay with Visa in store`, method in
              lowercase), or `Choose a payment type` / `Choose a payment method` if a group has no selection
              (check the type first).
          """,
          example_in="Visa + In Store", example_out="Pay with Visa in store",
          starter=r'''
              from qtsim import QMainWindow, QRadioButton, QButtonGroup


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.types = [QRadioButton(t, self) for t in ["Visa", "MasterCard", "Gift Card"]]
                      self.methods = [QRadioButton(t, self) for t in ["In Store", "Online"]]
                      self.type_group = QButtonGroup(self)
                      self.method_group = QButtonGroup(self)
                      for b in self.types:
                          self.type_group.addButton(b)
                      for b in self.methods:
                          self.method_group.addButton(b)

                  def summary(self):
                      return "Pay with Visa in store"


              window = MainWindow()
              print(window.summary())
              window.types[2].click()
              window.methods[1].click()
              print(window.summary())
          ''',
          hints=["chosen_type = self.type_group.checkedButton() (None when nothing is selected)",
                 'if chosen_type is None: return "Choose a payment type"',
                 'return f"Pay with {chosen_type.text()} {chosen_method.text().lower()}"'],
          tests=[T(expect=["Choose a payment type", "Pay with Gift Card online"]),
                 T(check="(lambda w: (w.types[0].click(), w.summary())[1])(MainWindow()) == 'Choose a payment method'"),
                 T(check="(lambda w: (w.types[1].click(), w.methods[0].click(), w.summary())[2])(MainWindow()) == 'Pay with MasterCard in store'")],
          solution=r'''
              from qtsim import QMainWindow, QRadioButton, QButtonGroup


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.types = [QRadioButton(t, self) for t in ["Visa", "MasterCard", "Gift Card"]]
                      self.methods = [QRadioButton(t, self) for t in ["In Store", "Online"]]
                      self.type_group = QButtonGroup(self)
                      self.method_group = QButtonGroup(self)
                      for b in self.types:
                          self.type_group.addButton(b)
                      for b in self.methods:
                          self.method_group.addButton(b)

                  def summary(self):
                      chosen_type = self.type_group.checkedButton()
                      chosen_method = self.method_group.checkedButton()
                      if chosen_type is None:
                          return "Choose a payment type"
                      if chosen_method is None:
                          return "Choose a payment method"
                      return f"Pay with {chosen_type.text()} {chosen_method.text().lower()}"


              window = MainWindow()
              print(window.summary())
              window.types[2].click()
              window.methods[1].click()
              print(window.summary())
          ''',
          explain="Each group knows its own selection, so the summary never mixes up the two questions."),
    ],
)

# ---------------------------------------------------------------- 087
lesson(
    87,
    summary="""
        Line edit widgets (QLineEdit), better known as text boxes. `self.line_edit = QLineEdit(self)`, positioned in
        initUI with setGeometry(10, 10, 200, 40) and styled with `font-size: 25px; font-family: Arial;`. A text box
        alone does nothing, so add a QPushButton "Submit" at (210, 10, 100, 40) with the same font, and connect
        `self.button.clicked.connect(self.submit)`. In submit, `text = self.line_edit.text()` gets what was typed,
        then print(f"Hello {text}"). `self.line_edit.setPlaceholderText("Enter your name")` shows a grey hint in the
        empty box. Typing SpongeBob and pressing Submit prints "Hello SpongeBob".
    """,
    objectives=[
        "Create and style a QLineEdit",
        "Read the typed text with text()",
        "Trigger processing with a submit button",
        "Show a hint with setPlaceholderText",
    ],
    why="""
        Text boxes are how users give your program names, numbers, searches and messages. Reading and validating that
        input is something almost every app does.
    """,
    terms=["QLineEdit", "text box", "text()", "setText", "setPlaceholderText", "submit", "validation"],
    concepts=[
        C("QLineEdit(self)", "A single-line text box in the window."),
        C("text()", "Returns the current contents as a string (always a string, even if the user typed digits)."),
        C("Submit button", "A QPushButton whose clicked signal calls a method that reads line_edit.text() and does something with it."),
        C("Placeholder text", "setPlaceholderText(\"Enter your name\") shows a hint that disappears as soon as the user types."),
    ],
    examples=[
        X("Hello, name", r'''
            import sys
            from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QPushButton


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.setGeometry(700, 300, 500, 500)
                    self.line_edit = QLineEdit(self)
                    self.button = QPushButton("Submit", self)
                    self.initUI()

                def initUI(self):
                    self.line_edit.setGeometry(10, 10, 200, 40)
                    self.line_edit.setStyleSheet("font-size: 25px; font-family: Arial;")
                    self.line_edit.setPlaceholderText("Enter your name")

                    self.button.setGeometry(210, 10, 100, 40)
                    self.button.setStyleSheet("font-size: 25px; font-family: Arial;")
                    self.button.clicked.connect(self.submit)

                def submit(self):
                    text = self.line_edit.text()
                    print(f"Hello {text}")


            def main():
                app = QApplication(sys.argv)
                window = MainWindow()
                window.show()
                sys.exit(app.exec_())


            if __name__ == "__main__":
                main()
        ''', "Type your name and press Submit.", desktop="PyQt5"),
        X("Typing, simulated (runs here)", r'''
            from qtsim import QLineEdit, QPushButton

            line_edit = QLineEdit()
            line_edit.setPlaceholderText("Enter your name")
            button = QPushButton("Submit")
            button.clicked.connect(lambda: print(f"Hello {line_edit.text()}"))

            print(repr(line_edit.text()), "|", line_edit.placeholderText())
            line_edit.setText("SpongeBob")      # stands in for the user typing
            button.click()
        ''', "In the simulator, setText plays the role of the user typing. " + QT_NOTE),
    ],
    syntax=[
        S("self.line_edit = QLineEdit(self)", "Create a text box"),
        S("text = self.line_edit.text()", "Read it"),
        S('self.line_edit.setPlaceholderText("Enter your name")', "Hint text"),
        S("self.button.clicked.connect(self.submit)", "Submit on click"),
        S('self.line_edit.setText("")', "Change/clear the contents"),
    ],
    mistakes=[
        M("Reading the text in __init__.", "At that moment the box is still empty. Read it in the slot, when the user submits."),
        M("Doing maths on text() directly.", "It's a string: \"5\" + \"5\" is \"55\". Convert with int() / float() and handle ValueError."),
        M("Forgetting the parentheses: self.line_edit.text.", "That's the method object, not the text."),
        M("Not handling an empty box.", "Users click Submit without typing; check for \"\" (after strip())."),
    ],
    accuracy=[
        "The returnPressed signal (beyond the video) lets the Enter key submit too: self.line_edit.returnPressed.connect(self.submit).",
        "Placeholder text is never returned by text(); an untouched box gives \"\".",
        QT_NOTE,
    ],
    guided=[
        G("Read the box in submit. Expected output: `Hello SpongeBob`.",
          'from qtsim import QLineEdit\n\nline_edit = QLineEdit()\nline_edit.setText("SpongeBob")   # the user typed this\n\n\ndef submit():\n    text = line_edit.___()\n    print(f"Hello {text}")\n\n\nsubmit()',
          'from qtsim import QLineEdit\n\nline_edit = QLineEdit()\nline_edit.setText("SpongeBob")   # the user typed this\n\n\ndef submit():\n    text = line_edit.text()\n    print(f"Hello {text}")\n\n\nsubmit()',
          "Which method returns the contents?"),
    ],
    check=[
        Q("predict", "What is printed?", "''", "from qtsim import QLineEdit\nbox = QLineEdit()\nbox.setPlaceholderText('Enter your name')\nprint(repr(box.text()))"),
        Q("predict", "What is printed?", "55", "from qtsim import QLineEdit\nbox = QLineEdit()\nbox.setText('5')\nprint(box.text() + box.text())"),
        Q("concept", "Why does the video add a button next to the line edit?", "The text box alone doesn't do anything; clicking the button calls a method that reads the text and uses it."),
    ],
    takeaways=[
        "QLineEdit is a text box; text() reads it.",
        "Process input in a slot (e.g. a Submit button).",
        "setPlaceholderText for hints.",
        "Input is always a string: convert and validate.",
    ],
    cards=[
        Card("syntax", "Get the text from self.line_edit.", "text = self.line_edit.text()"),
        Card("concept", "What is placeholder text?", "A grey hint shown in an empty text box (setPlaceholderText); it's not part of text()."),
        Card("predict", "What is printed?", "Hello Patrick", "from qtsim import QLineEdit\nb = QLineEdit()\nb.setText('Patrick')\nprint(f'Hello {b.text()}')"),
        Card("debug", "This prints 'Hello <bound method ...>'. Fix?", "Call the method: self.line_edit.text()", 'print(f"Hello {self.line_edit.text}")'),
        Card("explain", "Why read the text inside submit() and not in __init__?", "__init__ runs when the window is built, before the user types; submit runs when they're done."),
        Card("apply", "Make Enter in the text box call self.submit.", "self.line_edit.returnPressed.connect(self.submit)"),
    ],
    exercises=[
        E("beginner", "Hello, SpongeBob",
          objective="Read a line edit from a button's slot.",
          prompt="""
              Connect the Submit button to submit(), which prints `Hello <text>`. Also give the line edit the
              placeholder `Enter your name`.
          """,
          example_in="type SpongeBob, click Submit", example_out="Hello SpongeBob",
          starter=r'''
              from qtsim import QMainWindow, QLineEdit, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.line_edit = QLineEdit(self)
                      self.button = QPushButton("Submit", self)

                  def submit(self):
                      pass


              window = MainWindow()
              window.line_edit.setText("SpongeBob")   # simulate typing
              window.button.click()
          ''',
          hints=["self.button.clicked.connect(self.submit) and self.line_edit.setPlaceholderText(\"Enter your name\")",
                 'In submit: text = self.line_edit.text() and print(f"Hello {text}")'],
          tests=[T(expect=["Hello SpongeBob"]),
                 T(check="MainWindow().line_edit.placeholderText() == 'Enter your name'")],
          solution=r'''
              from qtsim import QMainWindow, QLineEdit, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.line_edit = QLineEdit(self)
                      self.button = QPushButton("Submit", self)
                      self.line_edit.setPlaceholderText("Enter your name")
                      self.button.clicked.connect(self.submit)

                  def submit(self):
                      text = self.line_edit.text()
                      print(f"Hello {text}")


              window = MainWindow()
              window.line_edit.setText("SpongeBob")   # simulate typing
              window.button.click()
          ''',
          explain="The text is read at the moment of the click, so it's whatever the user typed."),
        E("intermediate", "No empty names",
          objective="Validate text from a line edit.",
          prompt="""
              Make submit() strip surrounding spaces. If nothing is left, print `Please enter your name`;
              otherwise print `Hello <name>`.
          """,
          example_in='"   " then "  Sandy "', example_out="Please enter your name\nHello Sandy",
          starter=r'''
              from qtsim import QMainWindow, QLineEdit, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.line_edit = QLineEdit(self)
                      self.button = QPushButton("Submit", self)
                      self.button.clicked.connect(self.submit)

                  def submit(self):
                      print(f"Hello {self.line_edit.text()}")


              window = MainWindow()
              for typed in ["   ", "  Sandy "]:
                  window.line_edit.setText(typed)
                  window.button.click()
          ''',
          hints=["name = self.line_edit.text().strip()", 'if not name: print("Please enter your name")'],
          tests=[T(expect=["Please enter your name", "Hello Sandy"], absent=["Hello  "])],
          solution=r'''
              from qtsim import QMainWindow, QLineEdit, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.line_edit = QLineEdit(self)
                      self.button = QPushButton("Submit", self)
                      self.button.clicked.connect(self.submit)

                  def submit(self):
                      name = self.line_edit.text().strip()
                      if not name:
                          print("Please enter your name")
                      else:
                          print(f"Hello {name}")


              window = MainWindow()
              for typed in ["   ", "  Sandy "]:
                  window.line_edit.setText(typed)
                  window.button.click()
          ''',
          explain="strip() removes accidental spaces; an empty string is falsy, so `not name` catches blank input."),
        E("problem", "Greet in the window",
          objective="Show results in a label and clear the text box.",
          prompt="""
              Instead of printing, submit() should put `Hello <name>` in self.label and then clear the line edit.
          """,
          example_in="type Patrick, click Submit", example_out="label: Hello Patrick, line edit: ''",
          starter=r'''
              from qtsim import QMainWindow, QLineEdit, QPushButton, QLabel


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.line_edit = QLineEdit(self)
                      self.button = QPushButton("Submit", self)
                      self.label = QLabel("", self)
                      self.button.clicked.connect(self.submit)

                  def submit(self):
                      print(f"Hello {self.line_edit.text()}")


              window = MainWindow()
              window.line_edit.setText("Patrick")
              window.button.click()
              print(window.label.text(), repr(window.line_edit.text()))
          ''',
          hints=['self.label.setText(f"Hello {name}")', "self.line_edit.clear() (or setText(\"\"))"],
          tests=[T(expect=["Hello Patrick ''"])],
          solution=r'''
              from qtsim import QMainWindow, QLineEdit, QPushButton, QLabel


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.line_edit = QLineEdit(self)
                      self.button = QPushButton("Submit", self)
                      self.label = QLabel("", self)
                      self.button.clicked.connect(self.submit)

                  def submit(self):
                      name = self.line_edit.text()
                      self.label.setText(f"Hello {name}")
                      self.line_edit.clear()


              window = MainWindow()
              window.line_edit.setText("Patrick")
              window.button.click()
              print(window.label.text(), repr(window.line_edit.text()))
          ''',
          explain="Real apps show results in the window, not the console; clearing the box gets it ready for the next entry."),
        E("challenge", "Celsius to Fahrenheit box",
          objective="Convert and validate numeric input from a text box.",
          prompt="""
              convert() reads a Celsius value from the line edit and shows `<F>°F` with one decimal in the label
              (F = C * 9 / 5 + 32). If it isn't a number, show `Please enter a number`.
          """,
          example_in='"25" then "warm"', example_out="77.0°F\nPlease enter a number",
          starter=r'''
              from qtsim import QMainWindow, QLineEdit, QPushButton, QLabel


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.line_edit = QLineEdit(self)
                      self.line_edit.setPlaceholderText("Temperature in °C")
                      self.button = QPushButton("Convert", self)
                      self.label = QLabel("", self)
                      self.button.clicked.connect(self.convert)

                  def convert(self):
                      celsius = self.line_edit.text()
                      self.label.setText(f"{celsius * 9 / 5 + 32}°F")


              window = MainWindow()
              for typed in ["25", "warm"]:
                  window.line_edit.setText(typed)
                  window.button.click()
                  print(window.label.text())
          ''',
          hints=["celsius = float(self.line_edit.text()) inside try:", "except ValueError: show the error message",
                 'self.label.setText(f"{fahrenheit:.1f}°F")'],
          tests=[T(expect=["77.0°F", "Please enter a number"]),
                 T(check="(lambda w: (w.line_edit.setText('-40'), w.button.click(), w.label.text())[2])(MainWindow()) == '-40.0°F'"),
                 T(check="(lambda w: (w.line_edit.setText(' 36.6 '), w.button.click(), w.label.text())[2])(MainWindow()) == '97.9°F'")],
          solution=r'''
              from qtsim import QMainWindow, QLineEdit, QPushButton, QLabel


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.line_edit = QLineEdit(self)
                      self.line_edit.setPlaceholderText("Temperature in °C")
                      self.button = QPushButton("Convert", self)
                      self.label = QLabel("", self)
                      self.button.clicked.connect(self.convert)

                  def convert(self):
                      try:
                          celsius = float(self.line_edit.text())
                      except ValueError:
                          self.label.setText("Please enter a number")
                          return
                      fahrenheit = celsius * 9 / 5 + 32
                      self.label.setText(f"{fahrenheit:.1f}°F")


              window = MainWindow()
              for typed in ["25", "warm"]:
                  window.line_edit.setText(typed)
                  window.button.click()
                  print(window.label.text())
          ''',
          explain="text() is a string; float() converts it (spaces are fine) and raises ValueError for anything that isn't a number."),
    ],
)

# ---------------------------------------------------------------- 088
lesson(
    88,
    summary="""
        Style sheets (CSS: cascading style sheets) in PyQt5, more in depth. Three QPushButtons in a QHBoxLayout on a
        central widget (no need to pass self as parent when a layout manager adds them). Instead of styling each
        widget, call `self.setStyleSheet(...)` once on the window, passing a triple-quoted string to keep long
        CSS organised. Selecting a class, `QPushButton{ ... }`, styles every push button: font-size: 40px;
        font-family: Arial; padding: 15px 75px; (space between text and border: top/bottom, then sides);
        margin: 25px; (space around the widget); border: 3px solid; border-radius: 15px; (rounded corners). To style
        a single widget, give it an object name, `self.button1.setObjectName("button1")`, and select it with
        `QPushButton#button1{ background-color: ...; }`. Colours can be names, hex, rgb(...) or hsl(...) (hue,
        saturation, lightness; remove the degree symbol copied from a colour picker). Pseudo-classes such as
        `QPushButton#button1:hover{ ... }` apply only while the mouse is over the button, e.g. 20% more lightness.
    """,
    objectives=[
        "Write a multi-property style sheet in a triple-quoted string",
        "Style all widgets of a class with a selector",
        "Style one widget with setObjectName and #id",
        "Use padding, margin, border, border-radius, colour formats and :hover",
    ],
    why="""
        Good-looking interfaces are easier to use. Qt style sheets reuse CSS, the same language used to style every
        website, so this knowledge carries straight over to web development.
    """,
    terms=["CSS", "style sheet", "selector", "class selector", "object name", "ID selector (#)", "padding", "margin",
           "border", "border-radius", "hex", "rgb", "hsl", "pseudo-class", ":hover"],
    concepts=[
        C("One style sheet for the window", "self.setStyleSheet(\"\"\" ... \"\"\") with several rules styles everything inside; triple quotes keep it readable."),
        C("Class selector", "QPushButton{ ... } applies to every push button."),
        C("Object name + #", "widget.setObjectName(\"button1\") then QPushButton#button1{ ... } targets just that widget."),
        C("Box model", "padding = space between the text and the border; margin = space around the widget; border: 3px solid; border-radius rounds corners."),
        C("Colours", "red, #ff0000, rgb(255, 0, 0) or hsl(0, 100%, 50%). HSL makes it easy to adjust lightness."),
        C(":hover", "A pseudo-class: QPushButton#button1:hover{ ... } applies while the mouse is over the button."),
    ],
    examples=[
        X("Three styled buttons", r'''
            import sys
            from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QHBoxLayout


            class MainWindow(QMainWindow):
                def __init__(self):
                    super().__init__()
                    self.button1 = QPushButton("#1")
                    self.button2 = QPushButton("#2")
                    self.button3 = QPushButton("#3")
                    self.initUI()

                def initUI(self):
                    central_widget = QWidget()
                    self.setCentralWidget(central_widget)

                    hbox = QHBoxLayout()
                    hbox.addWidget(self.button1)
                    hbox.addWidget(self.button2)
                    hbox.addWidget(self.button3)
                    central_widget.setLayout(hbox)

                    self.button1.setObjectName("button1")
                    self.button2.setObjectName("button2")
                    self.button3.setObjectName("button3")

                    self.setStyleSheet("""
                        QPushButton{
                            font-size: 40px;
                            font-family: Arial;
                            padding: 15px 75px;
                            margin: 25px;
                            border: 3px solid;
                            border-radius: 15px;
                        }
                        QPushButton#button1{
                            background-color: hsl(0, 100%, 64%);
                        }
                        QPushButton#button2{
                            background-color: hsl(122, 100%, 64%);
                        }
                        QPushButton#button3{
                            background-color: hsl(204, 100%, 64%);
                        }
                        QPushButton#button1:hover{
                            background-color: hsl(0, 100%, 84%);
                        }
                        QPushButton#button2:hover{
                            background-color: hsl(122, 100%, 84%);
                        }
                        QPushButton#button3:hover{
                            background-color: hsl(204, 100%, 84%);
                        }
                    """)


            def main():
                app = QApplication(sys.argv)
                window = MainWindow()
                window.show()
                sys.exit(app.exec_())


            if __name__ == "__main__":
                main()
        ''', "Hover over each button to see it lighten.", desktop="PyQt5"),
        X("Building style rules with Python (runs here)", r'''
            colors = {"button1": (0, 100, 64), "button2": (122, 100, 64), "button3": (204, 100, 64)}

            rules = ["QPushButton{font-size: 40px; padding: 15px 75px; margin: 25px; border: 3px solid; border-radius: 15px;}"]
            for name, (h, s, l) in colors.items():
                rules.append(f"QPushButton#{name}{{background-color: hsl({h}, {s}%, {l}%);}}")
                rules.append(f"QPushButton#{name}:hover{{background-color: hsl({h}, {s}%, {min(l + 20, 100)}%);}}")

            print("\n".join(rules))
        ''', "In an f-string, {{ and }} produce literal braces. Generating rules avoids copy-paste mistakes."),
    ],
    syntax=[
        S('self.setStyleSheet("""\n    QPushButton{ font-size: 40px; }\n""")', "Style all push buttons"),
        S('self.button1.setObjectName("button1")', "Name a widget"),
        S("QPushButton#button1{ background-color: red; }", "Style one widget"),
        S("padding: 15px 75px;", "Top/bottom, then left/right"),
        S("border: 3px solid; border-radius: 15px;", "Border and rounded corners"),
        S("QPushButton#button1:hover{ ... }", "While hovered"),
        S("hsl(0, 100%, 64%)", "Hue, saturation, lightness"),
    ],
    mistakes=[
        M("Forgetting setObjectName before using #button1.", "The rule matches nothing, so the button keeps the default look."),
        M("Copying hsl values with the degree symbol.", "hsl(0°, 100%, 64%) is invalid; remove the °."),
        M("Missing semicolons or braces.", "One error can make Qt ignore the rest of the rule."),
        M("Confusing padding and margin.", "Padding is inside the border (around the text); margin is outside (between widgets)."),
        M("Styling each widget separately.", "Works, but one window-level style sheet with selectors is shorter and consistent."),
    ],
    accuracy=[
        "Qt style sheets support a subset of web CSS; most common properties (colours, fonts, borders, padding, margin) behave the same.",
        "The name in setObjectName doesn't have to match the variable name; the video keeps them the same for clarity.",
        QT_NOTE,
    ],
    guided=[
        G("Name the button so the #button1 rule applies. Expected output: `button1`.",
          'from qtsim import QPushButton\n\nbutton1 = QPushButton("#1")\nbutton1.___("button1")\nprint(button1.objectName())',
          'from qtsim import QPushButton\n\nbutton1 = QPushButton("#1")\nbutton1.setObjectName("button1")\nprint(button1.objectName())',
          "Which method sets the name used after # in a style sheet?"),
    ],
    check=[
        Q("concept", "What's the difference between QPushButton{...} and QPushButton#button1{...}?", "The first styles every push button; the second only the one whose object name is button1."),
        Q("concept", "padding: 15px 75px; - what do the two numbers mean?", "15 pixels of padding at the top and bottom, 75 pixels on the left and right."),
        Q("predict", "What is printed?", "QPushButton#ok{color: red;}", 'name = "ok"\nprint(f"QPushButton#{name}{{color: red;}}")'),
    ],
    takeaways=[
        "One window style sheet, many rules: selector { property: value; }.",
        "Class selector for all; setObjectName + #name for one.",
        "padding inside, margin outside, border-radius for round corners.",
        "hsl makes lighter/darker variants easy; :hover for mouse-over.",
    ],
    cards=[
        Card("syntax", "Make every QPushButton in the window 40px Arial.", 'self.setStyleSheet("QPushButton{font-size: 40px; font-family: Arial;}")'),
        Card("concept", "Padding vs margin?", "Padding: space between content and border. Margin: space around the widget, outside the border."),
        Card("syntax", "Give only button2 a green background.", 'self.button2.setObjectName("button2")\n# in the style sheet:\nQPushButton#button2{ background-color: green; }'),
        Card("debug", "The #button1 rule has no effect. Why?", "button1 has no object name. Call self.button1.setObjectName(\"button1\")."),
        Card("explain", "Why does the video like HSL colours?", "Hue, saturation and lightness are separate numbers, so making a hover colour lighter is just raising the last value."),
        Card("apply", "Lighten button1 on hover.", "QPushButton#button1:hover{ background-color: hsl(0, 100%, 84%); }"),
    ],
    exercises=[
        E("beginner", "Style every button",
          objective="Write a class-selector rule with several properties.",
          prompt="""
              Set the window's style sheet so every QPushButton has: font-size: 40px; font-family: Arial;
              padding: 15px 75px; margin: 25px; border: 3px solid; border-radius: 15px;
          """,
          example_in="MainWindow().styleSheet()", example_out="QPushButton{ ... six properties ... }",
          starter=r'''
              from qtsim import QMainWindow, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.buttons = [QPushButton(f"#{n}") for n in (1, 2, 3)]
                      self.setStyleSheet("""
                          QPushButton{
                              font-size: 40px;
                          }
                      """)
          ''',
          hints=["Add each property on its own line inside the braces, ending with ;",
                 "padding: 15px 75px; is one property with two values."],
          tests=[T(check="(lambda css: all(p in css for p in ['QPushButton{', 'font-size:40px;', 'font-family:Arial;', 'padding:15px75px;', 'margin:25px;', 'border:3pxsolid;', 'border-radius:15px;']))(''.join(MainWindow().styleSheet().split()))")],
          solution=r'''
              from qtsim import QMainWindow, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.buttons = [QPushButton(f"#{n}") for n in (1, 2, 3)]
                      self.setStyleSheet("""
                          QPushButton{
                              font-size: 40px;
                              font-family: Arial;
                              padding: 15px 75px;
                              margin: 25px;
                              border: 3px solid;
                              border-radius: 15px;
                          }
                      """)
          ''',
          explain="One rule styles all three buttons, because the selector is the class name."),
        E("intermediate", "One colour each",
          objective="Use setObjectName and #id selectors.",
          prompt="""
              Give the buttons the object names button1, button2, button3 and add rules so button1 is red,
              button2 green and button3 blue (background-color).
          """,
          example_in="MainWindow()", example_out="QPushButton#button1{background-color: red;} ...",
          starter=r'''
              from qtsim import QMainWindow, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.button1 = QPushButton("#1")
                      self.button2 = QPushButton("#2")
                      self.button3 = QPushButton("#3")
                      self.setStyleSheet("""
                          QPushButton{ font-size: 40px; }
                      """)
          ''',
          hints=['self.button1.setObjectName("button1") (same for 2 and 3)',
                 "QPushButton#button1{ background-color: red; } and so on, inside the triple-quoted string"],
          tests=[T(check="(lambda w: [w.button1.objectName(), w.button2.objectName(), w.button3.objectName()])(MainWindow()) == ['button1', 'button2', 'button3']"),
                 T(check="(lambda css: all(r in css for r in ['QPushButton#button1{background-color:red;}', 'QPushButton#button2{background-color:green;}', 'QPushButton#button3{background-color:blue;}']))(''.join(MainWindow().styleSheet().split()))")],
          solution=r'''
              from qtsim import QMainWindow, QPushButton


              class MainWindow(QMainWindow):
                  def __init__(self):
                      super().__init__()
                      self.button1 = QPushButton("#1")
                      self.button2 = QPushButton("#2")
                      self.button3 = QPushButton("#3")
                      self.button1.setObjectName("button1")
                      self.button2.setObjectName("button2")
                      self.button3.setObjectName("button3")
                      self.setStyleSheet("""
                          QPushButton{ font-size: 40px; }
                          QPushButton#button1{ background-color: red; }
                          QPushButton#button2{ background-color: green; }
                          QPushButton#button3{ background-color: blue; }
                      """)
          ''',
          explain="Class rules set the shared look; #id rules override single properties for one widget."),
        E("problem", "A rule builder",
          objective="Generate CSS text from Python data.",
          prompt="""
              Write `css_rule(selector, properties)` where properties is a dictionary. It returns the rule on one
              line: `selector{prop: value; prop: value;}` (a space after each colon, a space between properties,
              none before the closing brace).
          """,
          example_in='css_rule("QPushButton#button1", {"background-color": "red", "font-size": "40px"})',
          example_out="'QPushButton#button1{background-color: red; font-size: 40px;}'",
          starter=r'''
              def css_rule(selector, properties):
                  return selector + "{}"


              print(css_rule("QPushButton#button1", {"background-color": "red", "font-size": "40px"}))
          ''',
          hints=['parts = [f"{name}: {value};" for name, value in properties.items()]',
                 'return f"{selector}{{" + " ".join(parts) + "}"'],
          tests=[T(expect=["QPushButton#button1{background-color: red; font-size: 40px;}"]),
                 T(check="css_rule('QLabel', {'color': 'hsl(122, 100%, 64%)'}) == 'QLabel{color: hsl(122, 100%, 64%);}'"),
                 T(check="css_rule('QPushButton', {}) == 'QPushButton{}'")],
          solution=r'''
              def css_rule(selector, properties):
                  parts = [f"{name}: {value};" for name, value in properties.items()]
                  return f"{selector}{{" + " ".join(parts) + "}"


              print(css_rule("QPushButton#button1", {"background-color": "red", "font-size": "40px"}))
          ''',
          explain="Dictionaries keep insertion order, so properties come out in the order you wrote them; {{ in an f-string is a literal brace."),
        E("challenge", "Hover colours with HSL",
          objective="Parse and adjust HSL colours to create :hover rules.",
          prompt="""
              Write `lighter(hsl, amount=20)` that takes a string like `hsl(0, 100%, 64%)` and returns it with the
              lightness raised by amount (capped at 100). Then `hover_rules(colors)` takes {object_name: hsl string}
              and returns a list of rules: for each name, the normal rule
              `QPushButton#name{background-color: <hsl>;}` followed by the hover rule with the lighter colour.
          """,
          example_in='lighter("hsl(0, 100%, 64%)")', example_out="'hsl(0, 100%, 84%)'",
          starter=r'''
              def lighter(hsl, amount=20):
                  return hsl


              def hover_rules(colors):
                  return []


              print(lighter("hsl(0, 100%, 64%)"))
              for rule in hover_rules({"button1": "hsl(0, 100%, 64%)"}):
                  print(rule)
          ''',
          hints=['Strip "hsl(" and ")" then split on ",": h, s, l = hsl[4:-1].split(",")',
                 "l = min(int(l.strip().rstrip('%')) + amount, 100)",
                 'Rebuild with f"hsl({h.strip()}, {s.strip()}, {l}%)"'],
          tests=[T(expect=["hsl(0, 100%, 84%)", "QPushButton#button1{background-color: hsl(0, 100%, 64%);}", "QPushButton#button1:hover{background-color: hsl(0, 100%, 84%);}"]),
                 T(check="lighter('hsl(204, 100%, 90%)') == 'hsl(204, 100%, 100%)' and lighter('hsl(122,80%,40%)', 10) == 'hsl(122, 80%, 50%)'"),
                 T(check="len(hover_rules({'a': 'hsl(1, 2%, 3%)', 'b': 'hsl(4, 5%, 6%)'})) == 4 and hover_rules({'b': 'hsl(4, 5%, 6%)'})[1] == 'QPushButton#b:hover{background-color: hsl(4, 5%, 26%);}'")],
          solution=r'''
              def lighter(hsl, amount=20):
                  h, s, l = hsl.strip()[4:-1].split(",")
                  l = min(int(l.strip().rstrip("%")) + amount, 100)
                  return f"hsl({h.strip()}, {s.strip()}, {l}%)"


              def hover_rules(colors):
                  rules = []
                  for name, color in colors.items():
                      rules.append(f"QPushButton#{name}{{background-color: {color};}}")
                      rules.append(f"QPushButton#{name}:hover{{background-color: {lighter(color)};}}")
                  return rules


              print(lighter("hsl(0, 100%, 64%)"))
              for rule in hover_rules({"button1": "hsl(0, 100%, 64%)"}):
                  print(rule)
          ''',
          explain="This is exactly the video's +20% lightness hover trick, automated for any number of buttons."),
    ],
)

# ---------------------------------------------------------------- 089
lesson(
    89,
    summary="""
        A digital clock widget with PyQt5. Imports: sys; from QtWidgets QApplication, QWidget (the clock is its own
        widget, not a main window), QLabel and QVBoxLayout; from QtCore QTimer, QTime and Qt. class
        DigitalClock(QWidget) creates `self.time_label = QLabel(self)` and `self.timer = QTimer(self)` in __init__,
        then calls initUI, which sets the title "Digital Clock", geometry (600, 400, 300, 100), a QVBoxLayout with
        the label (`self.setLayout(vbox)` works directly on a QWidget), centre alignment, a style sheet for the label
        (font-size: 150px; color: hsl(111, 100%, 50%);) and a black background for the clock. update_time gets
        `current_time = QTime.currentTime().toString("hh:mm:ss AP")` (AP adds AM/PM) and sets the label text. To
        tick every second: `self.timer.timeout.connect(self.update_time)` and `self.timer.start(1000)`; call
        update_time once at startup too. Bonus: a custom font file (DS-DIGIT.TTF): `font_id =
        QFontDatabase.addApplicationFont("DS-DIGIT.TTF")`, `font_family =
        QFontDatabase.applicationFontFamilies(font_id)[0]`, `my_font = QFont(font_family, 150)` and
        `self.time_label.setFont(my_font)`.
    """,
    objectives=[
        "Build a custom widget by subclassing QWidget",
        "Format the current time with QTime.currentTime().toString()",
        "Drive updates with QTimer's timeout signal",
        "Load a custom TrueType font with QFontDatabase",
    ],
    why="""
        Timers are how GUIs do things repeatedly without freezing: clocks, animations, polling, autosave. This is
        also your first complete small app built from the pieces of the previous lessons.
    """,
    terms=["QWidget subclass", "QTimer", "timeout", "start(ms)", "QTime", "currentTime()", "toString", "format string",
           "AP", "QFontDatabase", "TTF"],
    concepts=[
        C("Custom widget", "class DigitalClock(QWidget): a QWidget can be a window on its own and can call self.setLayout directly."),
        C("QTime.currentTime()", "Returns the current time; .toString(\"hh:mm:ss\") formats it (hh hours, mm minutes, ss seconds)."),
        C("AP", "Adding AP to the format shows AM/PM and switches the hours to a 12-hour clock."),
        C("QTimer", "Emits its timeout signal every interval: timer.timeout.connect(self.update_time); timer.start(1000) for every 1000 ms."),
        C("Custom fonts", "QFontDatabase.addApplicationFont(path) loads a .ttf file and returns an id (-1 on failure); applicationFontFamilies(id)[0] is the family name to use in QFont."),
    ],
    examples=[
        X("The digital clock", r'''
            import sys
            from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
            from PyQt5.QtCore import QTimer, QTime, Qt
            from PyQt5.QtGui import QFont, QFontDatabase


            class DigitalClock(QWidget):
                def __init__(self):
                    super().__init__()
                    self.time_label = QLabel(self)
                    self.timer = QTimer(self)
                    self.initUI()

                def initUI(self):
                    self.setWindowTitle("Digital Clock")
                    self.setGeometry(600, 400, 300, 100)

                    vbox = QVBoxLayout()
                    vbox.addWidget(self.time_label)
                    self.setLayout(vbox)

                    self.time_label.setAlignment(Qt.AlignCenter)
                    self.time_label.setStyleSheet("font-size: 150px;"
                                                  "color: hsl(111, 100%, 50%);")
                    self.setStyleSheet("background-color: black;")

                    font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
                    if font_id != -1:
                        font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
                        my_font = QFont(font_family, 150)
                        self.time_label.setFont(my_font)

                    self.timer.timeout.connect(self.update_time)
                    self.timer.start(1000)
                    self.update_time()

                def update_time(self):
                    current_time = QTime.currentTime().toString("hh:mm:ss AP")
                    self.time_label.setText(current_time)


            if __name__ == "__main__":
                app = QApplication(sys.argv)
                clock = DigitalClock()
                clock.show()
                sys.exit(app.exec_())
        ''', "Download a .ttf font (the video uses DS-Digital) into the project folder for the bonus part; the `if font_id != -1` check (beyond the video) keeps the default font if the file is missing.", desktop="PyQt5"),
        X("Formatting times (runs here)", r'''
            from qtsim import QTime, QTimer

            for t in [QTime(7, 45, 3), QTime(0, 5, 9), QTime(12, 0, 0), QTime(19, 30, 59)]:
                print(t.toString("hh:mm:ss"), "|", t.toString("hh:mm:ss AP"))

            ticks = []
            timer = QTimer()
            timer.timeout.connect(lambda: ticks.append("tick"))
            timer.start(1000)
            for _ in range(3):
                timer.timeout.emit()      # pretend three seconds passed
            print(timer.interval(), timer.isActive(), ticks)
        ''', "With AP, 00:05 becomes 12:05:09 AM and 19:30 becomes 07:30:59 PM. The simulator's timer doesn't tick by itself, so we emit timeout manually. " + QT_NOTE),
    ],
    syntax=[
        S("class DigitalClock(QWidget):", "A custom widget"),
        S("self.timer = QTimer(self)", "Create a timer"),
        S('QTime.currentTime().toString("hh:mm:ss AP")', "Current time as text"),
        S("self.timer.timeout.connect(self.update_time)", "What to do on each tick"),
        S("self.timer.start(1000)", "Tick every 1000 ms"),
        S('font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")', "Load a font file"),
        S("QFontDatabase.applicationFontFamilies(font_id)[0]", "Its family name"),
    ],
    mistakes=[
        M("Using time.sleep in a loop to update the clock.", "That freezes the GUI (the event loop can't run). Use QTimer."),
        M("Forgetting timer.start(1000).", "Connecting timeout isn't enough; the timer must be started."),
        M("Not calling update_time() once at startup.", "The label is empty for the first second."),
        M("Copying hsl values with the degree symbol.", "Remove the °: hsl(111, 100%, 50%)."),
        M("Using the font file name as the family name.", "The family name comes from applicationFontFamilies(font_id)[0]; it often differs from the file name."),
    ],
    accuracy=[
        "addApplicationFont returns -1 if the file can't be loaded; then applicationFontFamilies(-1) is empty and [0] raises IndexError, so check the id (the video assumes the file is there).",
        "QTimer intervals are in milliseconds and aren't perfectly precise; for a clock that's fine because each tick reads the real current time.",
        QT_NOTE,
    ],
    guided=[
        G("Format the time with AM/PM. Expected output: `07:05:09 PM`.",
          'from qtsim import QTime\n\nt = QTime(19, 5, 9)\nprint(t.toString("hh:mm:ss ___"))',
          'from qtsim import QTime\n\nt = QTime(19, 5, 9)\nprint(t.toString("hh:mm:ss AP"))',
          "Two capital letters that stand for ante/post meridiem."),
    ],
    check=[
        Q("predict", "What is printed?", "12:00:00 PM", 'from qtsim import QTime\nprint(QTime(12, 0, 0).toString("hh:mm:ss AP"))'),
        Q("concept", "Why use QTimer instead of a while loop with time.sleep(1)?", "A sleep loop blocks the event loop and freezes the window; QTimer emits timeout from the event loop, so the GUI stays responsive."),
        Q("concept", "What does timer.start(1000) do?", "Starts the timer so it emits its timeout signal every 1000 milliseconds (every second)."),
    ],
    takeaways=[
        "Subclass QWidget for a standalone widget; setLayout works directly.",
        "QTime.currentTime().toString(\"hh:mm:ss AP\").",
        "timer.timeout.connect(slot) + timer.start(ms).",
        "Custom fonts: addApplicationFont -> applicationFontFamilies -> QFont.",
    ],
    cards=[
        Card("syntax", "Update self.update_time every second.", "self.timer.timeout.connect(self.update_time)\nself.timer.start(1000)"),
        Card("concept", "What does the AP in \"hh:mm:ss AP\" do?", "Adds AM or PM and switches the hours to a 12-hour clock."),
        Card("predict", "What is printed?", "00:05:09", 'from qtsim import QTime\nprint(QTime(0, 5, 9).toString("hh:mm:ss"))'),
        Card("debug", "The clock shows the time once and never changes. What's missing?", "self.timer.start(1000) (and the timeout -> update_time connection)."),
        Card("explain", "Why does DigitalClock inherit from QWidget rather than QMainWindow?", "It's a single self-contained widget; QWidget can be shown as a window and lets you call setLayout directly."),
        Card("apply", "Load DS-DIGIT.TTF and use it at size 150 on the time label.", 'font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")\nfamily = QFontDatabase.applicationFontFamilies(font_id)[0]\nself.time_label.setFont(QFont(family, 150))'),
    ],
    exercises=[
        E("beginner", "Clock text",
          objective="Format a QTime the way the clock does.",
          prompt="""
              Write `clock_text(time)` returning the time formatted as `hh:mm:ss AP`, and use it in update_time to
              set the label (update_time takes the time as a parameter here so it can be tested; the real clock
              passes QTime.currentTime()).
          """,
          example_in="clock_text(QTime(19, 5, 9))", example_out="'07:05:09 PM'",
          starter=r'''
              from qtsim import QWidget, QLabel, QTime


              def clock_text(time):
                  return ""


              class DigitalClock(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time_label = QLabel(self)

                  def update_time(self, time):
                      pass


              clock = DigitalClock()
              clock.update_time(QTime(7, 45, 0))
              print(clock.time_label.text())
          ''',
          hints=['return time.toString("hh:mm:ss AP")', "self.time_label.setText(clock_text(time))"],
          tests=[T(expect=["07:45:00 AM"]),
                 T(check="clock_text(QTime(19, 5, 9)) == '07:05:09 PM' and clock_text(QTime(0, 0, 1)) == '12:00:01 AM'")],
          solution=r'''
              from qtsim import QWidget, QLabel, QTime


              def clock_text(time):
                  return time.toString("hh:mm:ss AP")


              class DigitalClock(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time_label = QLabel(self)

                  def update_time(self, time):
                      self.time_label.setText(clock_text(time))


              clock = DigitalClock()
              clock.update_time(QTime(7, 45, 0))
              print(clock.time_label.text())
          ''',
          explain="toString does the formatting, including the 12-hour conversion when AP is present."),
        E("intermediate", "Make it tick",
          objective="Connect and start a QTimer.",
          prompt="""
              In initUI connect the timer's timeout signal to update_time, start it with a 1000 ms interval, and call
              update_time once immediately. (Here update_time counts calls in self.ticks so it can be tested.)
          """,
          example_in="DigitalClock(); timeout emitted twice", example_out="ticks == 3 (1 at startup + 2)",
          starter=r'''
              from qtsim import QWidget, QLabel, QTimer, QTime


              class DigitalClock(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time_label = QLabel(self)
                      self.timer = QTimer(self)
                      self.ticks = 0
                      self.initUI()

                  def initUI(self):
                      self.setWindowTitle("Digital Clock")

                  def update_time(self):
                      self.ticks += 1
                      self.time_label.setText(QTime.currentTime().toString("hh:mm:ss AP"))


              clock = DigitalClock()
              clock.timer.timeout.emit()
              clock.timer.timeout.emit()
              print(clock.ticks)
          ''',
          hints=["self.timer.timeout.connect(self.update_time)", "self.timer.start(1000) and then self.update_time()"],
          tests=[T(expect=["3"]),
                 T(check="DigitalClock().timer.isActive() and DigitalClock().timer.interval() == 1000"),
                 T(check="len(DigitalClock().time_label.text()) == 11", name="label filled at startup")],
          solution=r'''
              from qtsim import QWidget, QLabel, QTimer, QTime


              class DigitalClock(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time_label = QLabel(self)
                      self.timer = QTimer(self)
                      self.ticks = 0
                      self.initUI()

                  def initUI(self):
                      self.setWindowTitle("Digital Clock")
                      self.timer.timeout.connect(self.update_time)
                      self.timer.start(1000)
                      self.update_time()

                  def update_time(self):
                      self.ticks += 1
                      self.time_label.setText(QTime.currentTime().toString("hh:mm:ss AP"))


              clock = DigitalClock()
              clock.timer.timeout.emit()
              clock.timer.timeout.emit()
              print(clock.ticks)
          ''',
          explain="Every timeout calls update_time; the extra call at startup avoids an empty label for the first second."),
        E("problem", "12-hour clock by hand",
          objective="Implement the AM/PM conversion yourself.",
          prompt="""
              Without toString, write `to_12_hour(h, m, s)` returning `hh:mm:ss AM/PM` with two-digit fields.
              Hour 0 is 12 AM, 12 is 12 PM, 13 is 01 PM.
          """,
          example_in="to_12_hour(19, 5, 9)", example_out="'07:05:09 PM'",
          starter=r'''
              def to_12_hour(h, m, s):
                  return f"{h}:{m}:{s}"


              print(to_12_hour(19, 5, 9))
          ''',
          hints=['period = "AM" if h < 12 else "PM"', "hour = h % 12, and if that's 0 use 12 (h % 12 or 12)",
                 'f"{hour:02}:{m:02}:{s:02} {period}"'],
          tests=[T(expect=["07:05:09 PM"]),
                 T(check="to_12_hour(0, 0, 0) == '12:00:00 AM' and to_12_hour(12, 30, 0) == '12:30:00 PM' and to_12_hour(11, 59, 59) == '11:59:59 AM'"),
                 T(check="all(to_12_hour(h, m, s) == __import__('qtsim').QTime(h, m, s).toString('hh:mm:ss AP') for h in range(24) for m in (0, 7) for s in (0, 59))", name="matches QTime for every hour")],
          solution=r'''
              def to_12_hour(h, m, s):
                  period = "AM" if h < 12 else "PM"
                  hour = h % 12 or 12
                  return f"{hour:02}:{m:02}:{s:02} {period}"


              print(to_12_hour(19, 5, 9))
          ''',
          explain="% 12 maps 13-23 to 1-11 and 0/12 to 0; `or 12` turns that 0 into 12. :02 adds the leading zeros."),
        E("challenge", "Custom font with a fallback",
          objective="Use QFontDatabase safely.",
          prompt="""
              Write `load_font(path, size)` that loads a .ttf file with QFontDatabase.addApplicationFont. If it
              fails (id -1) return QFont("Arial", size); otherwise return QFont(<first family>, size).
          """,
          example_in='load_font("DS-DIGIT.TTF", 150)', example_out="QFont family 'DS-DIGIT', size 150",
          starter=r'''
              from qtsim import QFont, QFontDatabase

              with open("DS-DIGIT.TTF", "w") as f:    # setup: a pretend font file
                  f.write("pretend font data")


              def load_font(path, size):
                  font_id = QFontDatabase.addApplicationFont(path)
                  font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
                  return QFont(font_family, size)


              print(load_font("DS-DIGIT.TTF", 150).family())
              print(load_font("missing.ttf", 150).family())
          ''',
          hints=["if font_id == -1: return QFont(\"Arial\", size)",
                 "Only call applicationFontFamilies(font_id)[0] when the id is valid."],
          tests=[T(expect=["DS-DIGIT", "Arial"]),
                 T(check="load_font('nope.ttf', 42).pointSize() == 42 and load_font('DS-DIGIT.TTF', 99).pointSize() == 99")],
          solution=r'''
              from qtsim import QFont, QFontDatabase

              with open("DS-DIGIT.TTF", "w") as f:    # setup: a pretend font file
                  f.write("pretend font data")


              def load_font(path, size):
                  font_id = QFontDatabase.addApplicationFont(path)
                  if font_id == -1:
                      return QFont("Arial", size)
                  font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
                  return QFont(font_family, size)


              print(load_font("DS-DIGIT.TTF", 150).family())
              print(load_font("missing.ttf", 150).family())
          ''',
          explain="The video's code crashes with IndexError if the font file is missing; checking for -1 keeps the clock working with a default font."),
    ],
)

# ---------------------------------------------------------------- 090
lesson(
    90,
    summary="""
        A stopwatch with PyQt5. Imports: QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout and,
        from QtCore, QTimer (emits a signal after an interval), QTime and Qt. class Stopwatch(QWidget) creates
        `self.time = QTime(0, 0, 0, 0)` (hours, minutes, seconds, milliseconds), a time label "00:00:00.00", start,
        stop and reset buttons and a QTimer, then calls initUI. initUI sets the title, puts the label in a
        QVBoxLayout and the three buttons in a QHBoxLayout that is added to the vbox with addLayout, centres the
        label and applies a style sheet (QPushButton, QLabel{font-size: 120px; background-color: hsl(...);
        border-radius: 20px;} and a combined selector `QPushButton, QLabel{padding: 20px; font-weight: bold;}`).
        Signals: start/stop/reset clicked -> start, stop, reset; timer timeout -> update_display. start() calls
        self.timer.start(10) (every 10 ms), stop() calls self.timer.stop(). format_time(time) reads time.hour(),
        minute(), second() and msec() // 10 (two digits) and returns f"{hours:02}:{minutes:02}:{seconds:02}.
        {milliseconds:02}". update_display does `self.time = self.time.addMSecs(10)` and sets the label to
        format_time(self.time). reset() stops the timer, sets self.time = QTime(0, 0, 0, 0) and updates the label.
    """,
    objectives=[
        "Combine vertical and horizontal layouts with addLayout",
        "Style several widget types with combined selectors",
        "Use QTime to accumulate elapsed time with addMSecs",
        "Format a duration with zero-padded fields and connect start/stop/reset",
    ],
    why="""
        A stopwatch ties together everything from the PyQt5 lessons: widgets, layouts, styles, signals and timers.
        The state machine (running, stopped, reset) is a pattern you'll reuse in many apps.
    """,
    terms=["QTime(0, 0, 0, 0)", "addMSecs", "hour()", "minute()", "second()", "msec()", "addLayout",
           "combined selector", "timer.start(10)", "timer.stop()", "format specifier :02"],
    concepts=[
        C("QTime as a duration", "Start from QTime(0, 0, 0, 0) and add 10 ms on every tick with time = time.addMSecs(10) (it returns a new QTime)."),
        C("Nested layouts", "hbox (buttons side by side) is added to vbox with vbox.addLayout(hbox), under the label."),
        C("Combined selectors", "\"QPushButton, QLabel{ padding: 20px; }\" applies the same properties to both classes."),
        C("format_time", "hour(), minute(), second(), msec(); msec() // 10 turns 3-digit milliseconds into 2-digit hundredths; :02 adds leading zeros."),
        C("start / stop / reset", "start: timer.start(10). stop: timer.stop(). reset: stop, set time back to QTime(0, 0, 0, 0) and refresh the label."),
    ],
    examples=[
        X("The stopwatch", r'''
            import sys
            from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton,
                                         QVBoxLayout, QHBoxLayout)
            from PyQt5.QtCore import QTimer, QTime, Qt


            class Stopwatch(QWidget):
                def __init__(self):
                    super().__init__()
                    self.time = QTime(0, 0, 0, 0)
                    self.time_label = QLabel("00:00:00.00", self)
                    self.start_button = QPushButton("Start", self)
                    self.stop_button = QPushButton("Stop", self)
                    self.reset_button = QPushButton("Reset", self)
                    self.timer = QTimer(self)
                    self.initUI()

                def initUI(self):
                    self.setWindowTitle("Stopwatch")

                    vbox = QVBoxLayout()
                    vbox.addWidget(self.time_label)
                    self.setLayout(vbox)
                    self.time_label.setAlignment(Qt.AlignCenter)

                    hbox = QHBoxLayout()
                    hbox.addWidget(self.start_button)
                    hbox.addWidget(self.stop_button)
                    hbox.addWidget(self.reset_button)
                    vbox.addLayout(hbox)

                    self.setStyleSheet("""
                        QPushButton, QLabel{
                            padding: 20px;
                            font-weight: bold;
                            font-family: calibri;
                        }
                        QPushButton{
                            font-size: 50px;
                        }
                        QLabel{
                            font-size: 120px;
                            background-color: hsl(200, 100%, 85%);
                            border-radius: 20px;
                        }
                    """)

                    self.start_button.clicked.connect(self.start)
                    self.stop_button.clicked.connect(self.stop)
                    self.reset_button.clicked.connect(self.reset)
                    self.timer.timeout.connect(self.update_display)

                def start(self):
                    self.timer.start(10)

                def stop(self):
                    self.timer.stop()

                def reset(self):
                    self.timer.stop()
                    self.time = QTime(0, 0, 0, 0)
                    self.time_label.setText(self.format_time(self.time))

                def format_time(self, time):
                    hours = time.hour()
                    minutes = time.minute()
                    seconds = time.second()
                    milliseconds = time.msec() // 10
                    return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"

                def update_display(self):
                    self.time = self.time.addMSecs(10)
                    self.time_label.setText(self.format_time(self.time))


            if __name__ == "__main__":
                app = QApplication(sys.argv)
                stopwatch = Stopwatch()
                stopwatch.show()
                sys.exit(app.exec_())
        ''', "Start, stop, start again, reset.", desktop="PyQt5"),
        X("QTime arithmetic (runs here)", r'''
            from qtsim import QTime

            t = QTime(0, 0, 0, 0)
            for _ in range(6234):          # 6234 ticks of 10 ms
                t = t.addMSecs(10)
            print(t.hour(), t.minute(), t.second(), t.msec())
            print(f"{t.hour():02}:{t.minute():02}:{t.second():02}.{t.msec() // 10:02}")
        ''', "62,340 ms is 1 minute, 2 seconds and 340 ms, shown as 00:01:02.34. " + QT_NOTE),
    ],
    syntax=[
        S("self.time = QTime(0, 0, 0, 0)", "h, m, s, ms"),
        S("self.time = self.time.addMSecs(10)", "Add 10 ms (returns a new QTime)"),
        S("vbox.addLayout(hbox)", "Nest a layout"),
        S('"QPushButton, QLabel{ padding: 20px; }"', "Combined selector"),
        S("self.timer.start(10)", "Tick every 10 ms"),
        S('f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"', "Zero-padded display"),
    ],
    mistakes=[
        M("Calling self.time.addMSecs(10) without assigning.", "addMSecs returns a new QTime; the stored time doesn't change. Write self.time = self.time.addMSecs(10)."),
        M("Showing msec() directly.", "It has three digits (0-999). Use msec() // 10 for hundredths, as in the video."),
        M("Forgetting :02.", "5 seconds shows as 5 instead of 05, so the display jumps around."),
        M("Reset without stopping the timer.", "The time goes back to zero and immediately keeps counting."),
        M("Adding the button row with addWidget(hbox).", "Layouts are added with addLayout."),
    ],
    accuracy=[
        "QTimer at 10 ms isn't perfectly accurate, so a long run can drift a little from real time; precise stopwatches measure elapsed time with a clock (e.g. QElapsedTimer or time.perf_counter, lesson 71).",
        "QTime wraps around after 24 hours; for longer durations you'd count milliseconds yourself.",
        QT_NOTE,
    ],
    guided=[
        G("Make the stored time move forward 10 ms. Expected output: `0 10`.",
          "from qtsim import QTime\n\ntime = QTime(0, 0, 0, 0)\ntime = time.___(10)\nprint(time.second(), time.msec())",
          "from qtsim import QTime\n\ntime = QTime(0, 0, 0, 0)\ntime = time.addMSecs(10)\nprint(time.second(), time.msec())",
          "QTime has a method that adds milliseconds and returns the new time."),
    ],
    check=[
        Q("predict", "What is printed?", "00:00:05.07", 'from qtsim import QTime\nt = QTime(0, 0, 5, 70)\nprint(f"{t.hour():02}:{t.minute():02}:{t.second():02}.{t.msec() // 10:02}")'),
        Q("predict", "What is printed?", "0", "from qtsim import QTime\nt = QTime(0, 0, 0, 0)\nt.addMSecs(10)\nprint(t.msec())"),
        Q("concept", "How are the three buttons placed in a row under the label?", "They're added to a QHBoxLayout, and that layout is added to the vertical layout with vbox.addLayout(hbox)."),
    ],
    takeaways=[
        "QTime(0, 0, 0, 0) + addMSecs(10) each tick (reassign!).",
        "msec() // 10 and :02 give a steady 00:00:00.00 display.",
        "Nest layouts with addLayout; combine selectors with commas.",
        "start -> timer.start(10), stop -> timer.stop(), reset -> stop + zero + refresh.",
    ],
    cards=[
        Card("syntax", "Advance self.time by 10 milliseconds.", "self.time = self.time.addMSecs(10)"),
        Card("concept", "Why msec() // 10 in format_time?", "msec() is 0-999 (three digits); // 10 gives hundredths (two digits) for the display."),
        Card("predict", "What is printed?", "01:02:03.04", 'h, m, s, ms = 1, 2, 3, 40\nprint(f"{h:02}:{m:02}:{s:02}.{ms // 10:02}")'),
        Card("debug", "The stopwatch display never changes even though update_display runs. Why?", "addMSecs returns a new QTime; assign it: self.time = self.time.addMSecs(10).", "def update_display(self):\n    self.time.addMSecs(10)\n    self.time_label.setText(self.format_time(self.time))"),
        Card("explain", "What must reset() do, in order?", "Stop the timer, set self.time back to QTime(0, 0, 0, 0), then update the label with the formatted zero time."),
        Card("apply", "Style buttons and labels with the same padding.", '"QPushButton, QLabel{ padding: 20px; }"'),
    ],
    exercises=[
        E("beginner", "format_time",
          objective="Format a QTime as a stopwatch display.",
          prompt="""
              Write `format_time(time)` returning `hh:mm:ss.cc` where cc is msec() // 10, every field with two digits.
          """,
          example_in="format_time(QTime(0, 1, 2, 340))", example_out="'00:01:02.34'",
          starter=r'''
              from qtsim import QTime


              def format_time(time):
                  return f"{time.hour()}:{time.minute()}:{time.second()}.{time.msec()}"


              print(format_time(QTime(0, 1, 2, 340)))
          ''',
          hints=["milliseconds = time.msec() // 10", 'Use :02 in each placeholder: f"{hours:02}:..."'],
          tests=[T(expect=["00:01:02.34"]),
                 T(check="format_time(QTime(0, 0, 0, 0)) == '00:00:00.00' and format_time(QTime(13, 5, 9, 999)) == '13:05:09.99'")],
          solution=r'''
              from qtsim import QTime


              def format_time(time):
                  hours = time.hour()
                  minutes = time.minute()
                  seconds = time.second()
                  milliseconds = time.msec() // 10
                  return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"


              print(format_time(QTime(0, 1, 2, 340)))
          ''',
          explain="Zero-padding keeps the display a fixed width; // 10 shows hundredths of a second."),
        E("intermediate", "update_display",
          objective="Accumulate time on each timer tick.",
          prompt="""
              Connect the timer's timeout to update_display, which adds 10 ms to self.time and shows it in the label
              with format_time.
          """,
          example_in="150 ticks", example_out="00:00:01.50",
          starter=r'''
              from qtsim import QWidget, QLabel, QTimer, QTime


              def format_time(time):
                  return f"{time.hour():02}:{time.minute():02}:{time.second():02}.{time.msec() // 10:02}"


              class Stopwatch(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time = QTime(0, 0, 0, 0)
                      self.time_label = QLabel("00:00:00.00", self)
                      self.timer = QTimer(self)

                  def update_display(self):
                      self.time.addMSecs(10)
                      self.time_label.setText(format_time(self.time))


              stopwatch = Stopwatch()
              for _ in range(150):
                  stopwatch.timer.timeout.emit()   # 150 ticks of 10 ms
              print(stopwatch.time_label.text())
          ''',
          hints=["self.timer.timeout.connect(self.update_display) in __init__",
                 "addMSecs returns a new QTime: self.time = self.time.addMSecs(10)"],
          tests=[T(expect=["00:00:01.50"]),
                 T(check="(lambda s: ([s.timer.timeout.emit() for _ in range(6234)], s.time_label.text())[1])(Stopwatch()) == '00:01:02.34'")],
          solution=r'''
              from qtsim import QWidget, QLabel, QTimer, QTime


              def format_time(time):
                  return f"{time.hour():02}:{time.minute():02}:{time.second():02}.{time.msec() // 10:02}"


              class Stopwatch(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time = QTime(0, 0, 0, 0)
                      self.time_label = QLabel("00:00:00.00", self)
                      self.timer = QTimer(self)
                      self.timer.timeout.connect(self.update_display)

                  def update_display(self):
                      self.time = self.time.addMSecs(10)
                      self.time_label.setText(format_time(self.time))


              stopwatch = Stopwatch()
              for _ in range(150):
                  stopwatch.timer.timeout.emit()   # 150 ticks of 10 ms
              print(stopwatch.time_label.text())
          ''',
          explain="Two bugs in one: the signal wasn't connected and addMSecs' result was thrown away."),
        E("problem", "Start, stop, reset",
          objective="Wire buttons to timer control methods.",
          prompt="""
              Connect the three buttons. start() starts the timer every 10 ms, stop() stops it, reset() stops it,
              sets self.time back to QTime(0, 0, 0, 0) and shows `00:00:00.00`.
          """,
          example_in="Start, 50 ticks, Stop, Reset", example_out="00:00:00.50 then 00:00:00.00",
          starter=r'''
              from qtsim import QWidget, QLabel, QPushButton, QTimer, QTime


              def format_time(time):
                  return f"{time.hour():02}:{time.minute():02}:{time.second():02}.{time.msec() // 10:02}"


              class Stopwatch(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time = QTime(0, 0, 0, 0)
                      self.time_label = QLabel("00:00:00.00", self)
                      self.start_button = QPushButton("Start", self)
                      self.stop_button = QPushButton("Stop", self)
                      self.reset_button = QPushButton("Reset", self)
                      self.timer = QTimer(self)
                      self.timer.timeout.connect(self.update_display)

                  def start(self):
                      pass

                  def stop(self):
                      pass

                  def reset(self):
                      pass

                  def update_display(self):
                      self.time = self.time.addMSecs(10)
                      self.time_label.setText(format_time(self.time))


              sw = Stopwatch()
              sw.start_button.click()
              for _ in range(50):
                  if sw.timer.isActive():
                      sw.timer.timeout.emit()
              sw.stop_button.click()
              print(sw.time_label.text(), sw.timer.isActive())
              sw.reset_button.click()
              print(sw.time_label.text())
          ''',
          hints=["In __init__: self.start_button.clicked.connect(self.start) (and stop, reset)",
                 "start: self.timer.start(10); stop: self.timer.stop()",
                 "reset: self.timer.stop(); self.time = QTime(0, 0, 0, 0); self.time_label.setText(format_time(self.time))"],
          tests=[T(expect=["00:00:00.50 False", "00:00:00.00"]),
                 T(check="(lambda s: (s.start_button.click(), s.timer.interval())[1])(Stopwatch()) == 10"),
                 T(check="(lambda s: (s.start_button.click(), s.reset_button.click(), s.timer.isActive(), s.time == QTime(0, 0, 0, 0))[2:])(Stopwatch()) == (False, True)", name="reset stops and zeroes")],
          solution=r'''
              from qtsim import QWidget, QLabel, QPushButton, QTimer, QTime


              def format_time(time):
                  return f"{time.hour():02}:{time.minute():02}:{time.second():02}.{time.msec() // 10:02}"


              class Stopwatch(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time = QTime(0, 0, 0, 0)
                      self.time_label = QLabel("00:00:00.00", self)
                      self.start_button = QPushButton("Start", self)
                      self.stop_button = QPushButton("Stop", self)
                      self.reset_button = QPushButton("Reset", self)
                      self.timer = QTimer(self)
                      self.timer.timeout.connect(self.update_display)
                      self.start_button.clicked.connect(self.start)
                      self.stop_button.clicked.connect(self.stop)
                      self.reset_button.clicked.connect(self.reset)

                  def start(self):
                      self.timer.start(10)

                  def stop(self):
                      self.timer.stop()

                  def reset(self):
                      self.timer.stop()
                      self.time = QTime(0, 0, 0, 0)
                      self.time_label.setText(format_time(self.time))

                  def update_display(self):
                      self.time = self.time.addMSecs(10)
                      self.time_label.setText(format_time(self.time))


              sw = Stopwatch()
              sw.start_button.click()
              for _ in range(50):
                  if sw.timer.isActive():
                      sw.timer.timeout.emit()
              sw.stop_button.click()
              print(sw.time_label.text(), sw.timer.isActive())
              sw.reset_button.click()
              print(sw.time_label.text())
          ''',
          explain="The timer is the stopwatch's motor: start and stop control it, reset also rewinds the stored time."),
        E("challenge", "Lap times",
          objective="Extend the stopwatch with laps.",
          prompt="""
              Add a lap feature: `lap()` appends the current formatted time to `self.laps` and sets `self.laps_label`
              to the laps joined by newlines, numbered like `1. 00:00:01.00`. reset() must also clear the laps
              (empty list and empty label). The starter already has everything except lap() and the reset changes.
          """,
          example_in="100 ticks, lap, 50 ticks, lap", example_out="1. 00:00:01.00\n2. 00:00:01.50",
          starter=r'''
              from qtsim import QWidget, QLabel, QTimer, QTime


              def format_time(time):
                  return f"{time.hour():02}:{time.minute():02}:{time.second():02}.{time.msec() // 10:02}"


              class Stopwatch(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time = QTime(0, 0, 0, 0)
                      self.time_label = QLabel("00:00:00.00", self)
                      self.laps_label = QLabel("", self)
                      self.laps = []
                      self.timer = QTimer(self)
                      self.timer.timeout.connect(self.update_display)

                  def update_display(self):
                      self.time = self.time.addMSecs(10)
                      self.time_label.setText(format_time(self.time))

                  def lap(self):
                      pass

                  def reset(self):
                      self.timer.stop()
                      self.time = QTime(0, 0, 0, 0)
                      self.time_label.setText(format_time(self.time))


              sw = Stopwatch()
              for ticks in (100, 50):
                  for _ in range(ticks):
                      sw.timer.timeout.emit()
                  sw.lap()
              print(sw.laps_label.text())
          ''',
          hints=["self.laps.append(format_time(self.time))",
                 'lines = [f"{i}. {t}" for i, t in enumerate(self.laps, start=1)] and "\\n".join(lines)',
                 'In reset: self.laps = [] (or .clear()) and self.laps_label.setText("")'],
          tests=[T(expect=["1. 00:00:01.00", "2. 00:00:01.50"]),
                 T(check="(lambda s: (s.lap(), s.reset(), s.laps, s.laps_label.text())[2:])(Stopwatch()) == ([], '')", name="reset clears laps"),
                 T(check="(lambda s: (s.lap(), s.laps)[1])(Stopwatch()) == ['00:00:00.00']")],
          solution=r'''
              from qtsim import QWidget, QLabel, QTimer, QTime


              def format_time(time):
                  return f"{time.hour():02}:{time.minute():02}:{time.second():02}.{time.msec() // 10:02}"


              class Stopwatch(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.time = QTime(0, 0, 0, 0)
                      self.time_label = QLabel("00:00:00.00", self)
                      self.laps_label = QLabel("", self)
                      self.laps = []
                      self.timer = QTimer(self)
                      self.timer.timeout.connect(self.update_display)

                  def update_display(self):
                      self.time = self.time.addMSecs(10)
                      self.time_label.setText(format_time(self.time))

                  def lap(self):
                      self.laps.append(format_time(self.time))
                      lines = [f"{i}. {t}" for i, t in enumerate(self.laps, start=1)]
                      self.laps_label.setText("\n".join(lines))

                  def reset(self):
                      self.timer.stop()
                      self.time = QTime(0, 0, 0, 0)
                      self.time_label.setText(format_time(self.time))
                      self.laps = []
                      self.laps_label.setText("")


              sw = Stopwatch()
              for ticks in (100, 50):
                  for _ in range(ticks):
                      sw.timer.timeout.emit()
                  sw.lap()
              print(sw.laps_label.text())
          ''',
          explain="Laps are just snapshots of the formatted time; enumerate(start=1) numbers them like a real stopwatch."),
    ],
)
