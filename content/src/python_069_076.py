from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 069
lesson(
    69,
    summary="""
        Writing (outputting) files: plain text, JSON and CSV. For text, choose a relative or absolute
        file_path such as "output.txt" and write `with open(file_path, "w") as file: file.write(text_data)`.
        The with statement closes the file for you when the block ends. Modes: "w" writes (overwriting),
        "x" writes only if the file doesn't exist yet (otherwise FileExistsError, which you can catch), "a"
        appends (add "\\n" to put new data on a new line) and "r" reads (next video). write() needs a string,
        so writing a list raises TypeError: loop over it and write each item, followed by "\\n" or a space.
        JSON (key-value pairs, e.g. an employee dictionary): `import json` and `json.dump(employee, file,
        indent=4)`. CSV (comma-separated values, like a spreadsheet): `import csv`, a 2D list of rows,
        `writer = csv.writer(file)` and `writer.writerow(row)` for each row; open the file with newline=""
        to avoid blank lines between rows.
    """,
    objectives=[
        "Write text to a file with open() in a with block",
        "Choose between the w, x and a modes and handle FileExistsError",
        "Write the items of a list, one per line",
        "Output a dictionary as JSON and a 2D list as CSV",
    ],
    why="""
        Saving results, logs, settings and exported data are everyday programming jobs. Writing files is
        how your programs remember things after they finish.
    """,
    terms=["with statement", "open()", "file object", "mode", "w", "x", "a", "FileExistsError", "JSON", "json.dump", "CSV", "csv.writer", "writerow"],
    concepts=[
        C("with open(...) as file", "open() returns a file object; `as file` names it. The with statement closes the file automatically when the block ends, even if an error happens."),
        C("Modes", "\"w\" write (creates or overwrites), \"x\" write only if the file doesn't exist (FileExistsError otherwise), \"a\" append to the end, \"r\" read."),
        C("write() takes a string", "file.write(text) writes exactly that text, with no newline added. Collections must be looped over; add \"\\n\" yourself for separate lines."),
        C("JSON", "A text format of key-value pairs, perfect for dictionaries. json.dump(data, file, indent=4) writes it neatly indented."),
        C("CSV", "Comma-separated values: rows and columns like a spreadsheet. csv.writer(file) creates a writer; writer.writerow(row) writes one list as one line. Use newline=\"\" in open()."),
    ],
    examples=[
        X("Write, then append", r'''
            text_data = "I like pizza!"
            file_path = "output.txt"

            with open(file_path, "w") as file:
                file.write(text_data)
            print(f"Text file '{file_path}' was created")

            with open(file_path, "a") as file:
                file.write("\n" + text_data)

            with open(file_path, "r") as file:   # reading comes next lesson
                print(file.read())
        ''', "w creates (or overwrites) the file; a adds to the end. \\n puts the second sentence on a new line."),
        X("Mode x and FileExistsError", r'''
            file_path = "output.txt"

            with open(file_path, "w") as file:
                file.write("first version")

            try:
                with open(file_path, "x") as file:
                    file.write("second version")
                print(f"Text file '{file_path}' was created")
            except FileExistsError:
                print("That file already exists!")
        ''', "x refuses to overwrite an existing file, so we catch the exception."),
        X("A list, a JSON file and a CSV file", r'''
            import json
            import csv

            employees = ["Eugene", "Squidward", "SpongeBob", "Patrick"]
            with open("employees.txt", "w") as file:
                for employee in employees:
                    file.write(employee + "\n")

            employee = {"name": "SpongeBob", "age": 30, "job": "cook"}
            with open("employee.json", "w") as file:
                json.dump(employee, file, indent=4)
            print("Json file 'employee.json' was created")

            rows = [["Name", "Age", "Job"],
                    ["SpongeBob", 30, "Cook"],
                    ["Patrick", 37, "Unemployed"],
                    ["Sandy", 27, "Scientist"]]
            with open("employees.csv", "w", newline="") as file:
                writer = csv.writer(file)
                for row in rows:
                    writer.writerow(row)
            print("CSV file 'employees.csv' was created")
        ''', "Loop to write a list; json.dump for dictionaries; csv.writer + writerow for tables."),
    ],
    syntax=[
        S('with open(path, "w") as file:', "Open for writing (overwrites)"),
        S("file.write(text)", "Write a string"),
        S('open(path, "x")', "Write only if the file doesn't exist"),
        S('open(path, "a")', "Append to the end"),
        S("json.dump(data, file, indent=4)", "Write a dictionary as JSON"),
        S('csv.writer(file).writerow(row)', "Write one CSV row"),
        S('open(path, "w", newline="")', "Open a CSV file without extra blank lines"),
    ],
    mistakes=[
        M("Writing a list directly.", "write() argument must be str, not list (TypeError). Loop and write each item.",
          'with open("out.txt", "w") as file:\n    file.write(["Eugene", "Squidward"])'),
        M("Expecting write() to add a newline.", "It doesn't. Add \"\\n\" before or after each piece of text."),
        M("Using w when you meant a.", "w erases the old content first. Use a to add to the end."),
        M("Single backslashes in absolute Windows paths.", "Use double backslashes or forward slashes."),
        M("Opening a CSV file without newline=\"\".", "On Windows you get a blank line between rows."),
    ],
    accuracy=[
        "A file opened without with must be closed yourself with file.close(); otherwise data may not be written yet.",
        "write() also works with numbers only after converting them: file.write(str(42)).",
        "The video's JSON keys are lowercase strings; JSON keys are always strings.",
    ],
    guided=[
        G("Open the file in append mode so each run adds a line. Expected file content after the program: two lines, `I like pizza!` twice.",
          r'''
          with open("pizza.txt", "w") as file:
              file.write("I like pizza!")

          with open("pizza.txt", "___") as file:
              file.write("\nI like pizza!")

          with open("pizza.txt") as file:
              print(file.read())
          ''',
          r'''
          with open("pizza.txt", "w") as file:
              file.write("I like pizza!")

          with open("pizza.txt", "a") as file:
              file.write("\nI like pizza!")

          with open("pizza.txt") as file:
              print(file.read())
          ''',
          "Which one-letter mode adds to the end instead of overwriting?"),
    ],
    check=[
        Q("predict", "What is printed?", "I like pizza!I like pizza!", r'''
            with open("demo.txt", "w") as file:
                file.write("I like pizza!")
            with open("demo.txt", "a") as file:
                file.write("I like pizza!")
            with open("demo.txt") as file:
                print(file.read())
        '''),
        Q("predict", "What is printed?", "That file already exists!", r'''
            with open("exists.txt", "w") as file:
                file.write("hi")
            try:
                with open("exists.txt", "x") as file:
                    file.write("hi again")
            except FileExistsError:
                print("That file already exists!")
        '''),
        Q("concept", "What does the with statement do for you when working with files?", "It closes the file automatically when the block ends (even if an exception happens), so you don't have to call close()."),
    ],
    takeaways=[
        "with open(path, mode) as file: ... closes the file for you.",
        "w overwrites, x refuses to overwrite, a appends.",
        "write() needs a string: loop over lists and add \\n yourself.",
        "json.dump for dictionaries, csv.writer + writerow for tables.",
    ],
    cards=[
        Card("concept", "Difference between the w, x and a modes?", "w writes and overwrites; x writes only if the file doesn't exist (FileExistsError otherwise); a appends to the end."),
        Card("syntax", "Write the dictionary employee to the open file as indented JSON.", "json.dump(employee, file, indent=4)"),
        Card("predict", "What is printed?", "3", r'''
            with open("names.txt", "w") as file:
                for name in ["Eugene", "SpongeBob", "Patrick"]:
                    file.write(name + "\n")
            with open("names.txt") as file:
                print(len(file.read().splitlines()))
        '''),
        Card("debug", "Why does this raise TypeError?", "write() only accepts a string. Loop over the list and write each item (plus \"\\n\").",
             'with open("out.txt", "w") as file:\n    file.write(["Eugene", "Squidward"])'),
        Card("explain", "Why is a dictionary a great candidate for a JSON file?", "JSON is made of key-value pairs, exactly like a dictionary, so json.dump can write it directly."),
        Card("apply", "Write the 2D list rows to data.csv.", 'with open("data.csv", "w", newline="") as file:\n    writer = csv.writer(file)\n    for row in rows:\n        writer.writerow(row)'),
    ],
    exercises=[
        E("beginner", "Save a sentence",
          objective="Write text to a file with a with block.",
          prompt="""
              Write `text_data` to `output.txt` (mode "w") and then print `Text file 'output.txt' was created`.
          """,
          example_in="(no input)", example_out="Text file 'output.txt' was created",
          starter=r'''
              import os

              text_data = "I like pizza!"
              file_path = "output.txt"
              if os.path.exists(file_path):   # setup: start fresh every run
                  os.remove(file_path)

              # write text_data to the file here

              print(f"Text file '{file_path}' was created")
          ''',
          hints=['with open(file_path, "w") as file:', "Inside the block: file.write(text_data)"],
          tests=[T(expect=["Text file 'output.txt' was created"],
                   check="open('output.txt').read() == 'I like pizza!'")],
          solution=r'''
              import os

              text_data = "I like pizza!"
              file_path = "output.txt"
              if os.path.exists(file_path):   # setup: start fresh every run
                  os.remove(file_path)

              with open(file_path, "w") as file:
                  file.write(text_data)

              print(f"Text file '{file_path}' was created")
          ''',
          explain="open() in w mode creates the file (or empties it), write() puts the text in, and with closes it."),
        E("intermediate", "One employee per line",
          objective="Write each item of a list on its own line.",
          prompt="""
              The starter crashes with TypeError. Write each employee to `employees.txt`, one per line (each
              followed by a newline).
          """,
          example_in="(no input)", example_out="employees.txt:\nEugene\nSquidward\nSpongeBob\nPatrick",
          starter=r'''
              employees = ["Eugene", "Squidward", "SpongeBob", "Patrick"]

              with open("employees.txt", "w") as file:
                  file.write(employees)
          ''',
          hints=["for employee in employees:", 'file.write(employee + "\\n")'],
          tests=[T(check="open('employees.txt').read() == 'Eugene\\nSquidward\\nSpongeBob\\nPatrick\\n'")],
          solution=r'''
              employees = ["Eugene", "Squidward", "SpongeBob", "Patrick"]

              with open("employees.txt", "w") as file:
                  for employee in employees:
                      file.write(employee + "\n")
          ''',
          explain="write() takes one string at a time, so the loop writes each name followed by a newline character."),
        E("problem", "Notes that never overwrite",
          objective="Use the x and a modes and handle FileExistsError.",
          prompt="""
              Write two functions:
              - `save_note(path, text)`: create the file with mode "x" and return `Text file '<path>' was created`;
                if it already exists return `That file already exists` (and don't change it)
              - `add_line(path, text)`: append text followed by a newline
          """,
          example_in='save_note("notes/todo.txt", "Buy milk")', example_out="\"Text file 'notes/todo.txt' was created\"",
          starter=r'''
              import os

              # setup: start with an empty notes folder every run
              os.makedirs("notes", exist_ok=True)
              for name in os.listdir("notes"):
                  os.remove(os.path.join("notes", name))


              def save_note(path, text):
                  with open(path, "w") as file:
                      file.write(text)
                  return f"Text file '{path}' was created"


              def add_line(path, text):
                  pass


              print(save_note("notes/todo.txt", "Buy milk\n"))
              print(save_note("notes/todo.txt", "Oops\n"))
              add_line("notes/todo.txt", "Feed Gary")
          ''',
          hints=['Use open(path, "x") inside try:', "except FileExistsError: return \"That file already exists\"",
                 'add_line: open(path, "a") and write(text + "\\n")'],
          tests=[T(expect=["Text file 'notes/todo.txt' was created", "That file already exists"]),
                 T(check="open('notes/todo.txt').read() == 'Buy milk\\nFeed Gary\\n'", name="original kept, line appended"),
                 T(check="save_note('notes/a.txt', 'one') == \"Text file 'notes/a.txt' was created\" and save_note('notes/a.txt', 'two') == 'That file already exists' and open('notes/a.txt').read() == 'one'")],
          solution=r'''
              import os

              # setup: start with an empty notes folder every run
              os.makedirs("notes", exist_ok=True)
              for name in os.listdir("notes"):
                  os.remove(os.path.join("notes", name))


              def save_note(path, text):
                  try:
                      with open(path, "x") as file:
                          file.write(text)
                      return f"Text file '{path}' was created"
                  except FileExistsError:
                      return "That file already exists"


              def add_line(path, text):
                  with open(path, "a") as file:
                      file.write(text + "\n")


              print(save_note("notes/todo.txt", "Buy milk\n"))
              print(save_note("notes/todo.txt", "Oops\n"))
              add_line("notes/todo.txt", "Feed Gary")
          ''',
          explain="Mode x protects existing files by raising FileExistsError; a adds to the end without touching what's there."),
        E("challenge", "Export JSON and CSV",
          objective="Write a dictionary as JSON and a table as CSV.",
          prompt="""
              Write:
              - `save_json(data, path)`: write data as JSON indented by 4 spaces
              - `save_csv(rows, path)`: write a 2D list as CSV (remember newline="")
              Both return the path. The program at the bottom must work.
          """,
          example_in='save_json({"name": "SpongeBob"}, "employee.json")', example_out="'employee.json'",
          starter=r'''
              import json
              import csv


              def save_json(data, path):
                  pass


              def save_csv(rows, path):
                  pass


              employee = {"name": "SpongeBob", "age": 30, "job": "cook"}
              rows = [["Name", "Age", "Job"], ["SpongeBob", 30, "Cook"], ["Sandy", 27, "Scientist"]]
              print(f"Json file '{save_json(employee, 'employee.json')}' was created")
              print(f"CSV file '{save_csv(rows, 'employees.csv')}' was created")
          ''',
          hints=['with open(path, "w") as file: json.dump(data, file, indent=4)',
                 'with open(path, "w", newline="") as file: writer = csv.writer(file) and writerow each row',
                 "Return path at the end of each function."],
          tests=[T(expect=["Json file 'employee.json' was created", "CSV file 'employees.csv' was created"]),
                 T(check="json.load(open('employee.json')) == {'name': 'SpongeBob', 'age': 30, 'job': 'cook'}"),
                 T(check="'\\n    \"name\": \"SpongeBob\"' in open('employee.json').read()", name="indented by 4 spaces"),
                 T(check="open('employees.csv').read() == 'Name,Age,Job\\nSpongeBob,30,Cook\\nSandy,27,Scientist\\n'")],
          solution=r'''
              import json
              import csv


              def save_json(data, path):
                  with open(path, "w") as file:
                      json.dump(data, file, indent=4)
                  return path


              def save_csv(rows, path):
                  with open(path, "w", newline="") as file:
                      writer = csv.writer(file)
                      for row in rows:
                          writer.writerow(row)
                  return path


              employee = {"name": "SpongeBob", "age": 30, "job": "cook"}
              rows = [["Name", "Age", "Job"], ["SpongeBob", 30, "Cook"], ["Sandy", 27, "Scientist"]]
              print(f"Json file '{save_json(employee, 'employee.json')}' was created")
              print(f"CSV file '{save_csv(rows, 'employees.csv')}' was created")
          ''',
          explain="json.dump converts the dictionary to JSON text; the csv writer joins each row's values with commas."),
    ],
)

# ---------------------------------------------------------------- 070
lesson(
    70,
    summary="""
        Reading files: plain text, JSON and CSV (the input files created in the previous video). With a
        relative or absolute file_path (double backslashes or forward slashes), use `with open(file_path,
        "r") as file:` and `content = file.read()`, which returns one long string. Dangerous code goes in a
        try block: a wrong path or extension raises FileNotFoundError ("That file was not found") and a file
        you may not read raises PermissionError ("You do not have permission to read that file"). For JSON,
        `import json` and `content = json.load(file)` gives a dictionary, so content["name"] is "SpongeBob".
        For CSV, `import csv` and `content = csv.reader(file)` gives a reader object (printing it shows a
        memory address); loop over it to get each line as a list, and use an index such as line[0] to get
        one column.
    """,
    objectives=[
        "Read a whole text file with read()",
        "Handle FileNotFoundError and PermissionError",
        "Load a JSON file into a dictionary with json.load",
        "Read a CSV file line by line and pick a column by index",
    ],
    why="""
        Programs read configuration, datasets, logs and saved progress all the time. Reading safely (without
        crashing on a missing file) is part of doing it right.
    """,
    terms=["read mode", "read()", "FileNotFoundError", "PermissionError", "json.load", "csv.reader", "column"],
    concepts=[
        C("Reading text", "with open(path, \"r\") as file: content = file.read() gives the whole file as one string. \"r\" is also the default mode."),
        C("FileNotFoundError", "Raised when the path (or extension) is wrong. Catch it to print a friendly message instead of crashing."),
        C("PermissionError", "Raised when the operating system won't let you read the file."),
        C("json.load", "Reads a JSON file and returns Python data (a dictionary for key-value JSON). Access values by key."),
        C("csv.reader", "Returns a reader you iterate over. Each line is a list of strings, so line[0] is the first column."),
    ],
    examples=[
        X("Read a text file safely", r'''
            with open("input.txt", "w") as file:          # setup (lesson 69)
                file.write("I like pizza!\nIt's really good!")

            for file_path in ["input.txt", "input.pdf"]:
                try:
                    with open(file_path, "r") as file:
                        content = file.read()
                        print(content)
                except FileNotFoundError:
                    print("That file was not found")
                except PermissionError:
                    print("You do not have permission to read that file")
        ''', "input.pdf doesn't exist, so the except block runs instead of crashing."),
        X("JSON and CSV", r'''
            import json
            import csv

            with open("input.json", "w") as file:          # setup
                json.dump({"name": "SpongeBob", "age": 30, "job": "cook"}, file)
            with open("input.csv", "w", newline="") as file:   # setup
                csv.writer(file).writerows([["Name", "Age", "Job"], ["SpongeBob", 30, "Cook"],
                                            ["Patrick", 35, "Unemployed"], ["Sandy", 27, "Scientist"]])

            with open("input.json", "r") as file:
                content = json.load(file)
                print(content)
                print(content["name"])

            with open("input.csv", "r") as file:
                content = csv.reader(file)
                for line in content:
                    print(line)
        ''', "json.load gives a dictionary; csv.reader gives one list per line."),
        X("One CSV column", r'''
            import csv

            with open("input.csv", "w", newline="") as file:   # setup
                csv.writer(file).writerows([["Name", "Age", "Job"], ["SpongeBob", 30, "Cook"],
                                            ["Patrick", 35, "Unemployed"], ["Sandy", 27, "Scientist"]])

            with open("input.csv", "r") as file:
                for line in csv.reader(file):
                    print(line[0])
        ''', "Index 0 is the name column; index 1 would be the ages, index 2 the jobs."),
    ],
    syntax=[
        S('with open(path, "r") as file:', "Open for reading"),
        S("content = file.read()", "The whole file as one string"),
        S("except FileNotFoundError:", "Missing file"),
        S("except PermissionError:", "Not allowed to read"),
        S("json.load(file)", "JSON file -> Python data"),
        S("for line in csv.reader(file):", "CSV file line by line"),
    ],
    mistakes=[
        M("Printing csv.reader(file) directly.", "You get <_csv.reader object at ...>. Loop over it."),
        M("Reading the CSV after the with block ends.", "The file is closed then. Loop over the reader inside the with block."),
        M("Forgetting that CSV values are strings.", "'30' isn't 30. Convert with int() before doing maths."),
        M("Using json.dump to read.", "dump writes, load reads."),
    ],
    accuracy=[
        "csv.reader returns every row including the header row (Name, Age, Job). Skip it if you only want data.",
        "file.read() loads the whole file into memory; for huge files reading line by line (for line in file) is better, which is where generators come in (lesson 75).",
    ],
    guided=[
        G("Read the JSON file and print SpongeBob's job. Expected output: `cook`.",
          'import json\n\nwith open("employee.json", "w") as file:   # setup\n    json.dump({"name": "SpongeBob", "age": 30, "job": "cook"}, file)\n\nwith open("employee.json", "r") as file:\n    content = json.___(file)\n\nprint(content["job"])',
          'import json\n\nwith open("employee.json", "w") as file:   # setup\n    json.dump({"name": "SpongeBob", "age": 30, "job": "cook"}, file)\n\nwith open("employee.json", "r") as file:\n    content = json.load(file)\n\nprint(content["job"])',
          "dump writes; which method reads?"),
    ],
    check=[
        Q("predict", "What is printed?", "That file was not found", 'try:\n    with open("no_such_file_123.txt") as file:\n        print(file.read())\nexcept FileNotFoundError:\n    print("That file was not found")'),
        Q("predict", "What is printed?", "['Name', 'Age']\n['Sandy', '27']", r'''
            import csv
            with open("mini.csv", "w", newline="") as file:
                csv.writer(file).writerows([["Name", "Age"], ["Sandy", 27]])
            with open("mini.csv") as file:
                for line in csv.reader(file):
                    print(line)
        '''),
        Q("concept", "What type of value does json.load return for a file containing {\"name\": \"SpongeBob\", \"age\": 30}?", "A dictionary, so you can access values by key, e.g. content[\"name\"]."),
    ],
    takeaways=[
        "file.read() returns the whole file as a string.",
        "Wrap reading in try and catch FileNotFoundError / PermissionError.",
        "json.load gives a dictionary.",
        "csv.reader gives a list per line; index it to get a column.",
    ],
    cards=[
        Card("concept", "What does file.read() return?", "The entire content of the file as one string."),
        Card("syntax", "Read a JSON file into content (file is open).", "content = json.load(file)"),
        Card("predict", "What is printed?", "<class 'str'>", r'''
            import csv
            with open("ages.csv", "w", newline="") as file:
                csv.writer(file).writerow(["Sandy", 27])
            with open("ages.csv") as file:
                for line in csv.reader(file):
                    print(type(line[1]))
        '''),
        Card("debug", "This prints <_csv.reader object at 0x...>. Fix it.", "Loop over the reader: for line in content: print(line)",
             'with open("input.csv") as file:\n    content = csv.reader(file)\n    print(content)'),
        Card("explain", "Why wrap file reading in try/except?", "The file might not exist or you might not have permission. Catching FileNotFoundError / PermissionError keeps the program running with a clear message."),
        Card("apply", "Print only the second column (ages) of a CSV file.", "for line in csv.reader(file):\n    print(line[1])"),
    ],
    exercises=[
        E("beginner", "Read the whole file",
          objective="Read a text file with read().",
          prompt="""
              The setup creates input.txt. Read it into a variable `content` and print it.
          """,
          example_in="(no input)", example_out="I like pizza!\nIt's really good!",
          starter=r'''
              with open("input.txt", "w") as file:   # setup
                  file.write("I like pizza!\nIt's really good!")

              file_path = "input.txt"
              content = ""
              # read the file here

              print(content)
          ''',
          hints=['with open(file_path, "r") as file:', "content = file.read()"],
          tests=[T(expect=["I like pizza!", "It's really good!"]),
                 T(check="content == \"I like pizza!\\nIt's really good!\"")],
          solution=r'''
              with open("input.txt", "w") as file:   # setup
                  file.write("I like pizza!\nIt's really good!")

              file_path = "input.txt"
              with open(file_path, "r") as file:
                  content = file.read()

              print(content)
          ''',
          explain="read() returns everything in the file as a single string, newlines included."),
        E("intermediate", "Missing file? No crash.",
          objective="Handle FileNotFoundError while reading.",
          prompt="""
              Write `read_text(path)` that returns the file's content, or `"That file was not found"` if the
              file doesn't exist.
          """,
          example_in='read_text("missing.txt")', example_out="'That file was not found'",
          starter=r'''
              with open("menu.txt", "w") as file:   # setup
                  file.write("Krabby Patty")


              def read_text(path):
                  with open(path, "r") as file:
                      return file.read()


              print(read_text("menu.txt"))
              print(read_text("menu.pdf"))
          ''',
          hints=["Put the with block inside try:", 'except FileNotFoundError: return "That file was not found"'],
          tests=[T(expect=["Krabby Patty", "That file was not found"]),
                 T(check="read_text('nowhere/nothing.txt') == 'That file was not found'")],
          solution=r'''
              with open("menu.txt", "w") as file:   # setup
                  file.write("Krabby Patty")


              def read_text(path):
                  try:
                      with open(path, "r") as file:
                          return file.read()
                  except FileNotFoundError:
                      return "That file was not found"


              print(read_text("menu.txt"))
              print(read_text("menu.pdf"))
          ''',
          explain="open() raises FileNotFoundError for a missing file; the except block turns it into a friendly message."),
        E("problem", "Read the employee JSON",
          objective="Load JSON into a dictionary and use its keys.",
          prompt="""
              Load employee.json into `content` and print `SpongeBob is 30 and works as a cook`.
          """,
          example_in="(no input)", example_out="SpongeBob is 30 and works as a cook",
          starter=r'''
              import json

              with open("employee.json", "w") as file:   # setup
                  json.dump({"name": "SpongeBob", "age": 30, "job": "cook"}, file)

              with open("employee.json", "r") as file:
                  content = file.read()

              print(content)
          ''',
          hints=["content = json.load(file) gives a dictionary.",
                 'print(f"{content[\'name\']} is {content[\'age\']} and works as a {content[\'job\']}")'],
          tests=[T(expect=["SpongeBob is 30 and works as a cook"]),
                 T(check="isinstance(content, dict) and content['age'] == 30")],
          solution=r'''
              import json

              with open("employee.json", "w") as file:   # setup
                  json.dump({"name": "SpongeBob", "age": 30, "job": "cook"}, file)

              with open("employee.json", "r") as file:
                  content = json.load(file)

              print(f"{content['name']} is {content['age']} and works as a {content['job']}")
          ''',
          explain="read() would give a string; json.load turns the JSON text into a dictionary you can index by key."),
        E("challenge", "CSV columns and averages",
          objective="Read CSV data, skip the header and convert values.",
          prompt="""
              Write:
              - `column(path, index)`: the values of that column as a list, **without** the header row
              - `average_age(path)`: the average of the Age column (index 1) as a float
          """,
          example_in='column("employees.csv", 0)', example_out="['SpongeBob', 'Patrick', 'Sandy']",
          starter=r'''
              import csv

              with open("employees.csv", "w", newline="") as file:   # setup
                  csv.writer(file).writerows([["Name", "Age", "Job"], ["SpongeBob", 30, "Cook"],
                                              ["Patrick", 35, "Unemployed"], ["Sandy", 27, "Scientist"]])


              def column(path, index):
                  pass


              def average_age(path):
                  pass


              print(column("employees.csv", 0))
              print(average_age("employees.csv"))
          ''',
          hints=["Loop over csv.reader(file) and append line[index] to a list.",
                 "Skip the header: return values[1:] (or skip the first line).",
                 "CSV values are strings: convert the ages with int() before summing."],
          tests=[T(check="column('employees.csv', 0) == ['SpongeBob', 'Patrick', 'Sandy']"),
                 T(check="column('employees.csv', 2) == ['Cook', 'Unemployed', 'Scientist']"),
                 T(check="abs(average_age('employees.csv') - 30.666666) < 0.001"),
                 T(expect=["['SpongeBob', 'Patrick', 'Sandy']", "30.66"])],
          solution=r'''
              import csv

              with open("employees.csv", "w", newline="") as file:   # setup
                  csv.writer(file).writerows([["Name", "Age", "Job"], ["SpongeBob", 30, "Cook"],
                                              ["Patrick", 35, "Unemployed"], ["Sandy", 27, "Scientist"]])


              def column(path, index):
                  values = []
                  with open(path, "r") as file:
                      for line in csv.reader(file):
                          values.append(line[index])
                  return values[1:]


              def average_age(path):
                  ages = [int(age) for age in column(path, 1)]
                  return sum(ages) / len(ages)


              print(column("employees.csv", 0))
              print(average_age("employees.csv"))
          ''',
          explain="Each CSV line is a list of strings. Skipping the header and converting with int() turns the column into numbers you can average."),
    ],
)

# ---------------------------------------------------------------- 071
lesson(
    71,
    summary="""
        To measure execution time, record the time before and after the code and take the difference.
        `import time`, then `start_time = time.perf_counter()` before the code and `end_time =
        time.perf_counter()` after it. perf_counter returns an arbitrary point in time, so only the
        difference means something: `elapsed_time = end_time - start_time`, printed with an f-string like
        "Elapsed time: ... seconds". With no code in between the result is tiny (5.2e-06). Measuring a loop
        that just passes: 1 million iterations took about 0.06 seconds and 100 million about 6.8 seconds; a
        format specifier `:.1f` shows one digit after the decimal point.
    """,
    objectives=[
        "Measure elapsed time with time.perf_counter()",
        "Explain why only the difference between two perf_counter values matters",
        "Format a duration with a format specifier",
        "Compare how long different pieces of code take",
    ],
    why="""
        When a program feels slow you need numbers, not guesses. Timing code is the first step of
        performance work and of comparing algorithms (a big theme in computer science).
    """,
    terms=["execution time", "time.perf_counter()", "start time", "end time", "elapsed time", "format specifier"],
    concepts=[
        C("perf_counter()", "Returns a high-resolution counter value in seconds from an arbitrary starting point. Great for measuring short durations."),
        C("Elapsed time", "end_time - start_time. The single readings mean nothing on their own; the difference is the duration."),
        C("Format specifier", "f\"{elapsed_time:.1f}\" rounds to one decimal place; :.4f gives four."),
        C("Results vary", "Timings change from run to run and machine to machine. Measure a few times before drawing conclusions."),
    ],
    examples=[
        X("Timing a loop", r'''
            import time

            start_time = time.perf_counter()

            for i in range(1_000_000):
                pass

            end_time = time.perf_counter()
            elapsed_time = end_time - start_time
            print(f"Elapsed time: {elapsed_time:.4f} seconds")
        ''', "Your number will differ: it depends on your computer (and the browser runs Python more slowly)."),
        X("Comparing two approaches", r'''
            import time

            start_time = time.perf_counter()
            total = 0
            for i in range(1_000_000):
                total += i
            loop_time = time.perf_counter() - start_time

            start_time = time.perf_counter()
            total2 = sum(range(1_000_000))
            sum_time = time.perf_counter() - start_time

            print(total == total2)
            print(f"loop: {loop_time:.4f} s, sum(): {sum_time:.4f} s")
        ''', "Same answer, different speed: built-in functions are usually faster than a hand-written loop."),
    ],
    syntax=[
        S("import time", "Import the time module"),
        S("start_time = time.perf_counter()", "Before the code"),
        S("end_time = time.perf_counter()", "After the code"),
        S("elapsed_time = end_time - start_time", "Duration in seconds"),
        S('f"{elapsed_time:.1f} seconds"', "One decimal place"),
    ],
    mistakes=[
        M("Printing perf_counter() on its own as 'the time'.", "It's an arbitrary point; only the difference between two readings is meaningful."),
        M("Subtracting the wrong way round.", "end_time - start_time, otherwise you get a negative number."),
        M("Taking the start time after the code.", "Record start_time right before the code you want to measure."),
        M("Trusting a single tiny measurement.", "Very short code is affected by noise. Repeat it many times (like the loop) or measure several runs."),
    ],
    accuracy=[
        "time.time() gives the wall-clock time and can jump if the system clock changes; perf_counter is the right tool for durations.",
        "The timeit module (beyond the video) repeats code many times automatically for more reliable results.",
    ],
    guided=[
        G("Complete the elapsed-time line.",
          'import time\n\nstart_time = time.perf_counter()\nfor i in range(100_000):\n    pass\nend_time = time.perf_counter()\n\nelapsed_time = ___\nprint(f"Elapsed time: {elapsed_time:.1f} seconds")',
          'import time\n\nstart_time = time.perf_counter()\nfor i in range(100_000):\n    pass\nend_time = time.perf_counter()\n\nelapsed_time = end_time - start_time\nprint(f"Elapsed time: {elapsed_time:.1f} seconds")',
          "How much time has passed between the two readings?"),
    ],
    check=[
        Q("predict", "What is printed?", "True", 'import time\nstart_time = time.perf_counter()\nend_time = time.perf_counter()\nprint(end_time - start_time >= 0)'),
        Q("predict", "What is printed?", "6.8 seconds", 'elapsed_time = 6.7891\nprint(f"{elapsed_time:.1f} seconds")'),
        Q("concept", "Why can't you use a single time.perf_counter() value as a duration?", "It returns an arbitrary point in time. Only the difference between two readings (end - start) tells you how long something took."),
    ],
    takeaways=[
        "start = perf_counter() before, end = perf_counter() after.",
        "elapsed = end - start, in seconds.",
        "Format with :.1f (or more decimals for short code).",
        "Timings vary: compare under the same conditions.",
    ],
    cards=[
        Card("concept", "Which function does the video use to measure execution time?", "time.perf_counter(), called before and after the code."),
        Card("syntax", "Compute and print elapsed time with 1 decimal.", 'elapsed_time = end_time - start_time\nprint(f"Elapsed time: {elapsed_time:.1f} seconds")'),
        Card("predict", "What is printed?", "0.06", 'elapsed_time = 0.0612\nprint(f"{elapsed_time:.2f}")'),
        Card("debug", "Why is the elapsed time negative?", "The subtraction is the wrong way round. Use end_time - start_time.",
             "elapsed_time = start_time - end_time"),
        Card("explain", "Why does measuring 100 million loop iterations take seconds even though the loop body is just pass?", "Each iteration still has overhead (advancing range, assigning i); 100 million small costs add up."),
        Card("apply", "You want to know if your new sorting function is faster than sorted(). What do you do?", "Time both with perf_counter on the same data (ideally several runs) and compare the elapsed times."),
    ],
    exercises=[
        E("beginner", "Time a loop",
          objective="Use perf_counter before and after code.",
          prompt="""
              Measure how long the loop takes. Store `start_time`, `end_time` and `elapsed_time`, then print
              `Elapsed time: X.XXXX seconds` (4 decimals).
          """,
          example_in="(no input)", example_out="Elapsed time: 0.0123 seconds",
          starter=r'''
              import time

              # start_time = ...

              for i in range(100_000):
                  pass

              # end_time = ...
              # elapsed_time = ...
          ''',
          hints=["start_time = time.perf_counter()", "elapsed_time = end_time - start_time",
                 'print(f"Elapsed time: {elapsed_time:.4f} seconds")'],
          tests=[T(expect=["Elapsed time: ", " seconds"]),
                 T(check="end_time >= start_time and abs(elapsed_time - (end_time - start_time)) < 1e-9 and isinstance(elapsed_time, float)")],
          solution=r'''
              import time

              start_time = time.perf_counter()

              for i in range(100_000):
                  pass

              end_time = time.perf_counter()
              elapsed_time = end_time - start_time
              print(f"Elapsed time: {elapsed_time:.4f} seconds")
          ''',
          explain="The two perf_counter readings bracket the loop; their difference is the loop's duration."),
        E("intermediate", "A reusable measure()",
          objective="Wrap timing in a function.",
          prompt="""
              Write `measure(func, value)` that calls func(value), times it with perf_counter, and returns a
              tuple `(result, elapsed_seconds)`.
          """,
          example_in="measure(sum, [1, 2, 3])", example_out="(6, 1.2e-06)",
          starter=r'''
              import time


              def measure(func, value):
                  return func(value), 0
          ''',
          hints=["start = time.perf_counter() before calling func(value).",
                 "Store the result, take the end time, return (result, end - start)."],
          tests=[T(check="measure(sum, [1, 2, 3])[0] == 6 and measure(len, 'pizza')[0] == 5"),
                 T(check="isinstance(measure(sum, range(1000))[1], float) and measure(sum, range(1000))[1] >= 0"),
                 T(check="'perf_counter' in measure.__code__.co_names", name="uses perf_counter")],
          solution=r'''
              import time


              def measure(func, value):
                  start_time = time.perf_counter()
                  result = func(value)
                  end_time = time.perf_counter()
                  return result, end_time - start_time
          ''',
          explain="Functions can be passed as arguments, so one measure() can time any single-argument function."),
        E("problem", "Which is faster?",
          objective="Time two approaches and report the winner.",
          prompt="""
              Write `loop_total(n)` (adds 0..n-1 with a for loop) and `compare(n)` which times
              loop_total(n) and sum(range(n)) and returns `"loop"` or `"sum"` (whichever took less time).
              Print `Faster: <winner>` for n = 1_000_000.
          """,
          example_in="compare(1_000_000)", example_out="'sum'",
          starter=r'''
              import time


              def loop_total(n):
                  pass


              def compare(n):
                  pass
          ''',
          hints=["loop_total: total = 0; for i in range(n): total += i; return total",
                 "Time each approach with its own start/end readings.",
                 'return "loop" if loop_time < sum_time else "sum"'],
          tests=[T(check="loop_total(10) == 45 and loop_total(0) == 0"),
                 T(check="compare(10_000) in ('loop', 'sum')"),
                 T(check="'perf_counter' in compare.__code__.co_names", name="uses perf_counter"),
                 T(expect=["Faster: "])],
          solution=r'''
              import time


              def loop_total(n):
                  total = 0
                  for i in range(n):
                      total += i
                  return total


              def compare(n):
                  start_time = time.perf_counter()
                  loop_total(n)
                  loop_time = time.perf_counter() - start_time

                  start_time = time.perf_counter()
                  sum(range(n))
                  sum_time = time.perf_counter() - start_time

                  return "loop" if loop_time < sum_time else "sum"


              print(f"Faster: {compare(1_000_000)}")
          ''',
          explain="Both give the same total; timing shows the built-in sum() is usually faster than a Python-level loop."),
        E("challenge", "A @timer decorator",
          objective="Combine decorators (lesson 61) with perf_counter.",
          prompt="""
              Write a decorator `timer` that runs the function, prints `<function name> took X.XXXX seconds`
              and returns the function's result unchanged. Decorate `slow_add(a, b)` with it.
          """,
          example_in="slow_add(2, 3)", example_out="slow_add took 0.0012 seconds\n(returns 5)",
          starter=r'''
              import time


              def timer(func):
                  return func


              @timer
              def slow_add(a, b):
                  for i in range(100_000):
                      pass
                  return a + b


              print(slow_add(2, 3))
          ''',
          hints=["Inside timer, define wrapper(*args, **kwargs) and return wrapper.",
                 "In wrapper: start, result = func(*args, **kwargs), end, print, return result.",
                 'func.__name__ gives "slow_add".'],
          tests=[T(expect=["slow_add took ", " seconds", "5"]),
                 T(check="slow_add(10, 20) == 30", name="result passes through")],
          solution=r'''
              import time


              def timer(func):
                  def wrapper(*args, **kwargs):
                      start_time = time.perf_counter()
                      result = func(*args, **kwargs)
                      end_time = time.perf_counter()
                      print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
                      return result
                  return wrapper


              @timer
              def slow_add(a, b):
                  for i in range(100_000):
                      pass
                  return a + b


              print(slow_add(2, 3))
          ''',
          explain="The wrapper brackets the real call with two perf_counter readings, so any decorated function reports its own execution time."),
    ],
)

# ---------------------------------------------------------------- 072
lesson(
    72,
    summary="""
        An introduction to dates and times with the datetime module (which uses your computer's clock).
        `datetime.date(2025, 1, 2)` creates a date (year, numeric month, day); `datetime.date.today()` returns
        today's date. `datetime.time(12, 30, 0)` creates a time (hours, minutes, seconds).
        `datetime.datetime.now()` (module, then the datetime class, then the now method) returns the current
        date and time. `now.strftime(...)` formats it with format specifiers from the documentation: %H hours,
        %M minutes, %S seconds, %m month, %d day, %Y year, e.g. "%H:%M:%S %m-%d-%Y" (or day first, depending on
        your country). Exercise: create `target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 1)`, get
        `current_datetime = datetime.datetime.now()`, and if target < current print "Target date has passed",
        else "Target date has not passed".
    """,
    objectives=[
        "Create date, time and datetime objects",
        "Get today's date and the current date and time",
        "Format dates and times with strftime and format specifiers",
        "Compare datetimes to see whether a moment has passed",
    ],
    why="""
        Timestamps in logs, deadlines, expiry dates, scheduling and alarms (next video) all need dates and
        times. Comparing and formatting them correctly avoids a classic source of bugs.
    """,
    terms=["datetime module", "date", "time", "datetime", "today()", "now()", "strftime", "format specifier"],
    concepts=[
        C("date", "datetime.date(year, month, day). Months are numbers: 1 = January. Printing gives YYYY-MM-DD."),
        C("time", "datetime.time(hour, minute, second). Printing gives HH:MM:SS."),
        C("datetime", "datetime.datetime(year, month, day, hour, minute, second) holds both. datetime.datetime.now() is the current moment from the system clock."),
        C("strftime", "String-format-time: turns a date/datetime into text using specifiers like %H %M %S %m %d %Y."),
        C("Comparing", "Datetimes compare with < and >: earlier is smaller. target < now means the target has passed."),
    ],
    examples=[
        X("Dates and times", r'''
            import datetime

            date = datetime.date(2025, 1, 2)
            print(date)
            today = datetime.date.today()
            print(type(today).__name__)

            time = datetime.time(12, 30, 0)
            print(time)

            now = datetime.datetime.now()
            print(type(now).__name__)
        ''', "today() and now() depend on your clock, so we only print their types here; try printing them yourself."),
        X("Formatting with strftime", r'''
            import datetime

            moment = datetime.datetime(2024, 7, 14, 9, 5, 30)
            print(moment)
            print(moment.strftime("%H:%M:%S"))
            print(moment.strftime("%H:%M:%S %m-%d-%Y"))
            print(moment.strftime("%H:%M:%S %d-%m-%Y"))
        ''', "Same moment, different text. Day-first or month-first depends on your country."),
        X("Has the target passed?", r'''
            import datetime

            target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 1)
            current_datetime = datetime.datetime.now()

            if target_datetime < current_datetime:
                print("Target date has passed")
            else:
                print("Target date has not passed")
        ''', "Change the year to 2020 and it has passed."),
    ],
    syntax=[
        S("import datetime", "Import the module"),
        S("datetime.date(2025, 1, 2)", "A date"),
        S("datetime.date.today()", "Today's date"),
        S("datetime.time(12, 30, 0)", "A time"),
        S("datetime.datetime.now()", "Current date and time"),
        S('now.strftime("%H:%M:%S %m-%d-%Y")', "Format as text"),
        S("target < current", "Earlier datetimes are smaller"),
    ],
    mistakes=[
        M("Writing datetime.now().", "now() lives on the datetime class inside the datetime module: datetime.datetime.now()."),
        M("Mixing up %m and %M.", "%m is the month, %M is minutes. Likewise %d day, %H hours, %S seconds, %Y four-digit year."),
        M("Comparing a datetime with a string.", "Compare datetime objects with each other; '2030-01-02' is just text."),
        M("Naming a variable time or datetime when you also import that module.", "It hides the module. The video's `time = datetime.time(...)` is fine only because the time module isn't imported there."),
    ],
    accuracy=[
        "datetime.now() uses your computer's local time; it doesn't know about time zones unless you add them (beyond the video).",
        "%I gives a 12-hour clock and %p adds AM/PM if you prefer that over 24-hour (military) time.",
    ],
    guided=[
        G("Format the moment as `09:05:30`.",
          'import datetime\n\nmoment = datetime.datetime(2024, 7, 14, 9, 5, 30)\nprint(moment.strftime("___"))',
          'import datetime\n\nmoment = datetime.datetime(2024, 7, 14, 9, 5, 30)\nprint(moment.strftime("%H:%M:%S"))',
          "Hours, minutes and seconds: %H, %M and %S separated by colons."),
    ],
    check=[
        Q("predict", "What is printed?", "2025-01-02\n12:30:00", 'import datetime\nprint(datetime.date(2025, 1, 2))\nprint(datetime.time(12, 30, 0))'),
        Q("predict", "What is printed?", "Target date has passed", 'import datetime\ntarget = datetime.datetime(2020, 1, 2, 12, 30, 1)\ncurrent = datetime.datetime(2024, 7, 14, 9, 0, 0)\nif target < current:\n    print("Target date has passed")\nelse:\n    print("Target date has not passed")'),
        Q("concept", "What do %m and %M stand for in strftime?", "%m is the month (01-12) and %M is minutes (00-59)."),
    ],
    takeaways=[
        "date(y, m, d), time(h, m, s), datetime(y, m, d, h, m, s).",
        "date.today() and datetime.datetime.now() read the system clock.",
        "strftime with %H %M %S %m %d %Y formats them as text.",
        "Compare datetimes with < and > to see if a moment has passed.",
    ],
    cards=[
        Card("concept", "How do you get the current date and time?", "datetime.datetime.now()  (module datetime, class datetime, method now)."),
        Card("syntax", "Format now as hours:minutes:seconds.", 'now.strftime("%H:%M:%S")'),
        Card("predict", "What is printed?", "14-07-2024", 'import datetime\nmoment = datetime.datetime(2024, 7, 14, 9, 0, 0)\nprint(moment.strftime("%d-%m-%Y"))'),
        Card("predict", "What is printed?", "True", 'import datetime\nprint(datetime.date(2020, 1, 1) < datetime.date(2030, 1, 1))'),
        Card("debug", "Why does this show the minutes where the month should be?", "%M is minutes. Use %m for the month.", 'now.strftime("%M-%d-%Y")'),
        Card("explain", "Why does target < current mean the target has passed?", "Datetimes are compared in time order: an earlier moment is smaller, so a target before now is in the past."),
        Card("apply", "Check whether a coupon expiring 2025-12-31 23:59:59 has expired.", "expiry = datetime.datetime(2025, 12, 31, 23, 59, 59)\nif expiry < datetime.datetime.now():\n    print(\"Expired\")"),
    ],
    exercises=[
        E("beginner", "Make a date and a time",
          objective="Create date and time objects.",
          prompt="""
              Create `date` for January 2nd 2025 and `time` for 12:30:00 with the datetime module, and print
              both.
          """,
          example_in="(no input)", example_out="2025-01-02\n12:30:00",
          starter=r'''
              import datetime

              date = None
              time = None

              print(date)
              print(time)
          ''',
          hints=["datetime.date(2025, 1, 2)", "datetime.time(12, 30, 0)"],
          tests=[T(expect=["2025-01-02", "12:30:00"]),
                 T(check="isinstance(date, datetime.date) and isinstance(time, datetime.time)")],
          solution=r'''
              import datetime

              date = datetime.date(2025, 1, 2)
              time = datetime.time(12, 30, 0)

              print(date)
              print(time)
          ''',
          explain="date takes year, numeric month and day; time takes hours, minutes and seconds."),
        E("intermediate", "Format a timestamp",
          objective="Use strftime with format specifiers.",
          prompt="""
              From `moment`, create `us_style` = `09:05:30 07-14-2024` and `day_first` = `09:05:30 14-07-2024`
              using strftime, and print both.
          """,
          example_in="(no input)", example_out="09:05:30 07-14-2024\n09:05:30 14-07-2024",
          starter=r'''
              import datetime

              moment = datetime.datetime(2024, 7, 14, 9, 5, 30)

              us_style = str(moment)
              day_first = str(moment)

              print(us_style)
              print(day_first)
          ''',
          hints=['%H:%M:%S for the time part.', '%m-%d-%Y is month-day-year; %d-%m-%Y is day-month-year.'],
          tests=[T(expect=["09:05:30 07-14-2024", "09:05:30 14-07-2024"]),
                 T(check="us_style == '09:05:30 07-14-2024' and day_first == '09:05:30 14-07-2024'")],
          solution=r'''
              import datetime

              moment = datetime.datetime(2024, 7, 14, 9, 5, 30)

              us_style = moment.strftime("%H:%M:%S %m-%d-%Y")
              day_first = moment.strftime("%H:%M:%S %d-%m-%Y")

              print(us_style)
              print(day_first)
          ''',
          explain="strftime replaces each specifier with the matching part of the datetime, zero-padded."),
        E("problem", "Has it passed?",
          objective="Compare two datetimes.",
          prompt="""
              Write `check_target(target, current)` that returns `"Target date has passed"` if target is
              earlier than current, otherwise `"Target date has not passed"`. (Taking `current` as a parameter
              makes the function testable; in a real program you'd pass datetime.datetime.now().)
          """,
          example_in="check_target(datetime(2020, 1, 2), datetime(2024, 7, 14))", example_out="'Target date has passed'",
          starter=r'''
              import datetime


              def check_target(target, current):
                  return "Target date has not passed"


              target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 1)
              print(check_target(target_datetime, datetime.datetime.now()))
          ''',
          hints=["Datetimes compare with < : an earlier moment is smaller.",
                 "if target < current: return \"Target date has passed\"",
                 "else: return \"Target date has not passed\""],
          tests=[T(check="check_target(datetime.datetime(2020, 1, 2, 12, 30, 1), datetime.datetime(2024, 7, 14, 9, 0)) == 'Target date has passed'"),
                 T(check="check_target(datetime.datetime(2030, 1, 2, 12, 30, 1), datetime.datetime(2024, 7, 14, 9, 0)) == 'Target date has not passed'"),
                 T(check="check_target(datetime.datetime(2024, 7, 14, 9, 0, 1), datetime.datetime(2024, 7, 14, 9, 0, 0)) == 'Target date has not passed'", name="one second in the future")],
          solution=r'''
              import datetime


              def check_target(target, current):
                  if target < current:
                      return "Target date has passed"
                  else:
                      return "Target date has not passed"


              target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 1)
              print(check_target(target_datetime, datetime.datetime.now()))
          ''',
          explain="Datetimes compare chronologically, down to the second."),
        E("challenge", "Time left until...",
          objective="Subtract datetimes and format the difference.",
          prompt="""
              Write `time_left(target, current)` that returns `"Target date has passed"` if target is earlier than
              current, otherwise a string like `"3 days, 4 hours, 5 minutes"`.
              Subtracting two datetimes gives a timedelta with `.days` and `.seconds` (beyond the video).
          """,
          example_in="time_left(datetime(2025, 1, 5, 16, 5), datetime(2025, 1, 2, 12, 0))", example_out="'3 days, 4 hours, 5 minutes'",
          starter=r'''
              import datetime


              def time_left(target, current):
                  pass
          ''',
          hints=["difference = target - current",
                 "hours = difference.seconds // 3600, minutes = (difference.seconds % 3600) // 60",
                 'return f"{difference.days} days, {hours} hours, {minutes} minutes"'],
          tests=[T(check="time_left(datetime.datetime(2025, 1, 5, 16, 5), datetime.datetime(2025, 1, 2, 12, 0)) == '3 days, 4 hours, 5 minutes'"),
                 T(check="time_left(datetime.datetime(2025, 1, 2, 12, 59, 59), datetime.datetime(2025, 1, 2, 12, 0)) == '0 days, 0 hours, 59 minutes'"),
                 T(check="time_left(datetime.datetime(2020, 1, 1), datetime.datetime(2025, 1, 1)) == 'Target date has passed'")],
          solution=r'''
              import datetime


              def time_left(target, current):
                  if target < current:
                      return "Target date has passed"
                  difference = target - current
                  hours = difference.seconds // 3600
                  minutes = (difference.seconds % 3600) // 60
                  return f"{difference.days} days, {hours} hours, {minutes} minutes"
          ''',
          explain="A timedelta stores whole days plus leftover seconds; integer division and modulus split the seconds into hours and minutes."),
    ],
)

# ---------------------------------------------------------------- 073
lesson(
    73,
    summary="""
        A project: a working alarm clock. Imports: time (to update every second), datetime (string
        representations of the time) and pygame for sound (install it with `pip install pygame`). A function
        `set_alarm(alarm_time)` takes a military-time string "HH:MM:SS"; the program starts with `if __name__
        == "__main__":`, asks "Enter the alarm time (HH:MM:SS)" and calls set_alarm. Inside: print "Alarm set
        for ...", set `sound_file` to an MP3 path, then `is_running = True` and `while is_running:` get
        `current_time = datetime.datetime.now().strftime("%H:%M:%S")`, print it, and if it equals alarm_time
        print "WAKE UP!" with an emoji, play the sound and set is_running to False; `time.sleep(1)` updates
        once per second. Sound: `pygame.mixer.init()`, `pygame.mixer.music.load(sound_file)`,
        `pygame.mixer.music.play()`, then `while pygame.mixer.music.get_busy(): time.sleep(1)` so the program
        doesn't end before the song does.
    """,
    objectives=[
        "Structure a program with a main guard and a function",
        "Get the current time as an HH:MM:SS string",
        "Run a loop once per second with time.sleep(1) until a condition is met",
        "Know how pygame.mixer loads and plays a sound",
    ],
    why="""
        Waiting for a moment, polling a value every second and triggering an action is the pattern behind
        reminders, schedulers and monitoring scripts.
    """,
    terms=["military time", "if __name__ == \"__main__\"", "is_running flag", "time.sleep", "pygame", "pygame.mixer", "get_busy", "pip"],
    concepts=[
        C("Main guard", "Code under if __name__ == \"__main__\": runs only when the file is run directly, not when it's imported."),
        C("Current time as text", "datetime.datetime.now().strftime(\"%H:%M:%S\") gives e.g. \"09:42:16\", which can be compared with the alarm string."),
        C("Running flag", "is_running = True; while is_running: ... set it to False to leave the loop cleanly."),
        C("time.sleep(1)", "Pauses for one second so the clock updates once per second instead of spinning thousands of times."),
        C("pygame.mixer", "init() starts the mixer, music.load(path) loads an MP3, music.play() starts it and music.get_busy() is True while it's playing."),
    ],
    examples=[
        X("The clock logic (with a pretend clock)", r'''
            import time

            fake_times = iter(["09:44:58", "09:44:59", "09:45:00"])   # stands in for the real clock


            def set_alarm(alarm_time):
                print(f"Alarm set for {alarm_time}")
                is_running = True
                while is_running:
                    current_time = next(fake_times)
                    print(current_time)
                    if current_time == alarm_time:
                        print("WAKE UP! 😴")
                        is_running = False
                    time.sleep(1)


            if __name__ == "__main__":
                set_alarm("09:45:00")
        ''', "The real program gets current_time from datetime.datetime.now().strftime(\"%H:%M:%S\"). A pretend clock lets you see the end without waiting."),
        X("The full program (run it on your own computer)", r'''
            import time
            import datetime

            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            print("Right now it is", current_time)

            # The full alarm clock from the video (needs `pip install pygame` and an MP3 file):
            #
            # import pygame
            #
            # def set_alarm(alarm_time):
            #     print(f"Alarm set for {alarm_time}")
            #     sound_file = "my_music.mp3"
            #     is_running = True
            #     while is_running:
            #         current_time = datetime.datetime.now().strftime("%H:%M:%S")
            #         print(current_time)
            #         if current_time == alarm_time:
            #             print("WAKE UP! 😴")
            #             pygame.mixer.init()
            #             pygame.mixer.music.load(sound_file)
            #             pygame.mixer.music.play()
            #             while pygame.mixer.music.get_busy():
            #                 time.sleep(1)
            #             is_running = False
            #         time.sleep(1)
            #
            # if __name__ == "__main__":
            #     alarm_time = input("Enter the alarm time (HH:MM:SS): ")
            #     set_alarm(alarm_time)
        ''', "pygame can't play sound in the browser runner, so the sound part is shown as comments. Copy it into a .py file on your computer."),
    ],
    syntax=[
        S('if __name__ == "__main__":', "Run only when executed directly"),
        S('datetime.datetime.now().strftime("%H:%M:%S")', "Current time as HH:MM:SS"),
        S("time.sleep(1)", "Wait one second"),
        S("pygame.mixer.init()", "Start the sound mixer"),
        S("pygame.mixer.music.load(path); pygame.mixer.music.play()", "Load and play a sound"),
        S("while pygame.mixer.music.get_busy():", "Wait while the sound plays"),
    ],
    mistakes=[
        M("Entering the alarm as 9:45 instead of 09:45:00.", "The strings must match exactly: zero-padded, 24-hour, with seconds."),
        M("Forgetting time.sleep(1).", "The loop spins as fast as possible and prints thousands of lines a second."),
        M("Never setting is_running to False.", "The loop runs forever. Stop it when the alarm triggers."),
        M("Program ends right after play().", "The music stops when the program ends; keep it alive with while pygame.mixer.music.get_busy()."),
        M("ModuleNotFoundError: No module named 'pygame'.", "Install it with pip install pygame (in the same environment you run Python from)."),
    ],
    accuracy=[
        "If the loop ever skips a second (e.g. the computer was busy), an exact == match can miss the alarm; comparing current_time >= alarm_time is more robust.",
        "The video edits pygame's __init__.py to hide its welcome message; setting the environment variable PYGAME_HIDE_SUPPORT_PROMPT=1 does the same without editing library files.",
    ],
    guided=[
        G("Complete the format string so current_time looks like `09:42:16`.",
          'import datetime\n\nmoment = datetime.datetime(2024, 7, 14, 9, 42, 16)\ncurrent_time = moment.strftime("___")\nprint(current_time)',
          'import datetime\n\nmoment = datetime.datetime(2024, 7, 14, 9, 42, 16)\ncurrent_time = moment.strftime("%H:%M:%S")\nprint(current_time)',
          "Hours, minutes, seconds, separated by colons."),
    ],
    check=[
        Q("predict", "What is printed?", "False", 'alarm_time = "9:45:00"\ncurrent_time = "09:45:00"\nprint(current_time == alarm_time)'),
        Q("predict", "What is printed?", "1\n2\nWAKE UP!", 'ticks = ["1", "2", "3"]\nis_running = True\ni = 0\nwhile is_running:\n    print(ticks[i])\n    if ticks[i] == "2":\n        print("WAKE UP!")\n        is_running = False\n    i += 1'),
        Q("concept", "Why does the video add while pygame.mixer.music.get_busy(): time.sleep(1) after play()?", "play() starts the sound in the background; without waiting, the program would end and the sound would stop after a moment."),
    ],
    takeaways=[
        "Main guard + function keeps the program organised.",
        "Compare the alarm string with now().strftime(\"%H:%M:%S\") every second.",
        "is_running + time.sleep(1) make a clean once-per-second loop.",
        "pygame.mixer: init, music.load, music.play, wait while get_busy().",
    ],
    cards=[
        Card("concept", "Why does the alarm loop call time.sleep(1)?", "To update the clock once per second instead of looping as fast as possible."),
        Card("syntax", "Get the current time as an HH:MM:SS string.", 'datetime.datetime.now().strftime("%H:%M:%S")'),
        Card("predict", "What is printed?", "09:05:07", 'import datetime\nprint(datetime.time(9, 5, 7).strftime("%H:%M:%S"))'),
        Card("debug", "The alarm was set to '7:30:00' and never rings. Why?", "now().strftime(\"%H:%M:%S\") gives '07:30:00'. The strings must match exactly, so enter 07:30:00."),
        Card("explain", "What does if __name__ == \"__main__\": do in the alarm program?", "It runs the input + set_alarm code only when the file is run directly, not when it's imported by another file."),
        Card("apply", "Play song.mp3 with pygame and wait until it finishes.", "pygame.mixer.init()\npygame.mixer.music.load(\"song.mp3\")\npygame.mixer.music.play()\nwhile pygame.mixer.music.get_busy():\n    time.sleep(1)"),
    ],
    exercises=[
        E("beginner", "Set the alarm",
          objective="Use a main guard with input and a function.",
          prompt="""
              Write `set_alarm(alarm_time)` that prints `Alarm set for <alarm_time>`. Under a main guard, ask
              `Enter the alarm time (HH:MM:SS): ` and call set_alarm. Nothing should happen when the file is
              imported.
          """,
          example_in="09:45:00", example_out="Alarm set for 09:45:00",
          starter=r'''
              def set_alarm(alarm_time):
                  pass


              alarm_time = input("Enter the alarm time (HH:MM:SS): ")
              set_alarm(alarm_time)
          ''',
          hints=['print(f"Alarm set for {alarm_time}")', 'Indent the input + call under if __name__ == "__main__":'],
          tests=[T(stdin=["09:45:00"], expect=["Alarm set for 09:45:00"]),
                 T(stdin=["06:30:00"], check="imported_output() == ''", name="nothing runs on import")],
          solution=r'''
              def set_alarm(alarm_time):
                  print(f"Alarm set for {alarm_time}")


              if __name__ == "__main__":
                  alarm_time = input("Enter the alarm time (HH:MM:SS): ")
                  set_alarm(alarm_time)
          ''',
          explain="The main guard keeps input() from running when another file imports set_alarm."),
        E("intermediate", "Clock face",
          objective="Turn a datetime into the alarm's time format.",
          prompt="""
              Write `clock_face(moment)` that returns the time of a datetime as `HH:MM:SS` (24-hour, zero-padded).
          """,
          example_in="clock_face(datetime(2024, 7, 14, 9, 42, 16))", example_out="'09:42:16'",
          starter=r'''
              import datetime


              def clock_face(moment):
                  return f"{moment.hour}:{moment.minute}:{moment.second}"


              print(clock_face(datetime.datetime(2024, 7, 14, 9, 42, 16)))
          ''',
          hints=["Single-digit values must be zero-padded.", 'return moment.strftime("%H:%M:%S")'],
          tests=[T(expect=["09:42:16"]),
                 T(check="clock_face(datetime.datetime(2024, 1, 1, 0, 0, 5)) == '00:00:05' and clock_face(datetime.datetime(2024, 1, 1, 23, 59, 59)) == '23:59:59'")],
          solution=r'''
              import datetime


              def clock_face(moment):
                  return moment.strftime("%H:%M:%S")


              print(clock_face(datetime.datetime(2024, 7, 14, 9, 42, 16)))
          ''',
          explain="strftime zero-pads, which the alarm comparison needs ('09:42:16', not '9:42:16')."),
        E("problem", "The alarm loop",
          objective="Loop once per tick until the alarm time, then stop.",
          prompt="""
              Write `set_alarm(alarm_time, clock)` where `clock()` returns the current time string. Loop while
              `is_running`: get current_time from clock(), print it, and when it equals alarm_time print
              `WAKE UP! 😴` and stop; sleep 1 second per tick. Return how many times you checked the clock.
              (Passing the clock in lets us test with a pretend clock; the real one would be
              `lambda: datetime.datetime.now().strftime("%H:%M:%S")`.)
          """,
          example_in='set_alarm("09:45:00", clock)', example_out="09:44:59\n09:45:00\nWAKE UP! 😴\n(returns 2)",
          starter=r'''
              import time


              def set_alarm(alarm_time, clock):
                  print(f"Alarm set for {alarm_time}")
                  checks = 0
                  return checks


              if __name__ == "__main__":
                  pretend_clock = iter(["09:44:58", "09:44:59", "09:45:00", "09:45:01"]).__next__
                  set_alarm("09:45:00", pretend_clock)
          ''',
          hints=["is_running = True, then while is_running:",
                 "current_time = clock(); checks += 1; print(current_time)",
                 "if current_time == alarm_time: print the wake-up message and set is_running = False. Then time.sleep(1)."],
          tests=[T(expect=["Alarm set for 09:45:00", "09:44:58", "09:44:59", "09:45:00", "WAKE UP! 😴"], absent=["09:45:01"]),
                 T(check="set_alarm('07:00:00', iter(['06:59:58', '06:59:59', '07:00:00', '07:00:01']).__next__) == 3"),
                 T(check="set_alarm('07:00:00', iter(['07:00:00']).__next__) == 1", name="alarm on the first tick")],
          solution=r'''
              import time


              def set_alarm(alarm_time, clock):
                  print(f"Alarm set for {alarm_time}")
                  checks = 0
                  is_running = True
                  while is_running:
                      current_time = clock()
                      checks += 1
                      print(current_time)
                      if current_time == alarm_time:
                          print("WAKE UP! 😴")
                          is_running = False
                      time.sleep(1)
                  return checks


              if __name__ == "__main__":
                  pretend_clock = iter(["09:44:58", "09:44:59", "09:45:00", "09:45:01"]).__next__
                  set_alarm("09:45:00", pretend_clock)
          ''',
          explain="The flag ends the loop right after the alarm; sleeping once per tick keeps a real clock at one line per second."),
        E("challenge", "Validate and snooze",
          objective="Check user input and do time arithmetic.",
          prompt="""
              Write:
              - `is_valid_time(text)`: True only for a real 24-hour time in HH:MM:SS form (e.g. "25:00:00" or
                "pizza" are False). Hint: `datetime.datetime.strptime(text, "%H:%M:%S")` raises ValueError for
                bad input.
              - `snooze(alarm_time, minutes)`: the alarm string moved later by that many minutes, wrapping past
                midnight ("23:55:00" + 10 -> "00:05:00"). Hint: add `datetime.timedelta(minutes=minutes)`.
          """,
          example_in='snooze("09:45:00", 5)', example_out="'09:50:00'",
          starter=r'''
              import datetime


              def is_valid_time(text):
                  return len(text) == 8


              def snooze(alarm_time, minutes):
                  pass
          ''',
          hints=["try: datetime.datetime.strptime(text, \"%H:%M:%S\") then return True; except ValueError: return False",
                 "moment = datetime.datetime.strptime(alarm_time, \"%H:%M:%S\") + datetime.timedelta(minutes=minutes)",
                 'return moment.strftime("%H:%M:%S")'],
          tests=[T(check="is_valid_time('09:45:00') and is_valid_time('00:00:00') and is_valid_time('23:59:59')"),
                 T(check="not is_valid_time('25:00:00') and not is_valid_time('pizza!!!') and not is_valid_time('09:60:00')"),
                 T(check="snooze('09:45:00', 5) == '09:50:00' and snooze('23:55:00', 10) == '00:05:00'")],
          solution=r'''
              import datetime


              def is_valid_time(text):
                  try:
                      datetime.datetime.strptime(text, "%H:%M:%S")
                      return True
                  except ValueError:
                      return False


              def snooze(alarm_time, minutes):
                  moment = datetime.datetime.strptime(alarm_time, "%H:%M:%S")
                  moment = moment + datetime.timedelta(minutes=minutes)
                  return moment.strftime("%H:%M:%S")
          ''',
          explain="strptime is the reverse of strftime (text -> datetime) and refuses impossible times. Adding a timedelta handles the rollover past midnight; formatting keeps only the time."),
    ],
)

# ---------------------------------------------------------------- 074
lesson(
    74,
    summary="""
        An iterator is an object that returns elements one at a time from a sequence or other data stream
        and remembers its position between calls. An object is an iterator if it follows the iterator
        protocol: `__iter__` returns the object itself, and `__next__` returns the next item and raises
        StopIteration when there are no more. Example: a Dice class with `rolls` and an internal `count`
        starting at 0; __next__ increments count and returns random.randint(1, 6) while count < rolls,
        otherwise raises StopIteration. A Dice object is iterable: `for die in Dice(3): print(die)`, and it
        works in a list comprehension. Behind the scenes Python translates the for loop into `iterator =
        iter(dice)`, then `while True:` with `roll = next(iterator)` in a try block and `except
        StopIteration: break`. iter() calls __iter__ and next() calls __next__.
    """,
    objectives=[
        "Explain what an iterator is and the iterator protocol",
        "Write a class with __iter__ and __next__",
        "Raise StopIteration to end the sequence",
        "Explain how a for loop uses iter() and next() behind the scenes",
    ],
    why="""
        Every for loop in Python runs on this protocol. Knowing it lets you make your own objects loopable
        and leads straight into generators (next video).
    """,
    terms=["iterator", "iterable", "iterator protocol", "__iter__", "__next__", "StopIteration", "iter()", "next()"],
    concepts=[
        C("Iterator", "An object that hands out elements one at a time and remembers where it is between calls."),
        C("__iter__", "Returns the iterator itself (return self). iter(obj) calls it."),
        C("__next__", "Returns the next element, or raises StopIteration when finished. next(obj) calls it."),
        C("StopIteration", "The signal that the iterator is exhausted. A for loop catches it and ends quietly."),
        C("What a for loop really does", "iterator = iter(obj); while True: try: item = next(iterator) ... except StopIteration: break."),
    ],
    examples=[
        X("A Dice iterator", r'''
            import random


            class Dice:
                def __init__(self, rolls):
                    self.rolls = rolls
                    self.count = 0

                def __iter__(self):
                    return self

                def __next__(self):
                    if self.count < self.rolls:
                        self.count += 1
                        return random.randint(1, 6)
                    else:
                        raise StopIteration


            for die in Dice(3):
                print(die)

            dice = [die for die in Dice(4)]
            print(dice)
        ''', "Random rolls each run. The object works in a for loop and in a list comprehension."),
        X("The for loop, translated", r'''
            class Countdown:
                def __init__(self, start):
                    self.current = start

                def __iter__(self):
                    return self

                def __next__(self):
                    if self.current <= 0:
                        raise StopIteration
                    self.current -= 1
                    return self.current + 1


            iterator = iter(Countdown(3))
            while True:
                try:
                    number = next(iterator)
                    print(number)
                except StopIteration:
                    break
        ''', "This is roughly what `for number in Countdown(3): print(number)` does for you."),
    ],
    syntax=[
        S("def __iter__(self):\n    return self", "Iterator returns itself"),
        S("def __next__(self):\n    ...\n    raise StopIteration", "Next item, or stop"),
        S("iter(obj)", "Calls obj.__iter__()"),
        S("next(iterator)", "Calls iterator.__next__()"),
    ],
    mistakes=[
        M("Never raising StopIteration.", "The for loop never ends. Raise it once all items are returned."),
        M("Forgetting to update the position (count).", "__next__ keeps returning the same thing forever."),
        M("Defining __next__ but not __iter__.", "A for loop calls iter() first: TypeError, object is not iterable."),
        M("Expecting to loop over the same iterator twice.", "Once exhausted it stays exhausted. Create a new one (e.g. Dice(3) again)."),
    ],
    accuracy=[
        "Lists, strings and dictionaries are iterables, not iterators: iter(my_list) creates a fresh iterator each time, which is why you can loop over a list many times.",
        "In the video's Dice, the class creates iterator objects; each object can be looped over only once.",
    ],
    guided=[
        G("Finish __next__ so the loop prints 1, 2, 3 and then stops.",
          "class UpTo:\n    def __init__(self, limit):\n        self.limit = limit\n        self.count = 0\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.count < self.limit:\n            self.count += 1\n            return self.count\n        raise ___\n\n\nfor number in UpTo(3):\n    print(number)",
          "class UpTo:\n    def __init__(self, limit):\n        self.limit = limit\n        self.count = 0\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.count < self.limit:\n            self.count += 1\n            return self.count\n        raise StopIteration\n\n\nfor number in UpTo(3):\n    print(number)",
          "Which exception tells the for loop there are no more items?"),
    ],
    check=[
        Q("predict", "What is printed?", "a\nb\ndone", 'letters = iter(["a", "b"])\nprint(next(letters))\nprint(next(letters))\ntry:\n    next(letters)\nexcept StopIteration:\n    print("done")'),
        Q("predict", "What is printed?", "[1, 2]\n[]", 'numbers = iter([1, 2])\nprint(list(numbers))\nprint(list(numbers))'),
        Q("concept", "Which two methods make an object an iterator, and what does each do?", "__iter__ returns the object itself; __next__ returns the next item and raises StopIteration when there are none left."),
    ],
    takeaways=[
        "Iterator protocol = __iter__ (return self) + __next__ (next item or StopIteration).",
        "iter() calls __iter__, next() calls __next__.",
        "A for loop is iter() + repeated next() until StopIteration.",
        "Iterators remember their position and are used up after one pass.",
    ],
    cards=[
        Card("concept", "What is an iterator?", "An object that returns elements one at a time and remembers its position between calls (it has __iter__ and __next__)."),
        Card("syntax", "How does __next__ signal that there are no more items?", "raise StopIteration"),
        Card("predict", "What is printed?", "p\ni", 'letters = iter("pizza")\nprint(next(letters))\nprint(next(letters))'),
        Card("debug", "Why does this loop never end?", "__next__ never raises StopIteration (and count never changes), so the for loop keeps asking for more.",
             "class Forever:\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        return 1"),
        Card("explain", "What does Python do behind the scenes for `for die in dice:`?", "It calls iter(dice), then repeatedly next() inside a try block, and breaks out when StopIteration is raised."),
        Card("apply", "Make a class Repeat(word, times) loopable so it gives word `times` times.", "Add __iter__ returning self and __next__ that counts up and returns word until times is reached, then raises StopIteration."),
    ],
    exercises=[
        E("beginner", "Roll the dice",
          objective="Write __next__ for the Dice iterator.",
          prompt="""
              Add `__next__` to Dice: while count < rolls, increase count and return random.randint(1, 6);
              otherwise raise StopIteration. The loop rolls 3 dice.
          """,
          example_in="(no input)", example_out="6\n1\n1",
          starter=r'''
              import random


              class Dice:
                  def __init__(self, rolls):
                      self.rolls = rolls
                      self.count = 0

                  def __iter__(self):
                      return self


              for die in Dice(3):
                  print(die)
          ''',
          hints=["def __next__(self):", "if self.count < self.rolls: self.count += 1 and return random.randint(1, 6)",
                 "else: raise StopIteration"],
          tests=[T(expect=["6", "1", "1"], rand={"randint": [6, 1, 1]}),
                 T(check="len(list(Dice(4))) == 4 and list(Dice(0)) == []"),
                 T(check="all(1 <= roll <= 6 for roll in Dice(20))")],
          solution=r'''
              import random


              class Dice:
                  def __init__(self, rolls):
                      self.rolls = rolls
                      self.count = 0

                  def __iter__(self):
                      return self

                  def __next__(self):
                      if self.count < self.rolls:
                          self.count += 1
                          return random.randint(1, 6)
                      else:
                          raise StopIteration


              for die in Dice(3):
                  print(die)
          ''',
          explain="count remembers how many dice were rolled; StopIteration ends the for loop after `rolls` dice."),
        E("intermediate", "A for loop without for",
          objective="Use iter(), next() and StopIteration by hand.",
          prompt="""
              Write `my_for(iterable, action)` that calls `action(item)` for every item, using iter(), next() and
              a try/except StopIteration instead of a for loop.
          """,
          example_in="my_for('abc', print)", example_out="a\nb\nc",
          starter=r'''
              def my_for(iterable, action):
                  pass


              my_for(["SpongeBob", "Patrick", "Sandy"], print)
          ''',
          hints=["iterator = iter(iterable)", "while True: try: action(next(iterator))", "except StopIteration: break"],
          tests=[T(expect=["SpongeBob", "Patrick", "Sandy"]),
                 T(check="(lambda out: (my_for('abc', out.append), out)[1])([]) == ['a', 'b', 'c']"),
                 T(check="(lambda out: (my_for([], out.append), out)[1])([]) == []", name="empty iterable"),
                 T(check="'next' in my_for.__code__.co_names and 'iter' in my_for.__code__.co_names", name="uses iter() and next()")],
          solution=r'''
              def my_for(iterable, action):
                  iterator = iter(iterable)
                  while True:
                      try:
                          item = next(iterator)
                      except StopIteration:
                          break
                      action(item)


              my_for(["SpongeBob", "Patrick", "Sandy"], print)
          ''',
          explain="That's the translation from the video: iter() once, next() repeatedly, and StopIteration means done."),
        E("problem", "Countdown iterator",
          objective="Design an iterator class from scratch.",
          prompt="""
              Write `Countdown(start)` whose objects give start, start - 1, ..., 1 and then stop.
              `for n in Countdown(3)` prints 3, 2, 1.
          """,
          example_in="list(Countdown(3))", example_out="[3, 2, 1]",
          starter=r'''
              class Countdown:
                  def __init__(self, start):
                      self.current = start
          ''',
          hints=["__iter__ returns self.",
                 "__next__: if self.current <= 0, raise StopIteration.",
                 "Otherwise remember the value, subtract 1 from self.current and return the value."],
          tests=[T(check="list(Countdown(3)) == [3, 2, 1] and list(Countdown(0)) == []"),
                 T(check="(lambda c: iter(c) is c)(Countdown(2))", name="__iter__ returns self"),
                 T(check="(lambda c: (list(c), list(c))[1])(Countdown(2)) == []", name="used up after one pass")],
          solution=r'''
              class Countdown:
                  def __init__(self, start):
                      self.current = start

                  def __iter__(self):
                      return self

                  def __next__(self):
                      if self.current <= 0:
                          raise StopIteration
                      value = self.current
                      self.current -= 1
                      return value
          ''',
          explain="self.current is the remembered position; once it reaches 0 every further next() raises StopIteration."),
        E("challenge", "Fibonacci up to a limit",
          objective="Keep more state inside an iterator.",
          prompt="""
              Write `Fibonacci(limit)` that gives the Fibonacci numbers 0, 1, 1, 2, 3, 5, 8, ... that are
              **less than or equal to** limit, then stops. Once finished, next() must keep raising StopIteration.
          """,
          example_in="list(Fibonacci(10))", example_out="[0, 1, 1, 2, 3, 5, 8]",
          starter=r'''
              class Fibonacci:
                  def __init__(self, limit):
                      self.limit = limit

                  def __iter__(self):
                      return self
          ''',
          hints=["Store two numbers: self.a = 0 and self.b = 1.",
                 "In __next__: if self.a > self.limit, raise StopIteration.",
                 "value = self.a; then self.a, self.b = self.b, self.a + self.b; return value"],
          tests=[T(check="list(Fibonacci(10)) == [0, 1, 1, 2, 3, 5, 8]"),
                 T(check="list(Fibonacci(0)) == [0] and list(Fibonacci(1)) == [0, 1, 1]"),
                 T(check="(lambda f: (list(f), raises(StopIteration, next, f))[1])(Fibonacci(5))", name="stays exhausted")],
          solution=r'''
              class Fibonacci:
                  def __init__(self, limit):
                      self.limit = limit
                      self.a = 0
                      self.b = 1

                  def __iter__(self):
                      return self

                  def __next__(self):
                      if self.a > self.limit:
                          raise StopIteration
                      value = self.a
                      self.a, self.b = self.b, self.a + self.b
                      return value
          ''',
          explain="The iterator keeps the last two numbers as its state; each next() produces one and advances. Because a only grows, it stays exhausted."),
    ],
)

# ---------------------------------------------------------------- 075
lesson(
    75,
    summary="""
        A generator is a function that behaves like an iterator, so it can be used in a for loop. It uses
        `yield` instead of return: yield pauses the function, returns a value, and resumes from there the
        next time, like a pause button or a drip faucet. That lets you iterate without loading everything into
        memory, which is great for large files. Example: `count_to(n)` first builds a list with a while loop
        and returns it, which works for 10 but runs out of memory (MemoryError) for a huge number. As a
        generator (no list, `yield count` inside the loop) the numbers arrive one at a time. Second example:
        a `read_file(file_path)` generator opens the file with a with block and, for every line, `yield
        line.strip()` (strip removes unwanted characters such as the newline at the ends); `for line in
        read_file(file_path): print(line)` reads the file line by line.
    """,
    objectives=[
        "Turn a list-returning function into a generator with yield",
        "Explain how yield pauses and resumes a function",
        "Read a file line by line with a generator",
        "Explain the memory benefit of generators",
    ],
    why="""
        Log files, datasets and streams can be far bigger than your memory. Generators process them one
        piece at a time, and they're the simplest way to write your own iterators.
    """,
    terms=["generator", "yield", "generator object", "lazy", "MemoryError", "strip()"],
    concepts=[
        C("Generator function", "Any function containing yield. Calling it doesn't run the body yet; it returns a generator object that you iterate over."),
        C("yield", "Pauses the function, hands out a value, and later resumes right after the yield with all local variables intact."),
        C("Memory", "return gives all the data at once (a full list in memory). yield gives one item at a time, like a drip faucet."),
        C("Generators are iterators", "They have __iter__ and __next__ automatically and raise StopIteration when the function ends."),
        C("Reading files lazily", "for line in file: yield line.strip() hands out one cleaned line at a time without loading the whole file."),
    ],
    examples=[
        X("List vs generator", r'''
            def count_to_list(n):
                numbers = []
                count = 1
                while count <= n:
                    numbers.append(count)
                    count += 1
                return numbers


            def count_to(n):
                count = 1
                while count <= n:
                    yield count
                    count += 1


            print(count_to_list(5))
            for number in count_to(5):
                print(number)
            print(type(count_to(5)).__name__)
        ''', "Same numbers, but the generator never builds the whole list."),
        X("Pause and resume", r'''
            def steps():
                print("start")
                yield 1
                print("resumed")
                yield 2
                print("finished")


            gen = steps()
            print(next(gen))
            print(next(gen))
            try:
                next(gen)
            except StopIteration:
                print("no more values")
        ''', "Each next() runs the function until the next yield, then pauses."),
        X("Reading a file with a generator", r'''
            with open("test.txt", "w") as file:   # setup: sample text
                file.write("The Lord of the Rings\n  is an epic novel  \nby J. R. R. Tolkien.\n")


            def read_file(file_path):
                with open(file_path, "r") as file:
                    for line in file:
                        yield line.strip()


            for line in read_file("test.txt"):
                print(line)
        ''', "strip() removes the newline and surrounding spaces from each line."),
    ],
    syntax=[
        S("def gen():\n    yield value", "A generator function"),
        S("for item in gen():", "Iterate over it"),
        S("next(generator)", "Get the next value manually"),
        S("yield line.strip()", "Hand out one cleaned line"),
    ],
    mistakes=[
        M("Using return inside the loop instead of yield.", "return ends the function after the first value. yield pauses and continues."),
        M("Expecting count_to(5) to print or return a list.", "Calling a generator only creates a generator object. Loop over it or call list() on it."),
        M("Reusing a generator.", "Like any iterator, it's used up after one pass. Call the function again for a fresh one."),
        M("Keeping the old list code.", "If you still build and return a list, you lose the memory benefit."),
    ],
    accuracy=[
        "For a small file the generator isn't necessary (as the video says); the benefit shows with large files.",
        "Counting to a 'kajillion' with a generator doesn't run out of memory, but it still takes forever: generators save memory, not time.",
    ],
    guided=[
        G("Replace the blank so count_to becomes a generator. Expected output: 1 2 3 on separate lines.",
          "def count_to(n):\n    count = 1\n    while count <= n:\n        ___ count\n        count += 1\n\n\nfor number in count_to(3):\n    print(number)",
          "def count_to(n):\n    count = 1\n    while count <= n:\n        yield count\n        count += 1\n\n\nfor number in count_to(3):\n    print(number)",
          "Which keyword pauses the function and hands out a value?"),
    ],
    check=[
        Q("predict", "What is printed?", "[1, 2, 3]", 'def count_to(n):\n    count = 1\n    while count <= n:\n        yield count\n        count += 1\n\nprint(list(count_to(3)))'),
        Q("predict", "What is printed?", "a\nhello\nb", 'def gen():\n    yield "a"\n    print("hello")\n    yield "b"\n\nfor letter in gen():\n    print(letter)'),
        Q("concept", "What is the main benefit of yield over returning a list?", "Values are produced one at a time, so the whole sequence never has to be in memory at once (e.g. reading huge files)."),
    ],
    takeaways=[
        "A function with yield is a generator.",
        "yield = pause, hand out a value, resume later.",
        "Generators are iterators: use them in for loops or with next().",
        "They save memory, which matters for large data like big files.",
    ],
    cards=[
        Card("concept", "What is a generator?", "A function that behaves like an iterator: it uses yield to pause, return a value, then resume."),
        Card("syntax", "Generator that yields each stripped line of an open file.", "for line in file:\n    yield line.strip()"),
        Card("predict", "What is printed?", "1\n2", 'def two():\n    yield 1\n    yield 2\n\ng = two()\nprint(next(g))\nprint(next(g))'),
        Card("predict", "What is printed?", "generator", 'def count_to(n):\n    yield n\n\nprint(type(count_to(5)).__name__)'),
        Card("debug", "Why does this only ever produce 1?", "return ends the function on the first pass. Use yield count to keep going.",
             "def count_to(n):\n    count = 1\n    while count <= n:\n        return count\n        count += 1"),
        Card("explain", "Why might count_to_list(10**10) crash while the generator version keeps going?", "The list version tries to hold every number in memory at once (MemoryError); the generator only ever holds the current count."),
        Card("apply", "You need to scan a 20 GB log file. Read it all with read() or use a generator?", "A generator (for line in file: yield ...), so only one line is in memory at a time."),
    ],
    exercises=[
        E("beginner", "count_to as a generator",
          objective="Replace a list with yield.",
          prompt="""
              Turn `count_to(n)` into a generator: remove the list and yield each count instead. The program
              asks for a number and prints 1 up to that number.
          """,
          example_in="5", example_out="1\n2\n3\n4\n5",
          starter=r'''
              def count_to(n):
                  numbers = []
                  count = 1
                  while count <= n:
                      numbers.append(count)
                      count += 1
                  return numbers


              number = int(input("Enter a number to count to: "))
              for n in count_to(number):
                  print(n)
          ''',
          hints=["Delete numbers = [] and the return.", "Replace numbers.append(count) with yield count."],
          tests=[T(stdin=["5"], expect=["1", "2", "3", "4", "5"]),
                 T(stdin=["3"], check="type(count_to(3)).__name__ == 'generator' and list(count_to(4)) == [1, 2, 3, 4]", name="it's a generator")],
          solution=r'''
              def count_to(n):
                  count = 1
                  while count <= n:
                      yield count
                      count += 1


              number = int(input("Enter a number to count to: "))
              for n in count_to(number):
                  print(n)
          ''',
          explain="The for loop asks for one value at a time; the generator pauses after each yield instead of building a list."),
        E("intermediate", "read_file generator",
          objective="Yield cleaned lines from a file.",
          prompt="""
              Write the generator `read_file(file_path)` that opens the file and yields each line with
              `.strip()` applied. Print every line of story.txt.
          """,
          example_in="(no input)", example_out="In a hole in the ground\nthere lived a hobbit.",
          starter=r'''
              with open("story.txt", "w") as file:   # setup
                  file.write("  In a hole in the ground\nthere lived a hobbit.  \n")


              def read_file(file_path):
                  with open(file_path, "r") as file:
                      return file.read()


              for line in read_file("story.txt"):
                  print(line)
          ''',
          hints=["for line in file:", "yield line.strip()"],
          tests=[T(expect=["In a hole in the ground\nthere lived a hobbit."]),
                 T(check="list(read_file('story.txt')) == ['In a hole in the ground', 'there lived a hobbit.']"),
                 T(check="type(read_file('story.txt')).__name__ == 'generator'", name="it's a generator")],
          solution=r'''
              with open("story.txt", "w") as file:   # setup
                  file.write("  In a hole in the ground\nthere lived a hobbit.  \n")


              def read_file(file_path):
                  with open(file_path, "r") as file:
                      for line in file:
                          yield line.strip()


              for line in read_file("story.txt"):
                  print(line)
          ''',
          explain="Looping over the file object gives one line at a time; strip() removes the newline and extra spaces."),
        E("problem", "Find errors lazily",
          objective="Filter lines inside a generator and use next().",
          prompt="""
              Write the generator `find_errors(file_path)` that yields only the stripped lines containing
              `ERROR`. Then print just the **first** error with next().
          """,
          example_in="(no input)", example_out="09:01 ERROR disk full",
          starter=r'''
              with open("app.log", "w") as file:   # setup
                  file.write("09:00 INFO started\n09:01 ERROR disk full\n09:02 INFO retry\n09:03 ERROR timeout\n")


              def find_errors(file_path):
                  pass
          ''',
          hints=["for line in file: if \"ERROR\" in line: yield line.strip()",
                 "print(next(find_errors(\"app.log\")))"],
          tests=[T(expect=["09:01 ERROR disk full"], absent=["timeout", "INFO"]),
                 T(check="list(find_errors('app.log')) == ['09:01 ERROR disk full', '09:03 ERROR timeout']"),
                 T(check="type(find_errors('app.log')).__name__ == 'generator'", name="it's a generator")],
          solution=r'''
              with open("app.log", "w") as file:   # setup
                  file.write("09:00 INFO started\n09:01 ERROR disk full\n09:02 INFO retry\n09:03 ERROR timeout\n")


              def find_errors(file_path):
                  with open(file_path, "r") as file:
                      for line in file:
                          if "ERROR" in line:
                              yield line.strip()


              print(next(find_errors("app.log")))
          ''',
          explain="next() runs the generator only until the first yield, so the rest of the file isn't even read."),
        E("challenge", "Endless Fibonacci",
          objective="Write an infinite generator and take only what you need.",
          prompt="""
              Write:
              - `fibonacci()`: an endless generator of 0, 1, 1, 2, 3, 5, 8, ...
              - `take(generator, n)`: a list of the next n values (use next())
              Endless generators are fine because values are only made when asked for.
          """,
          example_in="take(fibonacci(), 7)", example_out="[0, 1, 1, 2, 3, 5, 8]",
          starter=r'''
              def fibonacci():
                  pass


              def take(generator, n):
                  pass


              print(take(fibonacci(), 7))
          ''',
          hints=["a, b = 0, 1 then while True: yield a; a, b = b, a + b",
                 "take: [next(generator) for _ in range(n)]"],
          tests=[T(expect=["[0, 1, 1, 2, 3, 5, 8]"]),
                 T(check="take(fibonacci(), 0) == [] and take(fibonacci(), 12)[-1] == 89"),
                 T(check="(lambda g: (take(g, 3), take(g, 3))[1])(fibonacci()) == [2, 3, 5]", name="the generator remembers its place")],
          solution=r'''
              def fibonacci():
                  a, b = 0, 1
                  while True:
                      yield a
                      a, b = b, a + b


              def take(generator, n):
                  return [next(generator) for _ in range(n)]


              print(take(fibonacci(), 7))
          ''',
          explain="while True would hang a normal function, but a generator pauses at every yield, so it only computes the values you ask for. It also remembers where it stopped."),
    ],
)

# ---------------------------------------------------------------- 076
lesson(
    76,
    summary="""
        A generator expression is like a list comprehension with parentheses instead of square brackets:
        `(expression for value in iterable)`. It creates a generator that yields values one at a time, with
        no need to define a function or use yield, but it's less flexible than a generator function and can
        only be used once (not reusable). Examples: `counter = (count for count in range(1, number + 1))` then
        `for n in counter: print(n)`; reading a file inside a with block with `lines = (line.strip() for line
        in file)` (the expression doesn't close files itself, which is why it's inside with); and
        `squares = (x ** 2 for x in range(1, number + 1))`. An if condition can follow the iterable:
        `even_squares = (x ** 2 for x in range(1, number + 1) if x % 2 == 0)` gives 4, 16, 36, 64, 100 for 10.
    """,
    objectives=[
        "Write a generator expression with (expression for value in iterable)",
        "Add an if condition to filter values",
        "Read a file with a generator expression inside a with block",
        "Explain why a generator expression can only be used once",
    ],
    why="""
        Generator expressions give you the memory benefit of generators in one line, and they're the
        idiomatic way to feed sum(), max(), any() and friends.
    """,
    terms=["generator expression", "list comprehension", "lazy evaluation", "single-use", "if condition"],
    concepts=[
        C("Syntax", "(expression for value in iterable) builds a generator. [same thing] builds a full list."),
        C("If condition", "(expression for value in iterable if condition) skips values that fail the condition."),
        C("Single use", "Once you've looped over it, it's empty. Write it again (or use a generator function) to reuse it."),
        C("Inside with", "A generator expression over a file reads lines lazily, so it must be used while the file is still open."),
        C("Less flexible", "Only one expression; complex logic (several statements, try/except) belongs in a generator function."),
    ],
    examples=[
        X("Counting with a generator expression", r'''
            number = int(input("Enter a number to count up to: "))
            counter = (count for count in range(1, number + 1))

            for n in counter:
                print(n)
        ''', "range's end is exclusive, hence number + 1.", stdin=["5"]),
        X("Squares and even squares", r'''
            number = 10
            squares = (x ** 2 for x in range(1, number + 1))
            for square in squares:
                print(square, end=" ")
            print()

            even_squares = (x ** 2 for x in range(1, number + 1) if x % 2 == 0)
            for square in even_squares:
                print(square, end=" ")
            print()
        ''', "The if condition keeps only even x."),
        X("Reading a file + single use", r'''
            with open("test.txt", "w") as file:   # setup
                file.write("one\n  two  \nthree\n")

            with open("test.txt", "r") as file:
                lines = (line.strip() for line in file)
                for line in lines:
                    print(line)

            numbers = (n for n in range(3))
            print(list(numbers))
            print(list(numbers))   # already used up
        ''', "The second list() is empty: generator expressions aren't reusable."),
    ],
    syntax=[
        S("(expr for x in iterable)", "Generator expression"),
        S("(expr for x in iterable if condition)", "With a filter"),
        S("[expr for x in iterable]", "Compare: list comprehension"),
        S("sum(x ** 2 for x in range(5))", "Feed a function directly (extra parentheses optional)"),
    ],
    mistakes=[
        M("Using square brackets.", "[...] is a list comprehension that builds everything at once. Use (...) for a generator."),
        M("Looping over the same generator expression twice.", "The second loop gets nothing. Recreate it."),
        M("Using a generator expression over a file after the with block.", "The file is closed: ValueError: I/O operation on closed file. Consume it inside the block."),
        M("Expecting print(gen) to show the values.", "You see <generator object ...>. Loop over it or use list()."),
    ],
    accuracy=[
        "When a generator expression is the only argument of a function you can drop its own parentheses: sum(x * x for x in numbers).",
        "range(1, number + 1) is already lazy, so (count for count in range(...)) is mainly a demonstration; generator expressions shine when transforming or filtering.",
    ],
    guided=[
        G("Make even_squares a generator expression with an if condition. Expected output: `4 16 36`.",
          "even_squares = (x ** 2 for x in range(1, 7) ___)\nprint(*even_squares)",
          "even_squares = (x ** 2 for x in range(1, 7) if x % 2 == 0)\nprint(*even_squares)",
          "Keep x only when dividing by 2 leaves no remainder."),
    ],
    check=[
        Q("predict", "What is printed?", "30", "print(sum(x ** 2 for x in range(1, 5)))"),
        Q("predict", "What is printed?", "[0, 1, 2]\n[]", "numbers = (n for n in range(3))\nprint(list(numbers))\nprint(list(numbers))"),
        Q("concept", "How is a generator expression different from a list comprehension?", "It uses parentheses and yields values one at a time (lazily, single-use) instead of building the whole list in memory."),
    ],
    takeaways=[
        "(expression for value in iterable) makes a generator.",
        "Add if condition after the iterable to filter.",
        "No function or yield needed, but it's single-use and less flexible.",
        "Use it inside a with block when it reads a file.",
    ],
    cards=[
        Card("concept", "What is a generator expression?", "A list-comprehension-like expression in parentheses that creates a generator yielding values one at a time."),
        Card("syntax", "Generator of the squares of the odd numbers 1-9.", "(x ** 2 for x in range(1, 10) if x % 2 == 1)"),
        Card("predict", "What is printed?", "4 16", "evens = (x ** 2 for x in range(1, 5) if x % 2 == 0)\nprint(*evens)"),
        Card("predict", "What is printed?", "6", "print(max(len(word) for word in ['pizza', 'banana', 'kiwi']))"),
        Card("debug", "Why does the second loop print nothing?", "A generator expression can only be used once. Recreate it before looping again.",
             "squares = (x * x for x in range(3))\nfor s in squares:\n    print(s)\nfor s in squares:\n    print(s)"),
        Card("explain", "When would you choose a generator function over a generator expression?", "When the logic needs more than one expression: several steps, try/except, or you want to reuse it by calling it again."),
        Card("apply", "Count the non-empty lines of an open file with a generator expression.", "sum(1 for line in file if line.strip())"),
    ],
    exercises=[
        E("beginner", "Counter expression",
          objective="Replace a list comprehension with a generator expression.",
          prompt="""
              `counter` is built with square brackets. Make it a generator expression. The program counts from 1
              up to the number entered.
          """,
          example_in="5", example_out="1\n2\n3\n4\n5",
          starter=r'''
              number = int(input("Enter a number to count up to: "))
              counter = [count for count in range(1, number + 1)]

              for n in counter:
                  print(n)
          ''',
          hints=["[ ... ] builds a whole list at once; a generator expression uses a different kind of bracket.",
                 "Swap the square brackets [ ] for parentheses ( )."],
          tests=[T(stdin=["5"], expect=["1", "2", "3", "4", "5"]),
                 T(stdin=["3"], check="type(counter).__name__ == 'generator'", name="it's a generator")],
          solution=r'''
              number = int(input("Enter a number to count up to: "))
              counter = (count for count in range(1, number + 1))

              for n in counter:
                  print(n)
          ''',
          explain="Parentheses turn the comprehension into a lazy generator; the loop pulls one value at a time."),
        E("intermediate", "Even squares",
          objective="Filter with an if condition in a generator expression.",
          prompt="""
              Ask `Enter a number to square up to: ` and print the squares of only the **even** numbers from 1
              to that number, one per line, using a generator expression called `even_squares`.
          """,
          example_in="10", example_out="4\n16\n36\n64\n100",
          starter=r'''
              number = int(input("Enter a number to square up to: "))
              even_squares = None

              for square in even_squares:
                  print(square)
          ''',
          hints=["(x ** 2 for x in range(1, number + 1) ...)", "Add if x % 2 == 0 after the range."],
          tests=[T(stdin=["10"], expect=["4", "16", "36", "64", "100"], absent=["9", "25", "49", "81"]),
                 T(stdin=["3"], expect=["4"], absent=["9"], check="type(even_squares).__name__ == 'generator'")],
          solution=r'''
              number = int(input("Enter a number to square up to: "))
              even_squares = (x ** 2 for x in range(1, number + 1) if x % 2 == 0)

              for square in even_squares:
                  print(square)
          ''',
          explain="Odd x fail the condition and are skipped before squaring."),
        E("problem", "Word count without a list",
          objective="Use a generator expression over a file inside a with block.",
          prompt="""
              Write `count_words(file_path)` that returns the total number of words in the file. Use a
              generator expression over the file's lines inside the with block, e.g. with sum().
          """,
          example_in='count_words("poem.txt")', example_out="9",
          starter=r'''
              with open("poem.txt", "w") as file:   # setup
                  file.write("Roses are red\nViolets are blue\n\nI like pizza\n")


              def count_words(file_path):
                  with open(file_path, "r") as file:
                      lines = (line.strip() for line in file)
                  return len(lines)


              print(count_words("poem.txt"))
          ''',
          hints=["len(line.split()) is the number of words on one line.",
                 "return sum(len(line.split()) for line in file) inside the with block."],
          tests=[T(expect=["9"]),
                 T(check="count_words('poem.txt') == 9")],
          solution=r'''
              with open("poem.txt", "w") as file:   # setup
                  file.write("Roses are red\nViolets are blue\n\nI like pizza\n")


              def count_words(file_path):
                  with open(file_path, "r") as file:
                      return sum(len(line.split()) for line in file)


              print(count_words("poem.txt"))
          ''',
          explain="sum() pulls one line's word count at a time while the file is still open; no list of lines is ever built."),
        E("challenge", "Sales pipeline",
          objective="Chain generator expressions to clean and filter data.",
          prompt="""
              sales.txt has one value per line, but some lines are blank or say `N/A`. Write:
              - `total_sales(path)`: the sum of all valid numbers (as floats)
              - `first_over(path, limit)`: the first valid number greater than limit, or None
              Use chained generator expressions (stripped lines -> valid lines -> floats).
          """,
          example_in='first_over("sales.txt", 20)', example_out="25.5",
          starter=r'''
              with open("sales.txt", "w") as file:   # setup
                  file.write("12.5\n\nN/A\n25.5\n7\n  40 \n")


              def total_sales(path):
                  pass


              def first_over(path, limit):
                  pass


              print(total_sales("sales.txt"))
              print(first_over("sales.txt", 20))
          ''',
          hints=["lines = (line.strip() for line in file)",
                 'valid = (line for line in lines if line and line != "N/A") then numbers = (float(v) for v in valid)',
                 "first_over: next((n for n in numbers if n > limit), None) returns None when there is no match."],
          tests=[T(expect=["85.0", "25.5"]),
                 T(check="total_sales('sales.txt') == 85.0"),
                 T(check="first_over('sales.txt', 30) == 40.0 and first_over('sales.txt', 100) is None")],
          solution=r'''
              with open("sales.txt", "w") as file:   # setup
                  file.write("12.5\n\nN/A\n25.5\n7\n  40 \n")


              def sales_numbers(file):
                  lines = (line.strip() for line in file)
                  valid = (line for line in lines if line and line != "N/A")
                  return (float(value) for value in valid)


              def total_sales(path):
                  with open(path, "r") as file:
                      return sum(sales_numbers(file))


              def first_over(path, limit):
                  with open(path, "r") as file:
                      return next((number for number in sales_numbers(file) if number > limit), None)


              print(total_sales("sales.txt"))
              print(first_over("sales.txt", 20))
          ''',
          explain="Each generator expression feeds the next one, so a line flows through strip -> filter -> float one at a time. next() with a default stops at the first match."),
    ],
)
