from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 018
lesson(
    18,
    summary="""
        for loops execute a block a fixed number of times by iterating over something iterable:
        range(1, 11) to count to 10 (the end is exclusive), reversed(range(1, 11)) to count down
        to 'Happy New Year', a step such as range(1, 11, 2), iterating over the characters of a
        credit-card string, and the keywords continue (skip 13) and break (stop at 13).
    """,
    objectives=[
        "Loop over range(start, stop, step) and predict the values",
        "Count backwards with reversed() or a negative step",
        "Iterate over the characters of a string",
        "Use continue and break correctly",
    ],
    why="""
        When you know how many times something should happen — or you want to process every item
        of a sequence — a for loop is shorter and safer than a while loop: there's no counter
        to forget to update.
    """,
    concepts=[
        C("for x in iterable", "Runs the body once per item; x holds the current item."),
        C("range(start, stop, step)", "Numbers from start up to but NOT including stop. range(5) = 0..4."),
        C("reversed()", "Iterates a sequence backwards: reversed(range(1, 11)) = 10..1."),
        C("continue", "Skips the rest of the current iteration and moves to the next one."),
        C("break", "Leaves the loop entirely."),
    ],
    examples=[
        X("Counting", '''
            for x in range(1, 11):
                print(x, end=" ")
            print()
            for x in reversed(range(1, 11)):
                print(x, end=" ")
            print("HAPPY NEW YEAR!")
            for x in range(1, 11, 3):
                print(x, end=" ")
        ''', "range(1, 11, 3) gives 1 4 7 10."),
        X("Iterating a string", '''
            credit_card = "1234-5678"
            for x in credit_card:
                print(x)
        ''', "Strings are iterable: one character per iteration."),
        X("continue vs break", '''
            for x in range(1, 21):
                if x == 13:
                    continue
                print(x, end=" ")
            print()
            for x in range(1, 21):
                if x == 13:
                    break
                print(x, end=" ")
        ''', "The first loop skips 13; the second stops at 13."),
    ],
    syntax=[S("for x in range(a, b):", "x = a, a+1, …, b-1"), S("range(a, b, step)", "Count by step"), S("for x in reversed(range(a, b)):", "Count down"),
            S("for ch in text:", "Each character"), S("continue / break", "Skip iteration / leave loop")],
    mistakes=[
        M("Expecting range(1, 10) to include 10.", "The stop value is exclusive. Use range(1, 11) to reach 10."),
        M("Modifying the loop variable expecting to skip ahead.", "Changing x inside a for loop doesn't affect the next value; use continue."),
        M("Using break when you meant continue.", "break ends the whole loop; continue skips just one iteration."),
    ],
    guided=[G("Print the even numbers from 2 to 20 inclusive using a step.", 'for n in range(___, ___, ___):\n    print(n)', 'for n in range(2, 21, 2):\n    print(n)', "Stop must be one past 20.")],
    check=[
        Q("predict", "What is printed?", "0 1 2 3 4", 'for i in range(5):\n    print(i, end=" ")'),
        Q("predict", "What is printed?", "5 4 3", 'for i in range(5, 2, -1):\n    print(i, end=" ")'),
        Q("predict", "What is printed?", "1 2 4 5", 'for i in range(1, 6):\n    if i == 3:\n        continue\n    print(i, end=" ")'),
    ],
    takeaways=["for iterates over anything iterable: ranges, strings, lists…", "range's stop is exclusive.", "Count down with reversed() or a negative step.", "continue skips; break exits."],
    cards=[
        Card("predict", "What is printed?", "1 3 5 7 9", 'for x in range(1, 10, 2):\n    print(x, end=" ")'),
        Card("predict", "What is printed?", "1 2", 'for x in range(1, 6):\n    if x == 3:\n        break\n    print(x, end=" ")'),
        Card("concept", "continue vs break?", "continue skips to the next iteration; break exits the loop."),
        Card("syntax", "Count down from 10 to 1 with range only (no reversed).", "range(10, 0, -1)"),
        Card("debug", "This should print 1 to 5 but stops at 4. Fix it.", "Stop is exclusive: range(1, 6).", "for i in range(1, 5):\n    print(i)"),
        Card("explain", "When is a for loop a better choice than a while loop?", "When the number of iterations is known or you're processing each item of a sequence; no manual counter needed."),
    ],
    exercises=[
        E("beginner", "Countdown",
          objective="Count backwards with a for loop.",
          prompt="Ask for a number n and print n down to 1, one per line, then `Happy New Year!`.",
          example_in="3", example_out="3\n2\n1\nHappy New Year!",
          starter="", hints=["reversed(range(1, n + 1)) or range(n, 0, -1)", "The stop value is exclusive.", "Print the message after the loop (not indented)."],
          tests=[T(stdin=["3"], expect=["3\n2\n1\nHappy New Year!"]), T(stdin=["1"], expect=["1\nHappy New Year!"])],
          solution='n = int(input("Count down from: "))\nfor x in range(n, 0, -1):\n    print(x)\nprint("Happy New Year!")',
          explain="range(n, 0, -1) starts at n and stops before 0, giving n…1."),
        E("intermediate", "Skip the unlucky number",
          objective="Use continue to skip values.",
          prompt="Ask for a number n and print 1..n on ONE line separated by spaces, but skip every multiple of 13.",
          example_in="27", example_out="1 2 3 4 5 6 7 8 9 10 11 12 14 15 16 17 18 19 20 21 22 23 24 25 27",
          starter="", hints=["x % 13 == 0 means a multiple of 13.", "continue skips the print.", 'print(x, end=" ")'],
          tests=[T(stdin=["27"], expect=["12 14", "25 27"], absent=[" 13 ", " 26 "]), T(stdin=["5"], expect=["1 2 3 4 5"])],
          solution='n = int(input("n: "))\nfor x in range(1, n + 1):\n    if x % 13 == 0:\n        continue\n    print(x, end=" ")\nprint()',
          explain="continue jumps straight to the next number, so multiples of 13 never reach print()."),
        E("problem", "Count vowels",
          objective="Iterate over a string and accumulate a count.",
          prompt="Ask for a sentence and print `Vowels: <n>` counting a, e, i, o, u (upper or lower case).",
          example_in="Hello World", example_out="Vowels: 3",
          starter="", hints=["Loop over each character.", "Lowercase the sentence first.", 'if ch == "a" or ch == "e" ... (or check if it is in "aeiou")'],
          tests=[T(stdin=["Hello World"], expect=["Vowels: 3"]), T(stdin=["AEIOU xyz"], expect=["Vowels: 5"]), T(stdin=["rhythm"], expect=["Vowels: 0"])],
          solution='sentence = input("Sentence: ").lower()\ncount = 0\nfor ch in sentence:\n    if ch in "aeiou":\n        count += 1\nprint(f"Vowels: {count}")',
          explain="A counter starts at 0 and grows by 1 each time a character passes the test. `ch in \"aeiou\"` checks membership (covered fully in lesson 37)."),
        E("challenge", "First repeated character",
          objective="Use break to stop early when an answer is found.",
          prompt="""
              Ask for a word and print `First repeat: <ch>` for the first character that also
              appeared EARLIER in the word, or `No repeats` if there is none.
          """,
          example_in="abcbd", example_out="First repeat: b",
          starter="", hints=["You can check whether ch appears in the part of the word before position i: word[:i]", "Loop with an index: for i in range(len(word)):", "When found, print and break. How will you know afterwards that nothing was found?"],
          tests=[T(stdin=["abcbd"], expect=["First repeat: b"]), T(stdin=["python"], expect=["No repeats"]), T(stdin=["aa"], expect=["First repeat: a"])],
          solution='word = input("Word: ")\nfound = False\nfor i in range(len(word)):\n    if word[i] in word[:i]:\n        print(f"First repeat: {word[i]}")\n        found = True\n        break\nif not found:\n    print("No repeats")',
          explain="break stops as soon as the first repeat is found. A flag variable (found) remembers whether the loop ended early. (Python also has for/else for exactly this.)"),
    ],
)

# ---------------------------------------------------------------- 019
lesson(
    19,
    summary="""
        Nested loops: a loop inside another loop (outer and inner). The video prints 1–9 on one
        line using print(x, end=""), repeats that 3 times with an outer loop (renaming the inner
        counter to y to avoid a clash), adds a blank print() after each row, and builds a
        rectangle of a chosen symbol from user-entered rows and columns.
    """,
    objectives=[
        "Trace how many times an inner loop body runs",
        "Use print(end=...) and an empty print() to shape rows",
        "Use different counter names for inner and outer loops",
        "Build 2-D text patterns",
    ],
    why="""
        Grids are everywhere: tables, game boards, images, matrices. Visiting every cell means
        'for each row, for each column' — a nested loop.
    """,
    concepts=[
        C("Outer / inner loop", "The inner loop runs completely for EACH iteration of the outer loop."),
        C("Total iterations", "outer × inner. 3 rows × 9 columns = 27 inner iterations."),
        C("end=", "print(x, end=\"\") replaces the default newline so output stays on one line."),
        C("Row break", "An empty print() after the inner loop moves to the next line."),
    ],
    examples=[
        X("Three rows of 1–9", '''
            for x in range(3):
                for y in range(1, 10):
                    print(y, end="")
                print()
        ''', "print() is in the outer loop only: one newline per row."),
        X("Rectangle", '''
            rows = int(input("Enter the # of rows: "))
            columns = int(input("Enter the # of columns: "))
            symbol = input("Enter a symbol to use: ")
            for x in range(rows):
                for y in range(columns):
                    print(symbol, end="")
                print()
        ''', "The outer loop controls rows, the inner loop columns.", stdin=["3", "5", "*"]),
    ],
    syntax=[S('print(x, end="")', "No newline after x"), S("print()", "Just a newline"), S("for r in range(rows):\\n    for c in range(cols):", "Visit every cell")],
    mistakes=[
        M("Reusing the same counter name in both loops.", "Inner and outer counters must differ (x and y, row and col)."),
        M("Putting the row-ending print() inside the inner loop.", "Then every symbol gets its own line. It belongs after the inner loop, in the outer loop's body."),
    ],
    guided=[G("Print a 2×4 grid of #.", 'for r in range(___):\n    for c in range(___):\n        print("#", end=___)\n    ___', 'for r in range(2):\n    for c in range(4):\n        print("#", end="")\n    print()', "Outer = rows, inner = columns, newline after each row.")],
    check=[
        Q("predict", "What is printed?", "**\n**\n**", 'for i in range(3):\n    for j in range(2):\n        print("*", end="")\n    print()'),
        Q("concept", "How many times does the innermost print run for range(4) outer and range(5) inner?", "20 (4 × 5)."),
    ],
    takeaways=["Inner loop completes fully per outer iteration.", "end=\"\" keeps output on a line; print() ends a row.", "Different counter names per level."],
    cards=[
        Card("predict", "What is printed?", "12\n12", 'for a in range(2):\n    for b in range(1, 3):\n        print(b, end="")\n    print()'),
        Card("concept", "Outer loop range(3), inner range(4): how many inner iterations in total?", "12"),
        Card("debug", "Why does every * appear on its own line?", "The empty print() is inside the inner loop. Dedent it to the outer loop.", 'for r in range(2):\n    for c in range(3):\n        print("*", end="")\n        print()'),
        Card("apply", "How would you print a right triangle of * with 4 rows (1, 2, 3, 4 stars)?", "for r in range(1, 5): for c in range(r): print(\"*\", end=\"\"); then print() — the inner range depends on r."),
    ],
    exercises=[
        E("beginner", "Symbol rectangle",
          objective="Rebuild the nested-loop rectangle.",
          prompt="Ask for rows, columns and a symbol, then print a rectangle of that symbol.",
          example_in="2\n4\n$", example_out="$$$$\n$$$$",
          starter="", hints=["Outer loop: rows. Inner: columns.", 'print(symbol, end="")', "print() after the inner loop"],
          tests=[T(stdin=["2", "4", "$"], expect=["$$$$\n$$$$\n"]), T(stdin=["3", "1", "*"], expect=["*\n*\n*\n"])],
          solution='rows = int(input("Rows: "))\ncolumns = int(input("Columns: "))\nsymbol = input("Symbol: ")\nfor r in range(rows):\n    for c in range(columns):\n        print(symbol, end="")\n    print()',
          explain="Each outer iteration prints one complete row: `columns` symbols and then a newline."),
        E("intermediate", "Right triangle",
          objective="Make the inner loop depend on the outer counter.",
          prompt="Ask for a height n and print a triangle: row 1 has 1 `*`, row 2 has 2 … row n has n.",
          example_in="4", example_out="*\n**\n***\n****",
          starter="", hints=["Row numbers 1..n: range(1, n + 1)", "Inner loop runs `row` times.", "for c in range(row):"],
          tests=[T(stdin=["4"], expect=["*\n**\n***\n****\n"]), T(stdin=["1"], expect=["*\n"])],
          solution='n = int(input("Height: "))\nfor row in range(1, n + 1):\n    for c in range(row):\n        print("*", end="")\n    print()',
          explain="Using the outer counter as the inner loop's limit makes each row one longer than the previous."),
        E("problem", "Multiplication table",
          objective="Use both counters in the computation.",
          prompt="Ask for n and print an n×n multiplication table; each number followed by a single space, one row per line.",
          example_in="3", example_out="1 2 3 \n2 4 6 \n3 6 9 ",
          starter="", hints=["Values come from both counters: r * c", "Counters from 1 to n inclusive.", 'print(r * c, end=" ")'],
          tests=[T(stdin=["3"], expect=["1 2 3 \n2 4 6 \n3 6 9 \n"]), T(stdin=["1"], expect=["1 \n"])],
          solution='n = int(input("n: "))\nfor r in range(1, n + 1):\n    for c in range(1, n + 1):\n        print(r * c, end=" ")\n    print()',
          explain="Cell (r, c) holds r × c; nested loops visit every (r, c) pair exactly once."),
        E("challenge", "Hollow box",
          objective="Decide what to print per cell using the position.",
          prompt="""
              Ask for a size n (>= 2) and print a hollow square: `#` on the border, a space inside.
              For n = 4:

                  ####
                  #  #
                  #  #
                  ####
          """,
          example_in="4", example_out="####\n#  #\n#  #\n####",
          starter="", hints=["A cell is on the border if it's in the first/last row or first/last column.", "r == 0 or r == n - 1 or c == 0 or c == n - 1", "Print \"#\" or \" \" with end=\"\""],
          tests=[T(stdin=["4"], expect=["####\n#  #\n#  #\n####\n"]), T(stdin=["2"], expect=["##\n##\n"])],
          solution='n = int(input("Size: "))\nfor r in range(n):\n    for c in range(n):\n        if r == 0 or r == n - 1 or c == 0 or c == n - 1:\n            print("#", end="")\n        else:\n            print(" ", end="")\n    print()',
          explain="Inside the nested loops you know each cell's coordinates, so a condition on (r, c) decides what to draw. This is how grids in games are rendered."),
    ],
)

# ---------------------------------------------------------------- 020
lesson(
    20,
    summary="""
        Countdown timer: import time, time.sleep(seconds), read a duration, loop
        `for x in range(my_time, 0, -1)`, compute seconds = x % 60, minutes = int(x / 60) % 60,
        hours = int(x / 3600), display f"{hours:02}:{minutes:02}:{seconds:02}", sleep 1 second
        per iteration, then print "TIME'S UP!".
    """,
    objectives=[
        "Pause a program with time.sleep()",
        "Count down with a negative range step",
        "Convert total seconds into hours/minutes/seconds with / and %",
        "Format a clock with zero padding",
    ],
    why="""
        Breaking a quantity into units with division and remainder is a pattern you'll meet in
        clocks, currency (cents), pagination and data sizes.
    """,
    concepts=[
        C("time.sleep(s)", "Pauses the program for s seconds (from the time module)."),
        C("range(n, 0, -1)", "n, n-1, …, 1."),
        C("% 60", "Keeps seconds/minutes in 0–59 — the remainder after removing whole minutes/hours."),
        C("int(x / 60)", "Whole minutes in x seconds. (x // 60 does the same with integer division.)"),
    ],
    examples=[
        X("Countdown timer", '''
            import time

            my_time = int(input("Enter the time in seconds: "))
            for x in range(my_time, 0, -1):
                seconds = x % 60
                minutes = int(x / 60) % 60
                hours = int(x / 3600)
                print(f"{hours:02}:{minutes:02}:{seconds:02}")
                time.sleep(1)
            print("TIME'S UP!")
        ''', "In the app runner time.sleep is skipped; run it in the notebook or VS Code to see real timing.", stdin=["65"]),
    ],
    syntax=[S("import time", "Load the time module"), S("time.sleep(1)", "Wait one second"), S("f\"{h:02}:{m:02}:{s:02}\"", "Zero-padded clock")],
    mistakes=[
        M("Forgetting % 60 on minutes.", "3700 seconds would show 61 minutes. Minutes must wrap at 60 too."),
        M("Range stop of 1 instead of 0.", "range(n, 1, -1) never shows 1. The stop is exclusive."),
        M("Not converting the division to int.", "x / 60 is a float like 1.083; int() (or //) gives whole minutes."),
    ],
    accuracy=["`int(x / 60)` works for positive numbers; Python's integer division `x // 60` is the idiomatic equivalent."],
    guided=[G("Convert 3725 seconds to h, m, s and print 01:02:05.", 'x = 3725\nh = int(x / ___)\nm = int(x / 60) % ___\ns = x % ___\nprint(f"{h:02}:{m:02}:{s:02}")',
              'x = 3725\nh = int(x / 3600)\nm = int(x / 60) % 60\ns = x % 60\nprint(f"{h:02}:{m:02}:{s:02}")', "3600 seconds per hour, 60 per minute.")],
    check=[
        Q("predict", "What is printed?", "01:01:05", 'x = 3665\nprint(f"{int(x / 3600):02}:{int(x / 60) % 60:02}:{x % 60:02}")'),
        Q("concept", "Why does minutes need % 60 but hours doesn't (in this program)?", "Minutes must wrap after 59 into hours. There's no 'days' field, so hours can grow freely."),
    ],
    takeaways=["time.sleep pauses; range(n, 0, -1) counts down.", "Units: divide for the big unit, % for what's left.", ":02 zero-pads clock fields."],
    cards=[
        Card("predict", "What is printed?", "05", 'print(f"{65 % 60:02}")'),
        Card("syntax", "Pause the program for half a second.", "import time\ntime.sleep(0.5)"),
        Card("concept", "How do you get whole minutes from x seconds?", "int(x / 60) or x // 60"),
        Card("debug", "The timer never displays 1. Why?", "The stop value 1 is excluded. Use range(t, 0, -1).", "for x in range(t, 1, -1):\n    print(x)"),
        Card("apply", "Convert 250 cents into dollars and cents.", "dollars = 250 // 100 (2), cents = 250 % 100 (50)"),
    ],
    exercises=[
        E("beginner", "Countdown clock",
          objective="Rebuild the timer display.",
          prompt="Ask for seconds and print each remaining time as HH:MM:SS from that value down to 1, then `TIME'S UP!`. Use time.sleep(1) between lines.",
          example_in="3", example_out="00:00:03\n00:00:02\n00:00:01\nTIME'S UP!",
          starter="import time\n", hints=["for x in range(t, 0, -1):", "seconds = x % 60, minutes = int(x / 60) % 60, hours = int(x / 3600)", 'f"{hours:02}:{minutes:02}:{seconds:02}"'],
          tests=[T(stdin=["3"], expect=["00:00:03\n00:00:02\n00:00:01\nTIME'S UP!"]), T(stdin=["3601"], expect=["01:00:01\n01:00:00\n00:59:59"])],
          solution='import time\nt = int(input("Seconds: "))\nfor x in range(t, 0, -1):\n    seconds = x % 60\n    minutes = int(x / 60) % 60\n    hours = int(x / 3600)\n    print(f"{hours:02}:{minutes:02}:{seconds:02}")\n    time.sleep(1)\nprint("TIME\'S UP!")',
          explain="The second test crosses an hour boundary (3601 → 3600 → 3599), which only displays correctly if minutes wrap with % 60."),
        E("intermediate", "Count-up stopwatch",
          objective="Reuse the unit conversion for counting up.",
          prompt="Ask for seconds n and print MM:SS for every second from 0 up to n inclusive.",
          example_in="2", example_out="00:00\n00:01\n00:02",
          starter="", hints=["range(0, n + 1)", "minutes = int(x / 60); seconds = x % 60", "No hours this time."],
          tests=[T(stdin=["2"], expect=["00:00\n00:01\n00:02\n"]), T(stdin=["61"], expect=["00:59\n01:00\n01:01\n"])],
          solution='n = int(input("Seconds: "))\nfor x in range(0, n + 1):\n    print(f"{int(x / 60):02}:{x % 60:02}")',
          explain="Same arithmetic, different direction: the range now goes up and includes n."),
        E("problem", "Human-readable duration",
          objective="Convert seconds to days, hours, minutes, seconds.",
          prompt="Ask for a number of seconds and print `<d>d <h>h <m>m <s>s`, e.g. 90061 → `1d 1h 1m 1s`.",
          example_in="90061", example_out="1d 1h 1m 1s",
          starter="", hints=["86400 seconds in a day.", "hours must now wrap with % 24.", "days = x // 86400; hours = x // 3600 % 24 ..."],
          tests=[T(stdin=["90061"], expect=["1d 1h 1m 1s"]), T(stdin=["59"], expect=["0d 0h 0m 59s"]), T(stdin=["172800"], expect=["2d 0h 0m 0s"])],
          solution='x = int(input("Seconds: "))\ndays = x // 86400\nhours = x // 3600 % 24\nminutes = x // 60 % 60\nseconds = x % 60\nprint(f"{days}d {hours}h {minutes}m {seconds}s")',
          explain="Adding a bigger unit means the next unit down must now wrap (hours % 24), exactly as minutes wrap at 60."),
        E("challenge", "Pomodoro plan",
          objective="Combine loops and time maths in a new scenario.",
          prompt="""
              Ask how many work sessions (n). Each session is 25 minutes of work followed by a
              5-minute break, except no break after the last session. Print each block as
              `Work <i>: <start> - <end>` / `Break <i>: <start> - <end>` with times in HH:MM
              starting from 00:00.
          """,
          example_in="2", example_out="Work 1: 00:00 - 00:25\nBreak 1: 00:25 - 00:30\nWork 2: 00:30 - 00:55",
          starter="", hints=["Track the current minute in a variable.", "A helper expression for HH:MM: f\"{m // 60:02}:{m % 60:02}\"", "Only print a break if i < n."],
          tests=[T(stdin=["2"], expect=["Work 1: 00:00 - 00:25", "Break 1: 00:25 - 00:30", "Work 2: 00:30 - 00:55"], absent=["Break 2"]),
                 T(stdin=["3"], expect=["Work 3: 01:00 - 01:25"])],
          solution='n = int(input("Sessions: "))\nm = 0\nfor i in range(1, n + 1):\n    start = m\n    m += 25\n    print(f"Work {i}: {start // 60:02}:{start % 60:02} - {m // 60:02}:{m % 60:02}")\n    if i < n:\n        start = m\n        m += 5\n        print(f"Break {i}: {start // 60:02}:{start % 60:02} - {m // 60:02}:{m % 60:02}")',
          explain="A running 'current time' variable advanced by each block, plus the same divide/modulus formatting, models a schedule."),
    ],
)

# ---------------------------------------------------------------- 021
lesson(
    21,
    summary="""
        Collections — single variables that store multiple values: lists [ ] (ordered,
        changeable, duplicates OK), sets { } (unordered, no duplicates, add/remove allowed),
        tuples ( ) (ordered, unchangeable, duplicates OK). Covered: indexing and slicing lists,
        iterating with for, dir() and help(), len(), the in operator, list methods append, remove,
        insert, sort, reverse, clear, index, count; set methods add, remove, pop, clear; tuple
        methods index and count.
    """,
    objectives=[
        "Create lists, sets and tuples and pick the right one",
        "Index, slice and iterate collections",
        "Use the common list methods and len/in",
        "Explain why sets have no indexes and drop duplicates",
    ],
    why="""
        Real data comes in groups: a shopping cart, the letters guessed in a game, coordinates.
        Choosing the right collection gives you the right guarantees (order, uniqueness,
        immutability) for free.
    """,
    concepts=[
        C("List [ ]", "Ordered, changeable, allows duplicates. fruits[0], fruits.append(x), fruits[1] = y."),
        C("Set { }", "Unordered, no duplicates. You can add/remove elements but can't index them."),
        C("Tuple ( )", "Ordered and unchangeable. Good for fixed data (options, coordinates)."),
        C("Element / index", "Each value is an element; positions start at 0. Out-of-range index → IndexError."),
        C("in", "x in collection → True/False membership test."),
        C("Mutating methods return None", "fruits.sort() changes the list in place and returns None."),
    ],
    examples=[
        X("Lists", '''
            fruits = ["apple", "orange", "banana", "coconut"]
            print(fruits[0], fruits[:3], fruits[::-1])
            print(len(fruits), "apple" in fruits)
            fruits.append("pineapple")
            fruits.remove("apple")
            fruits.insert(0, "kiwi")
            fruits.sort()
            print(fruits)
            print(fruits.index("coconut"), fruits.count("banana"))
        ''', "Each method changes the same list object in place."),
        X("Sets drop duplicates", '''
            fruits = {"apple", "orange", "banana", "coconut", "coconut"}
            print(len(fruits))
            fruits.add("pineapple")
            fruits.remove("apple")
            print("apple" in fruits, "pineapple" in fruits)
        ''', "The duplicate coconut is stored once. Printing a set may show any order."),
        X("Tuples are fixed", '''
            fruits = ("apple", "orange", "banana", "coconut", "coconut")
            print(fruits.index("apple"), fruits.count("coconut"))
            for fruit in fruits:
                print(fruit, end=" ")
        ''', "Tuples only have index() and count(); you can't append."),
    ],
    syntax=[S("[a, b]  {a, b}  (a, b)", "list / set / tuple"), S("lst.append(x) lst.insert(i, x) lst.remove(x)", "Add / insert / remove"),
            S("lst.sort() lst.reverse() lst.clear()", "In-place changes"), S("lst.index(x) lst.count(x)", "Position / occurrences"),
            S("s.add(x) s.remove(x)", "Set add/remove"), S("len(c)  x in c", "Size / membership"), S("dir(c)  help(c)", "Explore methods")],
    mistakes=[
        M("Indexing a set.", "Sets are unordered: fruits[0] raises TypeError: 'set' object is not subscriptable."),
        M("Writing fruits = fruits.sort().", "sort() returns None, so fruits becomes None. Just call fruits.sort()."),
        M("Expecting reverse() to sort descending.", "reverse() flips the current order. For Z→A, sort() then reverse() (or sort(reverse=True))."),
        M("list.remove / index of a missing value.", "Both raise ValueError; check with in first."),
        M("Creating an empty set with {}.", "{} is an empty dictionary. Use set()."),
    ],
    accuracy=[
        "The video calls sets 'immutable'. More precisely: a set itself is mutable (you can add/remove), but its ELEMENTS must be immutable/hashable, and you can't change an element in place.",
        "set.pop() removes an arbitrary element (implementation-dependent), not a truly random one.",
        "Tuples are slightly faster and lighter than lists, but the main reason to choose one is meaning: a tuple says 'this group is fixed'.",
    ],
    guided=[G("Add \"grape\" to the list, remove \"banana\", and print how many fruits remain (3).",
              'fruits = ["apple", "banana", "cherry"]\nfruits.___("grape")\nfruits.___("banana")\nprint(___(fruits))',
              'fruits = ["apple", "banana", "cherry"]\nfruits.append("grape")\nfruits.remove("banana")\nprint(len(fruits))', "append, remove, len")],
    check=[
        Q("predict", "What is printed?", "3", 'colors = {"red", "blue", "red", "green", "blue"}\nprint(len(colors))'),
        Q("predict", "What is printed?", "None", 'nums = [3, 1, 2]\nprint(nums.sort())'),
        Q("concept", "Which collection would you use for the fixed options rock/paper/scissors, and why?", "A tuple: the options are fixed and ordered, and a tuple signals they shouldn't change."),
    ],
    takeaways=["list = ordered + changeable; set = unique + unordered; tuple = ordered + fixed.",
               "Index from 0; sets can't be indexed.", "Methods like sort/append change the list and return None.", "len() and in work on every collection."],
    cards=[
        Card("concept", "List vs set vs tuple: which allows duplicates, which is ordered, which is changeable?",
             "List: ordered, changeable, duplicates OK. Set: unordered, unique elements, add/remove OK. Tuple: ordered, unchangeable, duplicates OK."),
        Card("predict", "What is printed?", "['a', 'b', 'c', 'd']", 'x = ["a", "b", "c"]\nx.append("d")\nprint(x)'),
        Card("debug", "Why does this crash?", "Sets are unordered and can't be indexed. Use a list, or loop over the set.", 's = {"a", "b"}\nprint(s[0])'),
        Card("debug", "Why is fruits None afterwards?", "sort() sorts in place and returns None. Call fruits.sort() on its own line.", 'fruits = ["b", "a"]\nfruits = fruits.sort()'),
        Card("predict", "What is printed?", "2", 'print(("a", "b", "a").count("a"))'),
        Card("apply", "You need to store which letters a player has guessed in hangman (no repeats). Which collection?", "A set: fast membership checks with in and automatically no duplicates."),
        Card("syntax", "Create an empty set.", "set()   — {} creates an empty dict."),
    ],
    exercises=[
        E("beginner", "List operations",
          objective="Apply list methods in sequence.",
          prompt="""
              Start with fruits = ["apple", "orange", "banana"]. Append "coconut", insert "kiwi"
              at index 0, remove "orange", then sort. Print the list and then its length.
          """,
          example_in="(no input)", example_out="['apple', 'banana', 'coconut', 'kiwi']\n4",
          starter='fruits = ["apple", "orange", "banana"]\n', hints=["append adds to the end.", "insert(0, x) adds at the start.", "sort() then print(fruits) and print(len(fruits))"],
          tests=[T(expect=["['apple', 'banana', 'coconut', 'kiwi']", "4"], check='fruits == ["apple", "banana", "coconut", "kiwi"]')],
          solution='fruits = ["apple", "orange", "banana"]\nfruits.append("coconut")\nfruits.insert(0, "kiwi")\nfruits.remove("orange")\nfruits.sort()\nprint(fruits)\nprint(len(fruits))',
          explain="Each method modifies the same list in place; sort() orders the final contents alphabetically."),
        E("intermediate", "Unique words",
          objective="Use a set to remove duplicates.",
          prompt="Ask for 5 words (one per input). Print `Unique: <n>` — how many DIFFERENT words were entered (case-sensitive).",
          example_in="cat\ndog\ncat\nbird\ndog", example_out="Unique: 3",
          starter="", hints=["Start with words = set()", "Loop 5 times and words.add(...)", "len(words)"],
          tests=[T(stdin=["cat", "dog", "cat", "bird", "dog"], expect=["Unique: 3"]), T(stdin=["a", "b", "c", "d", "e"], expect=["Unique: 5"]), T(stdin=["x"] * 5, expect=["Unique: 1"])],
          solution='words = set()\nfor i in range(5):\n    words.add(input("Word: "))\nprint(f"Unique: {len(words)}")',
          explain="Adding an element that's already in a set does nothing, so the set's size is the number of distinct words."),
        E("problem", "Membership check",
          objective="Use in with a tuple of allowed values.",
          prompt="""
              Allowed colours are the tuple ("red", "green", "blue"). Ask for a colour; print
              `<colour> is allowed` or `<colour> is not allowed` (case-insensitive: Red is allowed).
          """,
          example_in="Red", example_out="red is allowed",
          starter='colors = ("red", "green", "blue")\n', hints=["Lowercase the input.", "if color in colors:", "Print the lowercased colour in the message."],
          tests=[T(stdin=["Red"], expect=["red is allowed"]), T(stdin=["purple"], expect=["purple is not allowed"]), T(stdin=["BLUE"], expect=["blue is allowed"])],
          solution='colors = ("red", "green", "blue")\ncolor = input("Colour: ").lower()\nif color in colors:\n    print(f"{color} is allowed")\nelse:\n    print(f"{color} is not allowed")',
          explain="`in` scans the tuple for an equal element. Normalising case first lets the user type any capitalisation."),
        E("challenge", "Top three scores",
          objective="Combine sorting and slicing on lists.",
          prompt="""
              Ask how many scores, then read that many integer scores. Print the three highest,
              highest first, as a list (fewer if fewer were entered).
          """,
          example_in="5\n70\n95\n88\n60\n91", example_out="[95, 91, 88]",
          starter="", hints=["Collect into a list with append.", "sort() then reverse() gives highest first.", "A slice [:3] never fails even if the list is shorter."],
          tests=[T(stdin=["5", "70", "95", "88", "60", "91"], expect=["[95, 91, 88]"]), T(stdin=["2", "4", "9"], expect=["[9, 4]"])],
          solution='n = int(input("How many? "))\nscores = []\nfor i in range(n):\n    scores.append(int(input("Score: ")))\nscores.sort()\nscores.reverse()\nprint(scores[:3])',
          explain="Sorting ascending then reversing gives descending order; slicing takes at most three without an IndexError."),
    ],
)

# ---------------------------------------------------------------- 022
lesson(
    22,
    summary="""
        Shopping cart program: two empty lists foods and prices plus total = 0 (lists, not tuples
        or sets, because we append and want order). A while True loop asks for a food; `q` (any
        case, via .lower()) breaks; otherwise append the food and its float price. Then print
        '----- YOUR CART -----', the foods on one line with end=" ", sum the prices with a
        for loop and total += price, and print the total.
    """,
    objectives=[
        "Build lists dynamically with append inside a loop",
        "Stop a while True loop with a sentinel, case-insensitively",
        "Keep two parallel lists in sync",
        "Sum a list with an accumulator loop",
    ],
    why="""
        Most programs collect an unknown number of items and then summarise them. This project is
        the template: collect in a loop, then process the collection.
    """,
    concepts=[
        C("Parallel lists", "foods[i] and prices[i] describe the same item; append to both together to keep them aligned."),
        C("Accumulator", "total = 0 before the loop, total += price inside it."),
        C(".lower() for comparisons", "food.lower() == \"q\" accepts q and Q without changing what you store."),
        C("Why a list here", "We need to add items (tuple can't) and show them in order (set wouldn't keep order)."),
    ],
    examples=[
        X("Shopping cart", '''
            foods = []
            prices = []
            total = 0

            while True:
                food = input("Enter a food to buy (q to quit): ")
                if food.lower() == "q":
                    break
                else:
                    price = float(input(f"Enter the price of a {food}: $"))
                    foods.append(food)
                    prices.append(price)

            print("----- YOUR CART -----")
            for food in foods:
                print(food, end=" ")
            for price in prices:
                total += price
            print()
            print(f"Your total is: ${total}")
        ''', "pizza 5.99, hamburger 3.50, hotdog 1.75 → $11.24", stdin=["pizza", "5.99", "hamburger", "3.50", "hotdog", "1.75", "Q"]),
    ],
    syntax=[S("items = []", "Empty list"), S("items.append(x)", "Add to the end"), S('if text.lower() == "q": break', "Case-insensitive quit"), S("for p in prices: total += p", "Sum a list")],
    mistakes=[
        M("Appending only to one of two parallel lists.", "Append to foods and prices in the same branch so indexes stay aligned."),
        M("Initialising total inside the loop.", "It resets every iteration. Start accumulators before the loop."),
        M("Comparing food == \"q\" only.", "Users type Q too. Compare food.lower() == \"q\"."),
    ],
    accuracy=["Python's built-in sum(prices) adds a list in one call; the manual loop in the video shows what sum() does internally."],
    guided=[G("Sum the list with an accumulator and print 10.", 'nums = [1, 2, 3, 4]\ntotal = ___\nfor n in nums:\n    total ___ n\nprint(total)', 'nums = [1, 2, 3, 4]\ntotal = 0\nfor n in nums:\n    total += n\nprint(total)', "Start at 0, add each element.")],
    check=[
        Q("predict", "What is printed?", "a b c ", 'for x in ["a", "b", "c"]:\n    print(x, end=" ")'),
        Q("concept", "Why use lists rather than tuples for foods and prices?", "We append to them while the program runs; tuples can't be changed."),
    ],
    takeaways=["Collect in a loop with append, process afterwards.", "Accumulators start before the loop.", "Normalise input (lower()) for comparisons."],
    cards=[
        Card("debug", "The total is always just the last price. Why?", "total = 0 is inside the loop, so it resets every time. Move it above the loop.", "for p in prices:\n    total = 0\n    total += p"),
        Card("concept", "The user types Q. Does the loop break?", "Yes — \"Q\".lower() is \"q\".", 'food = "Q"\nif food.lower() == "q":\n    print("break")'),
        Card("concept", "What are parallel lists?", "Two lists where the same index refers to the same thing, e.g. foods[2] and prices[2]."),
        Card("apply", "How could you print each food with its price on its own line?", "for i in range(len(foods)): print(foods[i], prices[i])  — (zip() comes in lesson 65)."),
    ],
    exercises=[
        E("beginner", "Cart builder",
          objective="Collect items until q and summarise.",
          prompt="""
              Repeatedly ask for a food (q/Q to quit) and its price. Then print the foods on one
              line separated by spaces, and `Total: $<total:.2f>`.
          """,
          example_in="pizza\n5.99\nhotdog\n1.75\nq", example_out="pizza hotdog \nTotal: $7.74",
          starter="foods = []\nprices = []\ntotal = 0\n", hints=["while True: ... break when q", "Append to both lists.", "Sum the prices after the loop."],
          tests=[T(stdin=["pizza", "5.99", "hotdog", "1.75", "q"], expect=["pizza hotdog", "Total: $7.74"]), T(stdin=["Q"], expect=["Total: $0.00"])],
          solution='foods = []\nprices = []\ntotal = 0\nwhile True:\n    food = input("Food (q to quit): ")\n    if food.lower() == "q":\n        break\n    price = float(input("Price: $"))\n    foods.append(food)\n    prices.append(price)\nfor food in foods:\n    print(food, end=" ")\nprint()\nfor price in prices:\n    total += price\nprint(f"Total: ${total:.2f}")',
          explain="The loop only collects; the summary happens after it. :.2f displays money properly even for an empty cart."),
        E("intermediate", "Itemised receipt",
          objective="Walk two parallel lists together by index.",
          prompt="Same input as before, but print each item as `<food>: $<price:.2f>` on its own line, then `Total: $<total:.2f>`.",
          example_in="pizza\n5.99\nsoda\n2\nq", example_out="pizza: $5.99\nsoda: $2.00\nTotal: $7.99",
          starter="", hints=["for i in range(len(foods)):", "foods[i] and prices[i] belong together.", "Add to total in the same loop."],
          tests=[T(stdin=["pizza", "5.99", "soda", "2", "q"], expect=["pizza: $5.99", "soda: $2.00", "Total: $7.99"])],
          solution='foods = []\nprices = []\nwhile True:\n    food = input("Food (q to quit): ")\n    if food.lower() == "q":\n        break\n    foods.append(food)\n    prices.append(float(input("Price: $")))\ntotal = 0\nfor i in range(len(foods)):\n    print(f"{foods[i]}: ${prices[i]:.2f}")\n    total += prices[i]\nprint(f"Total: ${total:.2f}")',
          explain="Looping over indexes lets you read the matching element from each list at the same time."),
        E("problem", "Most expensive item",
          objective="Search a list for the maximum and its position.",
          prompt="Collect foods and prices as before. Print `Most expensive: <food> ($<price:.2f>)`, or `Cart is empty` if nothing was entered.",
          example_in="pizza\n5.99\nsteak\n19.5\nsoda\n2\nq", example_out="Most expensive: steak ($19.50)",
          starter="", hints=["Handle the empty case first.", "Keep the index of the biggest price seen so far.", "if prices[i] > prices[best]: best = i"],
          tests=[T(stdin=["pizza", "5.99", "steak", "19.5", "soda", "2", "q"], expect=["Most expensive: steak ($19.50)"]), T(stdin=["q"], expect=["Cart is empty"])],
          solution='foods = []\nprices = []\nwhile True:\n    food = input("Food (q to quit): ")\n    if food.lower() == "q":\n        break\n    foods.append(food)\n    prices.append(float(input("Price: $")))\nif len(foods) == 0:\n    print("Cart is empty")\nelse:\n    best = 0\n    for i in range(len(prices)):\n        if prices[i] > prices[best]:\n            best = i\n    print(f"Most expensive: {foods[best]} (${prices[best]:.2f})")',
          explain="Tracking the INDEX of the best element (not just its value) lets you look up the matching food in the parallel list."),
        E("challenge", "Budget cart",
          objective="Enforce a rule while collecting.",
          prompt="""
              Ask for a budget first. Then collect foods/prices until q. If adding an item would
              exceed the budget, print `Over budget, skipped <food>` and don't add it.
              At the end print `Total: $<total:.2f>` and `Left: $<budget - total:.2f>`.
          """,
          example_in="10\npizza\n6\nsteak\n20\nsoda\n2\nq", example_out="Over budget, skipped steak\nTotal: $8.00\nLeft: $2.00",
          starter="", hints=["Keep a running total inside the loop this time.", "Check total + price > budget BEFORE appending.", "Only update total when the item is accepted."],
          tests=[T(stdin=["10", "pizza", "6", "steak", "20", "soda", "2", "q"], expect=["Over budget, skipped steak", "Total: $8.00", "Left: $2.00"]),
                 T(stdin=["5", "gum", "5", "q"], expect=["Total: $5.00", "Left: $0.00"], absent=["skipped"])],
          solution='budget = float(input("Budget: $"))\nfoods = []\ntotal = 0\nwhile True:\n    food = input("Food (q to quit): ")\n    if food.lower() == "q":\n        break\n    price = float(input("Price: $"))\n    if total + price > budget:\n        print(f"Over budget, skipped {food}")\n    else:\n        foods.append(food)\n        total += price\nprint(f"Total: ${total:.2f}")\nprint(f"Left: ${budget - total:.2f}")',
          explain="Checking a rule before mutating state (appending/adding) is a general pattern: validate, then commit. Spending exactly the budget is allowed (> not >=)."),
    ],
)

# ---------------------------------------------------------------- 023
lesson(
    23,
    summary="""
        2D collections: a list made of lists, like a grid or spreadsheet. groceries =
        [fruits, vegetables, meats]; groceries[0] returns a whole row and groceries[0][0] one
        element (row, column); out-of-range columns raise IndexError; inner lists needn't be
        named; nested for loops print the grid; 2D tuples / lists of tuples / tuples of sets are
        possible; exercise: a phone num_pad as a 2D tuple printed with nested loops.
    """,
    objectives=[
        "Create and index a 2D list with [row][col]",
        "Iterate a 2D collection with nested loops",
        "Choose list vs tuple for the inner/outer collections",
    ],
    why="""
        Tables, boards (tic-tac-toe, chess), images (rows of pixels) and matrices are all 2D.
        The same [row][col] idea extends to the matrices behind machine learning later.
    """,
    concepts=[
        C("2D list", "A list whose elements are lists: grid = [[1, 2], [3, 4]]."),
        C("grid[r]", "One index returns the whole row (an inner list)."),
        C("grid[r][c]", "Two indexes return one element: row r, column c."),
        C("Nested iteration", "for row in grid: for item in row: … visits every element."),
    ],
    examples=[
        X("Groceries grid", '''
            groceries = [["apple", "orange", "banana", "coconut"],
                         ["celery", "carrots", "potatoes"],
                         ["chicken", "fish", "turkey"]]
            print(groceries[0])
            print(groceries[0][0], groceries[1][2], groceries[2][1])
            for collection in groceries:
                for food in collection:
                    print(food, end=" ")
                print()
        ''', "Rows can have different lengths in Python."),
        X("Number pad", '''
            num_pad = ((1, 2, 3),
                       (4, 5, 6),
                       (7, 8, 9),
                       ("*", 0, "#"))
            for row in num_pad:
                for num in row:
                    print(num, end=" ")
                print()
        ''', "A tuple of tuples: fixed, ordered — perfect for a keypad layout."),
    ],
    syntax=[S("grid[r][c]", "Element at row r, column c"), S("grid[r]", "Entire row r"), S("for row in grid:\\n    for x in row:", "Every element"), S("len(grid), len(grid[0])", "Rows, columns")],
    mistakes=[
        M("Swapping the indexes.", "It's grid[row][col]: first pick the row, then the column within it."),
        M("Assuming all rows have the same length.", "Python allows ragged rows; groceries[1][3] raises IndexError."),
        M("Building a grid with [[0] * 3] * 3.", "That repeats the SAME inner list 3 times — changing one row changes all. Use a loop to create separate rows."),
    ],
    guided=[G("Print the centre value of the 3×3 grid (5).", 'grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nprint(grid[___][___])', 'grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nprint(grid[1][1])', "Middle row index, middle column index.")],
    check=[
        Q("predict", "What is printed?", "[4, 5, 6] 6 7", 'g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nprint(g[1], g[1][2], g[2][0])'),
        Q("concept", "Why might num_pad be a tuple of tuples rather than a list of lists?", "The layout never changes; tuples express that and prevent accidental edits."),
    ],
    takeaways=["2D = collection of collections.", "grid[r] is a row; grid[r][c] is an element.", "Nested loops traverse rows then columns."],
    cards=[
        Card("predict", "What is printed?", "fish", 'g = [["apple", "kiwi"], ["cod", "fish"]]\nprint(g[1][1])'),
        Card("predict", "What is printed?", "['c', 'd']", 'g = [["a", "b"], ["c", "d"]]\nprint(g[1])'),
        Card("debug", "Why IndexError?", "Row 1 only has 3 elements (indexes 0–2).", 'g = [["a", "b", "c", "d"], ["e", "f", "g"]]\nprint(g[1][3])'),
        Card("syntax", "Number of rows and columns of a rectangular grid?", "len(grid) rows, len(grid[0]) columns"),
        Card("apply", "How would you store a tic-tac-toe board?", "A 3×3 list of lists (changeable, ordered), e.g. [[\" \"]*3 for _ in range(3)] — separate row lists."),
    ],
    exercises=[
        E("beginner", "Grid lookup",
          objective="Index a 2D tuple with user-supplied coordinates.",
          prompt="""
              Use num_pad = ((1, 2, 3), (4, 5, 6), (7, 8, 9), ("*", 0, "#")).
              Ask for a row and a column (0-based) and print the key at that position.
          """,
          example_in="3\n2", example_out="#",
          starter='num_pad = ((1, 2, 3), (4, 5, 6), (7, 8, 9), ("*", 0, "#"))\n', hints=["Convert both inputs to int.", "num_pad[row][col]", "Row 3 is the bottom row."],
          tests=[T(stdin=["3", "2"], expect=["#"]), T(stdin=["1", "1"], expect=["5"]), T(stdin=["0", "0"], expect=["1"])],
          solution='num_pad = ((1, 2, 3), (4, 5, 6), (7, 8, 9), ("*", 0, "#"))\nrow = int(input("Row: "))\ncol = int(input("Column: "))\nprint(num_pad[row][col])',
          explain="The first index selects the inner tuple (row), the second selects within it (column)."),
        E("intermediate", "Row and column sums",
          objective="Traverse a 2D list two different ways.",
          prompt="""
              Given grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]], print the sum of each row on one
              line, then the sum of each column on the next line (numbers separated by spaces).
          """,
          example_in="(no input)", example_out="6 15 24 \n12 15 18 ",
          starter="grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\n", hints=["Row sums: for row in grid: add its elements.", "Column sums: loop over column index c, then over every row r: grid[r][c].", "Print with end=\" \" and a print() between the two lines."],
          tests=[T(expect=["6 15 24", "12 15 18"])],
          solution='grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nfor row in grid:\n    total = 0\n    for x in row:\n        total += x\n    print(total, end=" ")\nprint()\nfor c in range(len(grid[0])):\n    total = 0\n    for r in range(len(grid)):\n        total += grid[r][c]\n    print(total, end=" ")\nprint()',
          explain="Swapping which loop is outer changes the traversal order: rows first gives row sums, columns first gives column sums."),
        E("problem", "Seat finder",
          objective="Search a 2D grid and report coordinates.",
          prompt="""
              seats = [["X", "X", " "], ["X", " ", "X"], ["X", "X", "X"]] where "X" is taken.
              Print the row and column of the FIRST free seat (scan row by row) as `Row 0, Seat 2`,
              or `Sold out` if every seat is taken. Test it by editing seats too.
          """,
          example_in="(no input)", example_out="Row 0, Seat 2",
          starter='seats = [["X", "X", " "], ["X", " ", "X"], ["X", "X", "X"]]\n', hints=["Nested loops with indexes.", "When you find \" \", remember the position and stop.", "A flag variable tells you after the loops whether anything was found."],
          tests=[T(expect=["Row 0, Seat 2"], absent=["Row 1"])],
          solution='seats = [["X", "X", " "], ["X", " ", "X"], ["X", "X", "X"]]\nfound = False\nfor r in range(len(seats)):\n    for c in range(len(seats[r])):\n        if seats[r][c] == " " and not found:\n            print(f"Row {r}, Seat {c}")\n            found = True\nif not found:\n    print("Sold out")',
          explain="break only exits the inner loop, so a flag (found) is a simple way to stop reporting after the first match."),
        E("challenge", "Transpose",
          objective="Build a new 2D list from an existing one.",
          prompt="""
              Ask for rows and columns, then read rows × columns integers row by row into a 2D list.
              Print the TRANSPOSED grid (rows become columns), each row as a Python list.
          """,
          example_in="2\n3\n1\n2\n3\n4\n5\n6", example_out="[1, 4]\n[2, 5]\n[3, 6]",
          starter="", hints=["Read into grid with an inner list per row.", "The transposed grid has `columns` rows.", "new_row = [grid[r][c] for each r] — build it with a loop and append."],
          tests=[T(stdin=["2", "3", "1", "2", "3", "4", "5", "6"], expect=["[1, 4]\n[2, 5]\n[3, 6]"]), T(stdin=["1", "1", "7"], expect=["[7]"])],
          solution='rows = int(input("Rows: "))\ncols = int(input("Columns: "))\ngrid = []\nfor r in range(rows):\n    row = []\n    for c in range(cols):\n        row.append(int(input("Value: ")))\n    grid.append(row)\nfor c in range(cols):\n    new_row = []\n    for r in range(rows):\n        new_row.append(grid[r][c])\n    print(new_row)',
          explain="Element (r, c) of the original becomes (c, r) of the transpose. Transposing matrices is a core operation in linear algebra (Phase 5)."),
    ],
)

# ---------------------------------------------------------------- 024
lesson(
    24,
    summary="""
        Quiz game: a tuple of 5 questions, a 2D tuple of options (4 per question), a tuple of
        answers, a list of guesses (we append), score and question_num. Loop over questions,
        print options[question_num], read the guess with .upper(), compare with
        answers[question_num], increment the score, then print the answers vs guesses and
        score = int(score / len(questions) * 100).
    """,
    objectives=[
        "Keep several collections aligned with one index counter",
        "Pick tuples for fixed data and a list for data that grows",
        "Compute a percentage score",
    ],
    why="""
        Quizzes model a very common data shape: records split across collections that share an
        index. It's also a natural flashcard tool — the core idea behind this whole platform.
    """,
    concepts=[
        C("Index counter", "question_num moves through questions, options and answers in lockstep."),
        C("2D tuple of options", "options[question_num] is the tuple of choices for the current question."),
        C("Percentage", "int(score / len(questions) * 100)."),
    ],
    examples=[
        X("Mini quiz", '''
            questions = ("How many elements are in the periodic table?: ",
                         "Which planet in the solar system is the hottest?: ")
            options = (("A. 116", "B. 117", "C. 118", "D. 119"),
                       ("A. Mercury", "B. Venus", "C. Earth", "D. Mars"))
            answers = ("C", "B")
            guesses = []
            score = 0
            question_num = 0

            for question in questions:
                print("----------------------")
                print(question)
                for option in options[question_num]:
                    print(option)
                guess = input("Enter (A, B, C, D): ").upper()
                guesses.append(guess)
                if guess == answers[question_num]:
                    score += 1
                    print("CORRECT!")
                else:
                    print("INCORRECT!")
                    print(f"{answers[question_num]} is the correct answer")
                question_num += 1

            score = int(score / len(questions) * 100)
            print(f"Your score is: {score}%")
        ''', "Venus is hottest (thick CO₂ atmosphere), not Mercury.", stdin=["c", "a"]),
    ],
    syntax=[S("for q in questions: ... i += 1", "Walk collections in lockstep"), S("options[i]", "The options row for question i"), S("int(score / n * 100)", "Percentage")],
    mistakes=[
        M("Forgetting to increment question_num.", "Every question then shows the first question's options and answer."),
        M("Not normalising the guess.", "'c' != 'C'. Use .upper()."),
        M("Computing int(score / len(questions)) * 100.", "int() of a fraction is 0 — multiply BEFORE truncating."),
    ],
    guided=[G("Compute the percentage for 3 correct out of 5 (60).", 'score = 3\ntotal = 5\nprint(int(score ___ total ___ 100))', 'score = 3\ntotal = 5\nprint(int(score / total * 100))', "Divide, multiply by 100, then truncate.")],
    check=[
        Q("predict", "What is printed?", "0", "print(int(3 / 5) * 100)"),
        Q("predict", "What is printed?", "60", "print(int(3 / 5 * 100))"),
        Q("concept", "Why is guesses a list while answers is a tuple?", "guesses grows during play (append); answers is fixed data."),
    ],
    takeaways=["One counter can index several parallel collections.", "Fixed data → tuples; growing data → list.", "Order of operations matters for percentages."],
    cards=[
        Card("predict", "What is printed?", "0", "print(int(2 / 3) * 100)"),
        Card("debug", "Every question shows the same options. Why?", "question_num is never incremented, so options[question_num] is always options[0]."),
        Card("concept", "What does options[question_num] return when options is a 2D tuple?", "The whole inner tuple of choices for that question."),
        Card("apply", "How could you shuffle the order of questions but keep answers matched?", "Shuffle a list of indexes (random.shuffle, lesson 27) and use the same index into questions, options and answers."),
    ],
    exercises=[
        E("beginner", "Two-question quiz",
          objective="Rebuild the quiz loop.",
          prompt="""
              Use questions ("2 + 2 = ?", "Capital of France?"), options
              (("A. 3", "B. 4"), ("A. Paris", "B. Rome")) and answers ("B", "A").
              For each question print it and its options, read a guess (case-insensitive),
              print `CORRECT!` or `INCORRECT!`. Finally print `Score: <percent>%`.
          """,
          example_in="b\nb", example_out="CORRECT!\nINCORRECT!\nScore: 50%",
          starter='questions = ("2 + 2 = ?", "Capital of France?")\noptions = (("A. 3", "B. 4"), ("A. Paris", "B. Rome"))\nanswers = ("B", "A")\n',
          hints=["question_num = 0 before the loop, += 1 at the end of each iteration.", "guess = input(...).upper()", "int(score / len(questions) * 100)"],
          tests=[T(stdin=["b", "b"], expect=["CORRECT!", "INCORRECT!", "Score: 50%"]), T(stdin=["B", "a"], expect=["CORRECT!", "CORRECT!", "Score: 100%"])],
          solution='questions = ("2 + 2 = ?", "Capital of France?")\noptions = (("A. 3", "B. 4"), ("A. Paris", "B. Rome"))\nanswers = ("B", "A")\nscore = 0\nquestion_num = 0\nfor question in questions:\n    print(question)\n    for option in options[question_num]:\n        print(option)\n    guess = input("Answer: ").upper()\n    if guess == answers[question_num]:\n        score += 1\n        print("CORRECT!")\n    else:\n        print("INCORRECT!")\n    question_num += 1\nprint(f"Score: {int(score / len(questions) * 100)}%")',
          explain="question_num keeps the three tuples aligned; uppercasing makes the comparison case-insensitive."),
        E("intermediate", "Answer review",
          objective="Store guesses and print a comparison afterwards.",
          prompt="""
              Same quiz, but don't print CORRECT/INCORRECT during play. Afterwards print
              `answers: B A` and `guesses: <g1> <g2>` (uppercase), then the score line.
          """,
          example_in="a\na", example_out="answers: B A \nguesses: A A \nScore: 50%",
          starter='questions = ("2 + 2 = ?", "Capital of France?")\noptions = (("A. 3", "B. 4"), ("A. Paris", "B. Rome"))\nanswers = ("B", "A")\n',
          hints=["guesses = [] and append each guess.", 'print("answers: ", end="") then each answer with end=" "', "Count the score while playing or afterwards."],
          tests=[T(stdin=["a", "a"], expect=["answers: B A", "guesses: A A", "Score: 50%"])],
          solution='questions = ("2 + 2 = ?", "Capital of France?")\noptions = (("A. 3", "B. 4"), ("A. Paris", "B. Rome"))\nanswers = ("B", "A")\nguesses = []\nscore = 0\nfor i in range(len(questions)):\n    print(questions[i])\n    for option in options[i]:\n        print(option)\n    guess = input("Answer: ").upper()\n    guesses.append(guess)\n    if guess == answers[i]:\n        score += 1\nprint("answers: ", end="")\nfor a in answers:\n    print(a, end=" ")\nprint()\nprint("guesses: ", end="")\nfor g in guesses:\n    print(g, end=" ")\nprint()\nprint(f"Score: {int(score / len(questions) * 100)}%")',
          explain="Storing guesses in a list lets you review them after the game — the list grows, so it can't be a tuple."),
        E("problem", "Reject invalid answers",
          objective="Add an input-validation loop inside the quiz loop.",
          prompt="""
              Same two-question quiz with CORRECT!/INCORRECT!. If the guess isn't A or B,
              print `Please enter A or B` and ask again for the SAME question.
          """,
          example_in="x\nb\nc\na", example_out="Please enter A or B\nCORRECT!\nPlease enter A or B\nCORRECT!\nScore: 100%",
          starter='questions = ("2 + 2 = ?", "Capital of France?")\noptions = (("A. 3", "B. 4"), ("A. Paris", "B. Rome"))\nanswers = ("B", "A")\n',
          hints=["A while loop inside the for loop.", 'while guess not in ("A", "B"):', "Ask once before the while, again inside it."],
          tests=[T(stdin=["x", "b", "c", "a"], expect=["Please enter A or B", "CORRECT!", "Please enter A or B", "CORRECT!", "Score: 100%"])],
          solution='questions = ("2 + 2 = ?", "Capital of France?")\noptions = (("A. 3", "B. 4"), ("A. Paris", "B. Rome"))\nanswers = ("B", "A")\nscore = 0\nfor i in range(len(questions)):\n    print(questions[i])\n    for option in options[i]:\n        print(option)\n    guess = input("Answer: ").upper()\n    while guess not in ("A", "B"):\n        print("Please enter A or B")\n        guess = input("Answer: ").upper()\n    if guess == answers[i]:\n        score += 1\n        print("CORRECT!")\n    else:\n        print("INCORRECT!")\nprint(f"Score: {int(score / len(questions) * 100)}%")',
          explain="The validation loop sits inside the question loop, so an invalid answer doesn't advance to the next question."),
        E("challenge", "Weighted quiz",
          objective="Extend the data model with a new parallel collection.",
          prompt="""
              Add points = (1, 3): question 2 is worth 3 points. Print `Points: <earned>/<possible>`
              and `Score: <int(earned / possible * 100)>%` after the quiz (print CORRECT!/INCORRECT! as you go).
          """,
          example_in="a\na", example_out="INCORRECT!\nCORRECT!\nPoints: 3/4\nScore: 75%",
          starter='questions = ("2 + 2 = ?", "Capital of France?")\noptions = (("A. 3", "B. 4"), ("A. Paris", "B. Rome"))\nanswers = ("B", "A")\npoints = (1, 3)\n',
          hints=["Possible points = sum of the points tuple (loop or sum()).", "Earned increases by points[i] when correct.", "Use the same index i for all four tuples."],
          tests=[T(stdin=["a", "a"], expect=["INCORRECT!", "CORRECT!", "Points: 3/4", "Score: 75%"]), T(stdin=["b", "b"], expect=["Points: 1/4", "Score: 25%"])],
          solution='questions = ("2 + 2 = ?", "Capital of France?")\noptions = (("A. 3", "B. 4"), ("A. Paris", "B. Rome"))\nanswers = ("B", "A")\npoints = (1, 3)\nearned = 0\npossible = 0\nfor i in range(len(questions)):\n    print(questions[i])\n    for option in options[i]:\n        print(option)\n    possible += points[i]\n    guess = input("Answer: ").upper()\n    if guess == answers[i]:\n        earned += points[i]\n        print("CORRECT!")\n    else:\n        print("INCORRECT!")\nprint(f"Points: {earned}/{possible}")\nprint(f"Score: {int(earned / possible * 100)}%")',
          explain="Adding a feature meant adding one more aligned collection. (Later, dictionaries or classes keep a question's data together so nothing can fall out of sync.)"),
    ],
)

# ---------------------------------------------------------------- 025
lesson(
    25,
    summary="""
        Dictionaries: collections of key:value pairs, ordered and changeable with no duplicate
        keys. Using capitals = {"USA": "Washington D.C.", ...}: dir()/help(), .get() (returns
        None when a key is missing, so it works in an if), .update() to add or change a pair,
        .pop(key), .popitem() (last inserted), .clear(), .keys(), .values(), and .items() to loop
        over key, value pairs.
    """,
    objectives=[
        "Create a dictionary and look values up by key",
        "Use get() safely for keys that might not exist",
        "Add, change and remove pairs (update, pop, popitem, clear)",
        "Iterate over keys(), values() and items()",
    ],
    why="""
        Many things are naturally 'lookups': a word and its definition, a product and its price, a
        username and a password hash. Dictionaries find a value by its key directly instead of
        searching a list.
    """,
    concepts=[
        C("key: value", "Each entry maps a unique key to a value: {\"USA\": \"Washington D.C.\"}."),
        C("d[key] vs d.get(key)", "d[key] raises KeyError if missing; d.get(key) returns None (or a default: d.get(key, 0))."),
        C("update()", "Adds new pairs or overwrites values of existing keys."),
        C("pop / popitem / clear", "Remove a given key / remove the last inserted pair / remove everything."),
        C("keys / values / items", "Views of the keys, the values, and (key, value) pairs — all iterable."),
    ],
    examples=[
        X("Capitals", '''
            capitals = {"USA": "Washington D.C.",
                        "India": "New Delhi",
                        "China": "Beijing",
                        "Russia": "Moscow"}
            print(capitals.get("India"))
            print(capitals.get("Japan"))
            if capitals.get("Russia"):
                print("That capital exists")
            capitals.update({"Germany": "Berlin"})
            capitals.update({"USA": "Detroit"})
            capitals.pop("China")
            for key, value in capitals.items():
                print(f"{key}: {value}")
        ''', "get('Japan') prints None instead of crashing."),
        X("Keys and values", '''
            capitals = {"USA": "Washington D.C.", "India": "New Delhi"}
            for key in capitals.keys():
                print(key)
            for value in capitals.values():
                print(value)
        ''', "Looping over a dict directly (for key in capitals) also gives keys."),
    ],
    syntax=[S('d = {"k": v}', "Create"), S("d[key] / d.get(key, default)", "Look up"), S("d[key] = v  /  d.update({k: v})", "Add or change"),
            S("d.pop(key)  d.popitem()  d.clear()", "Remove"), S("for k, v in d.items():", "Loop over pairs"), S("key in d", "Does the key exist?")],
    mistakes=[
        M("Using d[key] for a key that may be missing.", "KeyError. Use d.get(key) or check `key in d` first."),
        M("Expecting duplicate keys to coexist.", "Assigning an existing key replaces its value."),
        M("Looping `for k, v in d:`.", "Iterating a dict yields keys only. Use d.items() for pairs."),
        M("Relying on `if d.get(key):` when a value could be 0 or \"\".", "Those are falsy. Use `if key in d:` or `if d.get(key) is not None:`."),
    ],
    accuracy=["'No duplicates' applies to KEYS. Different keys can have the same value.", "Dicts keep insertion order (guaranteed since Python 3.7), which is why popitem() removes the last inserted pair."],
    guided=[G("Add a price for \"tea\" (1.5), then print every item and price.", 'menu = {"coffee": 2.5}\nmenu[___] = ___\nfor item, price in menu.___():\n    print(item, price)',
              'menu = {"coffee": 2.5}\nmenu["tea"] = 1.5\nfor item, price in menu.items():\n    print(item, price)', "Assigning to a new key adds it; items() yields pairs.")],
    check=[
        Q("predict", "What is printed?", "None 0", 'd = {"a": 1}\nprint(d.get("b"), d.get("b", 0))'),
        Q("predict", "What is printed?", "{'a': 3}", 'd = {"a": 1}\nd["a"] = 3\nprint(d)'),
        Q("concept", "Why is a dictionary better than two parallel lists for product prices?", "The key and value stay together, lookups by name are direct (no index searching), and nothing can get out of sync."),
    ],
    takeaways=["Dicts map unique keys to values.", "get() is the safe lookup; in checks for a key.", "update/pop/popitem/clear modify; keys/values/items iterate."],
    cards=[
        Card("predict", "What is printed?", "None", 'capitals = {"USA": "Washington D.C."}\nprint(capitals.get("Japan"))'),
        Card("debug", "Why KeyError, and two ways to fix it?", "\"Japan\" isn't a key. Use capitals.get(\"Japan\") or check `\"Japan\" in capitals` first.", 'capitals = {"USA": "Washington D.C."}\nprint(capitals["Japan"])'),
        Card("syntax", "Loop over keys and values of d together.", "for key, value in d.items():"),
        Card("predict", "What is printed?", "2", 'd = {"x": 1, "y": 1}\nprint(len(d))'),
        Card("concept", "What does update() do with a key that already exists?", "Overwrites its value."),
        Card("apply", "Count how many times each word appears in a list of words.", "counts = {} ; for w in words: counts[w] = counts.get(w, 0) + 1"),
        Card("explain", "Why can `if d.get(k):` give the wrong answer?", "If the stored value is falsy (0, \"\", False), the condition is False even though the key exists."),
    ],
    exercises=[
        E("beginner", "Capital lookup",
          objective="Look up values safely with get().",
          prompt="""
              capitals = {"USA": "Washington D.C.", "India": "New Delhi", "China": "Beijing", "Russia": "Moscow"}.
              Ask for a country and print `The capital is <capital>` or `Unknown country`.
          """,
          example_in="India", example_out="The capital is New Delhi",
          starter='capitals = {"USA": "Washington D.C.", "India": "New Delhi", "China": "Beijing", "Russia": "Moscow"}\n',
          hints=["capitals.get(country)", "get returns None when missing.", "if capital is None: ..."],
          tests=[T(stdin=["India"], expect=["The capital is New Delhi"]), T(stdin=["Japan"], expect=["Unknown country"])],
          solution='capitals = {"USA": "Washington D.C.", "India": "New Delhi", "China": "Beijing", "Russia": "Moscow"}\ncountry = input("Country: ")\ncapital = capitals.get(country)\nif capital is None:\n    print("Unknown country")\nelse:\n    print(f"The capital is {capital}")',
          explain="get() never raises for a missing key, so the program handles unknown countries gracefully."),
        E("intermediate", "Phone book",
          objective="Add and update entries from user input.",
          prompt="""
              Start with an empty dict. Repeatedly ask for a name (q to quit) and a number; store
              it (a repeated name overwrites). Then print every entry as `<name>: <number>` in
              insertion order, and `<n> contacts`.
          """,
          example_in="Ann\n111\nBob\n222\nAnn\n333\nq", example_out="Ann: 333\nBob: 222\n2 contacts",
          starter="book = {}\n", hints=["book[name] = number adds or overwrites.", "for name, number in book.items():", "len(book)"],
          tests=[T(stdin=["Ann", "111", "Bob", "222", "Ann", "333", "q"], expect=["Ann: 333", "Bob: 222", "2 contacts"], absent=["111"])],
          solution='book = {}\nwhile True:\n    name = input("Name (q to quit): ")\n    if name == "q":\n        break\n    book[name] = input("Number: ")\nfor name, number in book.items():\n    print(f"{name}: {number}")\nprint(f"{len(book)} contacts")',
          explain="Keys are unique, so storing Ann again replaces her number rather than adding a second entry."),
        E("problem", "Word counter",
          objective="Use a dict as a counter.",
          prompt="""
              Ask for a sentence. Count how many times each (lowercase) word appears and print
              `<word>: <count>` for each word in order of first appearance.
              Words are separated by single spaces — use sentence.split() to get a list of words.
          """,
          example_in="the cat and the hat", example_out="the: 2\ncat: 1\nand: 1\nhat: 1",
          starter="", hints=["words = sentence.lower().split()", "counts[word] = counts.get(word, 0) + 1", "Loop over counts.items() to print."],
          tests=[T(stdin=["the cat and the hat"], expect=["the: 2", "cat: 1", "and: 1", "hat: 1"]), T(stdin=["Go go GO"], expect=["go: 3"])],
          solution='sentence = input("Sentence: ")\ncounts = {}\nfor word in sentence.lower().split():\n    counts[word] = counts.get(word, 0) + 1\nfor word, count in counts.items():\n    print(f"{word}: {count}")',
          explain="get(word, 0) supplies 0 for unseen words, so one line handles both the first and later occurrences. Counting with dicts is everywhere — from word frequencies to tokenizers in NLP."),
        E("challenge", "Invert a dictionary",
          objective="Build a new dict with keys and values swapped, handling collisions.",
          prompt="""
              grades = {"Ann": "A", "Bob": "B", "Cid": "A", "Dee": "C", "Eve": "B"}.
              Build a dict mapping each grade to a LIST of students, then print
              `<grade>: <names joined by ', '>` in order of first appearance.
          """,
          example_in="(no input)", example_out="A: Ann, Cid\nB: Bob, Eve\nC: Dee",
          starter='grades = {"Ann": "A", "Bob": "B", "Cid": "A", "Dee": "C", "Eve": "B"}\n',
          hints=["The new values are lists because several students share a grade.", "if grade not in by_grade: by_grade[grade] = []", '", ".join(names) turns a list into one string.'],
          tests=[T(expect=["A: Ann, Cid", "B: Bob, Eve", "C: Dee"])],
          solution='grades = {"Ann": "A", "Bob": "B", "Cid": "A", "Dee": "C", "Eve": "B"}\nby_grade = {}\nfor name, grade in grades.items():\n    if grade not in by_grade:\n        by_grade[grade] = []\n    by_grade[grade].append(name)\nfor grade, names in by_grade.items():\n    print(f"{grade}: {\', \'.join(names)}")',
          explain="Because values aren't unique, inverting needs a value that can hold several keys — a list. This 'group by' pattern appears constantly in data processing."),
    ],
)

# ---------------------------------------------------------------- 026
lesson(
    26,
    summary="""
        Concession stand: a menu dictionary (item → price), an empty cart list and a total.
        Print the menu with `for key, value in menu.items()` using f"{key:10}: ${value:.2f}",
        loop with while True asking for an item (q quits, .lower()), append only items where
        `menu.get(food) is not None`, then print the cart and add up
        `total += menu.get(food)`, displaying `Total is: ${total:.2f}`.
    """,
    objectives=[
        "Use a dictionary as a price lookup table",
        "Validate input against dictionary keys",
        "Format a menu with width and precision specifiers",
        "Compute a total by looking up each cart item",
    ],
    why="""
        Combining a dict (catalogue) with a list (orders) is the skeleton of every shop, inventory
        and point-of-sale system.
    """,
    concepts=[
        C("Lookup table", "menu[\"pizza\"] (or menu.get(\"pizza\")) gives the price directly."),
        C("Validation with get", "menu.get(food) is not None → the item exists on the menu."),
        C("Formatted menu", "f\"{key:10}: ${value:.2f}\" aligns names in 10 characters and shows money with 2 decimals."),
    ],
    examples=[
        X("Concession stand", '''
            menu = {"pizza": 3.00, "nachos": 4.50, "popcorn": 6.00, "fries": 2.50,
                    "chips": 1.00, "pretzel": 3.50, "soda": 3.00, "lemonade": 4.25}
            cart = []
            total = 0

            print("--------- MENU ---------")
            for key, value in menu.items():
                print(f"{key:10}: ${value:.2f}")
            print("------------------------")

            while True:
                food = input("Select an item (q to quit): ").lower()
                if food == "q":
                    break
                elif menu.get(food) is not None:
                    cart.append(food)

            print("------ YOUR ORDER ------")
            for food in cart:
                total += menu.get(food)
                print(food, end=" ")
            print()
            print(f"Total is: ${total:.2f}")
        ''', "potato isn't on the menu, so it never enters the cart.", stdin=["popcorn", "pretzel", "soda", "potato", "q"]),
    ],
    syntax=[S("for k, v in menu.items():", "Print a menu"), S('f"{k:10}: ${v:.2f}"', "Aligned price line"), S("menu.get(x) is not None", "Is x on the menu?")],
    mistakes=[
        M("Appending invalid items and crashing later.", "total += menu.get('potato') is total += None → TypeError. Validate before appending."),
        M("Forgetting .lower() on input.", "\"Pizza\" isn't a key; keys are lowercase."),
        M("Using `if menu.get(food):` with free items.", "A price of 0 is falsy. `is not None` (or `food in menu`) is safer."),
    ],
    guided=[G("Only add the item to cart if it's on the menu.", 'menu = {"soda": 3.0}\ncart = []\nfood = "soda"\nif ___ in menu:\n    cart.___(food)\nprint(cart)', 'menu = {"soda": 3.0}\ncart = []\nfood = "soda"\nif food in menu:\n    cart.append(food)\nprint(cart)', "`in` on a dict checks keys.")],
    check=[
        Q("predict", "What is printed?", "pizza    : $3.00", 'print(f"{\'pizza\':9}: ${3:.2f}")'),
        Q("concept", "Why store the cart as a list of names rather than prices?", "You can print what was ordered and still look up each price in the menu dict when totalling."),
    ],
    takeaways=["Dict = catalogue, list = order.", "Validate keys with get()/in before using them.", "Format specifiers make tables readable."],
    cards=[
        Card("predict", "What is printed?", "True False", 'menu = {"soda": 3.0}\nprint("soda" in menu, "potato" in menu)'),
        Card("debug", "Why TypeError when totalling?", "An item not on the menu was appended; menu.get returns None and total += None fails. Validate before appending."),
        Card("syntax", "Print 'soda' padded to 10 chars followed by its price with 2 decimals.", 'f"{\'soda\':10}: ${3:.2f}"'),
        Card("apply", "How would you let users order a quantity (e.g. 3 sodas)?", "Store quantities in a dict cart {item: qty}; total += menu[item] * qty."),
    ],
    exercises=[
        E("beginner", "Order total",
          objective="Rebuild the concession stand.",
          prompt="""
              menu = {"pizza": 3.00, "nachos": 4.50, "popcorn": 6.00, "soda": 3.00}.
              Read items until q (case-insensitive), ignoring items not on the menu.
              Print the ordered items on one line and then `Total is: $<total:.2f>`.
          """,
          example_in="popcorn\nSODA\npotato\nq", example_out="popcorn soda \nTotal is: $9.00",
          starter='menu = {"pizza": 3.00, "nachos": 4.50, "popcorn": 6.00, "soda": 3.00}\ncart = []\ntotal = 0\n',
          hints=["food = input(...).lower()", "elif menu.get(food) is not None: cart.append(food)", "total += menu.get(food) for each item in cart"],
          tests=[T(stdin=["popcorn", "SODA", "potato", "q"], expect=["popcorn soda", "Total is: $9.00"], absent=["potato"]), T(stdin=["Q"], expect=["Total is: $0.00"])],
          solution='menu = {"pizza": 3.00, "nachos": 4.50, "popcorn": 6.00, "soda": 3.00}\ncart = []\ntotal = 0\nwhile True:\n    food = input("Select an item (q to quit): ").lower()\n    if food == "q":\n        break\n    elif menu.get(food) is not None:\n        cart.append(food)\nfor food in cart:\n    total += menu.get(food)\n    print(food, end=" ")\nprint()\nprint(f"Total is: ${total:.2f}")',
          explain="Validating at the moment of input keeps the cart clean, so the totalling loop can trust every item."),
        E("intermediate", "Printed menu",
          objective="Format a dictionary as an aligned table.",
          prompt="""
              Print the menu {"pizza": 3.0, "nachos": 4.5, "lemonade": 4.25} as lines of the form
              f"{item:10}: ${price:.2f}" between two lines of 20 dashes.
          """,
          example_in="(no input)", example_out="--------------------\npizza     : $3.00\nnachos    : $4.50\nlemonade  : $4.25\n--------------------",
          starter='menu = {"pizza": 3.0, "nachos": 4.5, "lemonade": 4.25}\n', hints=['"-" * 20 makes 20 dashes.', "for item, price in menu.items():", 'f"{item:10}: ${price:.2f}"'],
          tests=[T(expect=["--------------------\npizza     : $3.00\nnachos    : $4.50\nlemonade  : $4.25\n--------------------"])],
          solution='menu = {"pizza": 3.0, "nachos": 4.5, "lemonade": 4.25}\nprint("-" * 20)\nfor item, price in menu.items():\n    print(f"{item:10}: ${price:.2f}")\nprint("-" * 20)',
          explain="Width 10 pads every name to the same length so the colons line up."),
        E("problem", "Quantities",
          objective="Track quantities in a dict instead of a list.",
          prompt="""
              Same menu as the beginner exercise. Read items until q; count how many of each were
              ordered. Print `<qty> x <item>` lines (in order of first order) and `Total is: $<total:.2f>`.
          """,
          example_in="soda\npizza\nsoda\nq", example_out="2 x soda\n1 x pizza\nTotal is: $9.00",
          starter='menu = {"pizza": 3.00, "nachos": 4.50, "popcorn": 6.00, "soda": 3.00}\n',
          hints=["cart = {} mapping item -> quantity", "cart[food] = cart.get(food, 0) + 1", "total += menu[item] * qty"],
          tests=[T(stdin=["soda", "pizza", "soda", "q"], expect=["2 x soda", "1 x pizza", "Total is: $9.00"]), T(stdin=["burger", "q"], expect=["Total is: $0.00"], absent=["burger"])],
          solution='menu = {"pizza": 3.00, "nachos": 4.50, "popcorn": 6.00, "soda": 3.00}\ncart = {}\nwhile True:\n    food = input("Item (q to quit): ").lower()\n    if food == "q":\n        break\n    if food in menu:\n        cart[food] = cart.get(food, 0) + 1\ntotal = 0\nfor item, qty in cart.items():\n    print(f"{qty} x {item}")\n    total += menu[item] * qty\nprint(f"Total is: ${total:.2f}")',
          explain="A dict counter compresses repeated orders into quantities — the same counting pattern as the word counter in lesson 25."),
        E("challenge", "Combo discount",
          objective="Apply a business rule over the order data.",
          prompt="""
              Same as the problem exercise, but every pizza + soda PAIR gets $1.00 off
              (2 pizzas and 3 sodas = 2 pairs = $2.00 off). Print `Discount: $<d:.2f>` and
              `Total is: $<total:.2f>` (no item lines needed).
          """,
          example_in="pizza\npizza\nsoda\nsoda\nsoda\nq", example_out="Discount: $2.00\nTotal is: $13.00",
          starter='menu = {"pizza": 3.00, "nachos": 4.50, "popcorn": 6.00, "soda": 3.00}\n',
          hints=["Number of pairs = the smaller of the two quantities.", "min(cart.get(\"pizza\", 0), cart.get(\"soda\", 0))", "Subtract pairs * 1.00 from the total."],
          tests=[T(stdin=["pizza", "pizza", "soda", "soda", "soda", "q"], expect=["Discount: $2.00", "Total is: $13.00"]),
                 T(stdin=["nachos", "q"], expect=["Discount: $0.00", "Total is: $4.50"])],
          solution='menu = {"pizza": 3.00, "nachos": 4.50, "popcorn": 6.00, "soda": 3.00}\ncart = {}\nwhile True:\n    food = input("Item (q to quit): ").lower()\n    if food == "q":\n        break\n    if food in menu:\n        cart[food] = cart.get(food, 0) + 1\ntotal = 0\nfor item, qty in cart.items():\n    total += menu[item] * qty\npairs = min(cart.get("pizza", 0), cart.get("soda", 0))\ndiscount = pairs * 1.00\nprint(f"Discount: ${discount:.2f}")\nprint(f"Total is: ${total - discount:.2f}")',
          explain="Once quantities live in a dict, a rule like 'per pair' is just arithmetic on two lookups; get(..., 0) handles items that were never ordered."),
    ],
)
