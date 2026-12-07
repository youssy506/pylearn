from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 043
LUHN_SOLUTION = r'''
    sum_odd_digits = 0
    sum_even_digits = 0
    total = 0

    # Step 1: clean up the input and reverse it
    card_number = input("Enter a credit card #: ")
    card_number = card_number.replace("-", "")
    card_number = card_number.replace(" ", "")
    card_number = card_number[::-1]

    # Step 2: add the digits in the odd places (from the right)
    for x in card_number[::2]:
        sum_odd_digits += int(x)

    # Step 3: double every second digit; split two-digit results
    for x in card_number[1::2]:
        x = int(x) * 2
        if x >= 10:
            sum_even_digits += (1 + (x % 10))
        else:
            sum_even_digits += x

    # Step 4 and 5
    total = sum_odd_digits + sum_even_digits
    if total % 10 == 0:
        print("VALID")
    else:
        print("INVALID")
'''

lesson(
    43,
    summary="""
        A project video: a credit card number validator. After reading the number as a string, the
        program removes dashes and spaces with replace() and reverses the string with the slice [::-1].
        It then adds the digits in the odd places with `for x in card_number[::2]` (casting each character
        with int(), otherwise you get "unsupported operand type"), and doubles every second digit with
        `card_number[1::2]`. A doubled digit of 10 or more is split and added together with `x % 10 + 1`.
        If the sum of both totals is divisible by 10 the number is valid. The video tests it with made-up
        numbers (invalid) and sample test numbers found online (valid).
    """,
    objectives=[
        "Clean user input with str.replace() and reverse a string with [::-1]",
        "Pick every second character with the slices [::2] and [1::2]",
        "Convert characters to numbers with int() before adding them",
        "Implement the five validation steps (the Luhn checksum) as a complete program",
        "Explain what the checksum can and can't prove about a card number",
    ],
    why="""
        This is the first project that is mostly *algorithm*: a written list of steps you turn into code.
        That translation (steps → variables → loops) is the core skill of programming. The same checksum
        is used for card numbers, IMEI phone numbers and many ID numbers.
    """,
    terms=["checksum", "Luhn algorithm", "slice step", "type casting", "modulus"],
    concepts=[
        C("The steps", "1) remove dashes/spaces, 2) add the digits in the odd places from right to left, 3) double every second digit from the right, and if the result has two digits add those digits together, 4) add the totals of steps 2 and 3, 5) the number is valid if that sum is divisible by 10."),
        C("Why reverse first?", "The steps count from the **right**. Reversing with `card_number[::-1]` lets us count from index 0 instead, so 'odd places from the right' becomes `[::2]` and 'every second digit' becomes `[1::2]`."),
        C("Slices with a step", "`s[::2]` takes indexes 0, 2, 4, ...; `s[1::2]` takes 1, 3, 5, ...; `s[::-1]` walks backwards through the whole string."),
        C("Strings hold characters", "Looping over a string gives one-character strings. `total += x` fails with TypeError (int + str) until you write `int(x)`."),
        C("Splitting a two-digit number", "A doubled digit is at most 9 × 2 = 18. For 10–18 the digits are 1 and `x % 10`, so their sum is `x % 10 + 1` (e.g. 18 → 1 + 8 = 9)."),
    ],
    examples=[
        X("Cleaning and reversing", r'''
            card_number = "1234-5678 9012"
            card_number = card_number.replace("-", "")
            card_number = card_number.replace(" ", "")
            print(card_number)
            print(card_number[::-1])
        ''', "replace() returns a new string with every dash (then every space) replaced by an empty string. [::-1] reverses it."),
        X("Every second digit", r'''
            reversed_number = "654321"
            print(reversed_number[::2])    # odd places from the right
            print(reversed_number[1::2])   # every second digit

            for x in reversed_number[1::2]:
                x = int(x) * 2
                if x >= 10:
                    x = 1 + (x % 10)
                print(x, end=" ")
        ''', "The doubled digits 5→10→1, 3→6 and 1→2 show the two-digit rule in action."),
        X("The complete validator", LUHN_SOLUTION,
          "Try 4111-1111-1111-1111, a published *test* number (valid), then change any one digit (invalid).",
          stdin=["4111-1111-1111-1111"]),
    ],
    syntax=[
        S('s.replace("-", "")', "Remove every dash"),
        S("s[::-1]", "Reverse a string"),
        S("s[::2]", "Characters at indexes 0, 2, 4, ..."),
        S("s[1::2]", "Characters at indexes 1, 3, 5, ..."),
        S("int(x)", "Turn a digit character into a number"),
        S("total % 10 == 0", "Divisible by 10?"),
    ],
    mistakes=[
        M("Adding characters without int().", "Each x from a string is a str. `sum_odd_digits += int(x)`.",
          'total = 0\nfor x in "123":\n    total += x   # TypeError: unsupported operand type(s)'),
        M("Doubling the wrong digits.", "After reversing, the digits to double start at index 1: `card_number[1::2]`, not `[::2]`."),
        M("Forgetting to remove spaces as well as dashes.", "Users type numbers in groups of four. Call replace() for both, or int() fails on the space."),
        M("Splitting with x // 10 + x % 10 but then also adding x.", "Add either the doubled digit (if < 10) or the split sum (if ≥ 10), never both. Use if/else."),
    ],
    accuracy=[
        "These steps are the **Luhn algorithm** (also called mod 10). It catches every single mistyped digit and most swaps of two neighbouring digits. It does **not** prove that a card exists or has money: it only checks that the number is well-formed.",
        "Never type a real card number into a practice program or website you don't trust. Payment providers publish test numbers for exactly this purpose, such as 4111 1111 1111 1111.",
        "`1 + (x % 10)` only works because a doubled digit is never more than 18. A general way to add the digits of any number is `x // 10 + x % 10` for two-digit numbers.",
    ],
    guided=[
        G("Finish the loop so it adds the odd-place digits of the reversed number `86420` (expected output: `Sum: 12`).",
          'reversed_number = "86420"\nsum_odd_digits = 0\n\nfor x in reversed_number[___]:\n    sum_odd_digits += ___(x)\n\nprint(f"Sum: {sum_odd_digits}")',
          'reversed_number = "86420"\nsum_odd_digits = 0\n\nfor x in reversed_number[::2]:\n    sum_odd_digits += int(x)\n\nprint(f"Sum: {sum_odd_digits}")',
          "Odd places from the right are indexes 0, 2, 4 of the reversed string: 8 + 4 + 0."),
    ],
    check=[
        Q("predict", "What is printed?", "4321", 'print("12-34".replace("-", "")[::-1])'),
        Q("predict", "What is printed?", "246", 'print("123456"[1::2])'),
        Q("debug", "This crashes with TypeError. Fix it.", "x is a string. Write `total += int(x)`.",
          'total = 0\nfor x in "4111":\n    total += x'),
    ],
    takeaways=[
        "Turn a written list of steps into variables, then one block of code per step.",
        "replace() cleans input; [::-1] reverses; [::2] and [1::2] pick alternate characters.",
        "Characters from a string need int() before arithmetic.",
        "The checksum proves a number is well-formed, not that it's real.",
    ],
    cards=[
        Card("predict", "What is printed?", "531", 'print("12345"[::-1][::2])'),
        Card("predict", "A doubled digit is 16. What is printed?", "7", "x = 16\nprint(1 + (x % 10))"),
        Card("syntax", "Remove every space from the string s.", 's = s.replace(" ", "")'),
        Card("debug", "Why does this crash?", "Iterating over a string gives str characters; `+=` with an int needs int(x).",
             'total = 0\nfor x in "123":\n    total += x'),
        Card("explain", "Why does the validator reverse the card number before looping?", "The rules count positions from the right. After reversing, the rightmost digit is index 0, so the odd places are [::2] and the digits to double are [1::2]."),
        Card("concept", "What does a passing Luhn check tell you about a card number?", "Only that it's well-formed (no single-digit typo, most swaps). Not that the card exists, is active or has funds."),
    ],
    exercises=[
        E("beginner", "Clean and reverse",
          objective="Prepare the input the way step 1 does.",
          prompt="""
              Ask for a card number, remove all dashes **and** spaces, then print it reversed.
          """,
          example_in="1234-5678 9012", example_out="210987654321",
          starter='card_number = input("Enter a credit card #: ")\nprint(card_number)\n',
          hints=["Two replace() calls: one for \"-\", one for \" \".",
                 "Reverse with the slice [::-1].",
                 'card_number = card_number.replace("-", "").replace(" ", "")\nprint(card_number[::-1])'],
          tests=[T(stdin=["1234-5678 9012"], expect=["210987654321"], absent=["-"]),
                 T(stdin=["12 34"], expect=["4321"])],
          solution=r'''
              card_number = input("Enter a credit card #: ")
              card_number = card_number.replace("-", "")
              card_number = card_number.replace(" ", "")
              print(card_number[::-1])
          ''',
          explain="replace() returns a new string, so we reassign card_number each time. The slice [::-1] steps backwards from the end."),
        E("intermediate", "Double a digit",
          objective="Implement step 3's doubling rule as a function.",
          prompt="""
              Write `double_digit(digit)` that doubles a single digit (0–9). If the result has two digits,
              return the sum of those two digits instead.

              `double_digit(4)` → `8`, `double_digit(5)` → `1` (10 → 1 + 0), `double_digit(9)` → `9` (18 → 1 + 8)
          """,
          example_in="double_digit(7)", example_out="5",
          starter="def double_digit(digit):\n    return digit * 2\n",
          hints=["Store digit * 2 in a variable first.",
                 "If it's 10 or more, the two digits are 1 and x % 10.",
                 "if x >= 10:\n    return 1 + (x % 10)\nreturn x"],
          tests=[T(check="double_digit(0) == 0"), T(check="double_digit(4) == 8"),
                 T(check="double_digit(5) == 1"), T(check="double_digit(7) == 5"),
                 T(check="double_digit(9) == 9")],
          solution=r'''
              def double_digit(digit):
                  x = digit * 2
                  if x >= 10:
                      return 1 + (x % 10)
                  return x
          ''',
          explain="Doubling 0–9 gives at most 18, so a two-digit result always starts with 1. Its digits add up to 1 + (x % 10)."),
        E("problem", "The full validator",
          objective="Assemble all five steps into a working program.",
          prompt="""
              Ask for a card number and print `VALID` or `INVALID` using the five steps from the video.
              The input may contain dashes or spaces.
          """,
          example_in="4111-1111-1111-1111", example_out="VALID",
          starter=r'''
              sum_odd_digits = 0
              sum_even_digits = 0

              card_number = input("Enter a credit card #: ")
              card_number = card_number.replace("-", "").replace(" ", "")
              card_number = card_number[::-1]

              # Step 2: add the digits in the odd places

              # Step 3: double every second digit (split two-digit results)

              # Step 4 and 5: total, then VALID / INVALID
          ''',
          hints=["Step 2: `for x in card_number[::2]:` and add int(x).",
                 "Step 3: `for x in card_number[1::2]:`, double int(x), then add either x or 1 + (x % 10).",
                 "total = sum_odd_digits + sum_even_digits\nif total % 10 == 0: print VALID, else INVALID."],
          tests=[T(stdin=["4111-1111-1111-1111"], expect=["VALID"], absent=["INVALID"]),
                 T(stdin=["4111 1111 1111 1112"], expect=["INVALID"]),
                 T(stdin=["1234-5678-9012-3456"], expect=["INVALID"]),
                 T(stdin=["79927398713"], expect=["VALID"], absent=["INVALID"])],
          solution=LUHN_SOLUTION,
          explain="Reversing turns 'from the right' into 'from index 0'. Odd places are added as they are; the others are doubled and split if needed. A total divisible by 10 means the checksum holds."),
        E("challenge", "Find the missing check digit",
          objective="Reuse the validator as a function to solve a new problem.",
          prompt="""
              1. Write `is_valid(card_number)` that returns True/False. It must accept dashes and spaces,
                 and return False if anything else isn't a digit (including an empty string).
              2. Write `check_digit(partial)` that returns the digit (0–9) which, added to the **end** of
                 `partial`, makes a valid number. This is how card numbers are actually generated.

              `check_digit("7992739871")` → `3` because 79927398713 is valid.
          """,
          example_in='check_digit("411111111111111")', example_out="1",
          starter="def is_valid(card_number):\n    return False\n\n\ndef check_digit(partial):\n    return 0\n",
          hints=["In is_valid, clean the string, then `if not card_number.isdigit(): return False` (\"\".isdigit() is False).",
                 "The body of is_valid is the validator from the problem exercise, returning `total % 10 == 0`.",
                 "check_digit: `for digit in range(10):` and test is_valid(partial + str(digit))."],
          tests=[T(check='is_valid("79927398713") == True'),
                 T(check='is_valid("79927398710") == False'),
                 T(check='is_valid("4111-1111-1111-1111") == True'),
                 T(check='is_valid("4111-abcd") == False', name="rejects letters"),
                 T(check='is_valid("") == False', name="rejects empty input"),
                 T(check='check_digit("7992739871") == 3'),
                 T(check='check_digit("411111111111111") == 1')],
          solution=r'''
              def is_valid(card_number):
                  card_number = card_number.replace("-", "").replace(" ", "")
                  if not card_number.isdigit():
                      return False
                  card_number = card_number[::-1]
                  total = 0
                  for x in card_number[::2]:
                      total += int(x)
                  for x in card_number[1::2]:
                      x = int(x) * 2
                      if x >= 10:
                          x = 1 + (x % 10)
                      total += x
                  return total % 10 == 0


              def check_digit(partial):
                  for digit in range(10):
                      if is_valid(partial + str(digit)):
                          return digit
          ''',
          explain="Wrapping the steps in a function that *returns* a Boolean makes them reusable: check_digit simply tries all ten endings. Exactly one of them makes the total divisible by 10, because changing the last digit changes the total by one each time."),
    ],
)

# ---------------------------------------------------------------- 044
BANK_SOLUTION = r'''
    def show_balance(balance):
        print("*********************")
        print(f"Your balance is ${balance:.2f}")
        print("*********************")


    def deposit():
        print("*********************")
        amount = float(input("Enter an amount to be deposited: "))
        print("*********************")
        if amount < 0:
            print("That's not a valid amount")
            return 0
        else:
            return amount


    def withdraw(balance):
        print("*********************")
        amount = float(input("Enter amount to be withdrawn: "))
        print("*********************")
        if amount > balance:
            print("Insufficient funds")
            return 0
        elif amount < 0:
            print("Amount must be greater than 0")
            return 0
        else:
            return amount


    def main():
        balance = 0
        is_running = True

        while is_running:
            print("*********************")
            print("   Banking Program   ")
            print("*********************")
            print("1. Show Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")
            print("*********************")
            choice = input("Enter your choice (1-4): ")

            if choice == "1":
                show_balance(balance)
            elif choice == "2":
                balance += deposit()
            elif choice == "3":
                balance -= withdraw(balance)
            elif choice == "4":
                is_running = False
            else:
                print("That is not a valid choice")

        print("Thank you! Have a nice day!")


    if __name__ == "__main__":
        main()
'''

BANK_GLOBAL_STARTER = r'''
    def show_balance():
        print(f"Your balance is ${balance:.2f}")


    def deposit():
        amount = float(input("Enter an amount to be deposited: "))
        if amount < 0:
            print("That's not a valid amount")
            return 0
        return amount


    def withdraw():
        amount = float(input("Enter amount to be withdrawn: "))
        if amount > balance:
            print("Insufficient funds")
            return 0
        elif amount < 0:
            print("Amount must be greater than 0")
            return 0
        return amount


    balance = 0
    is_running = True

    while is_running:
        print("1. Show Balance  2. Deposit  3. Withdraw  4. Exit")
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            show_balance()
        elif choice == "2":
            balance += deposit()
        elif choice == "3":
            balance -= withdraw()
        elif choice == "4":
            is_running = False
        else:
            print("That is not a valid choice")

    print("Thank you! Have a nice day!")
'''

lesson(
    44,
    summary="""
        A project video: a simple banking program, built to practise functions. It starts by declaring
        the functions it needs (show_balance, deposit, withdraw) with `pass` as a placeholder, then writes
        a `while is_running:` loop that prints a menu and compares the user's choice to the *strings*
        "1" to "4". show_balance prints the balance with the format specifier `:.2f`. deposit converts the
        input to float, rejects negative amounts, and must return 0 in that branch: returning nothing gave
        `None` and a TypeError when it was added to the balance. withdraw rejects amounts larger than the
        balance or below zero. Finally all the main code moves into a main() function called under
        `if __name__ == "__main__":`, so balance becomes a local variable that has to be passed to
        show_balance and withdraw as an argument.
    """,
    objectives=[
        "Plan a program as a set of functions before writing their bodies (with `pass` placeholders)",
        "Drive a menu with a `while is_running:` loop and string comparisons",
        "Make every branch of a function return a value",
        "Validate money amounts and format them with :.2f",
        "Move global code into main() and pass state to functions as arguments",
    ],
    why="""
        Menu-driven loops are the skeleton of countless real programs: ATMs, command-line tools,
        game menus. This project also shows the most common function bug for beginners (a branch that
        returns nothing) and the habit of keeping state out of global variables.
    """,
    terms=["placeholder (pass)", "menu loop", "return value", "None", "format specifier", "main()", "local scope"],
    concepts=[
        C("Plan with placeholders", "Write `def deposit():` with `pass` as the body first. The program runs, and you fill in one function at a time."),
        C("Menu loop", "`while is_running:` repeats the menu. Choosing Exit sets `is_running = False`, so the loop ends and the goodbye message prints."),
        C("Input is a string", "`input()` returns text, so the menu compares with `choice == \"1\"`, not `choice == 1`. Amounts go through `float()` for dollars and cents."),
        C("Every path returns", "A function that reaches its end without `return` gives `None`. `balance += None` raises TypeError, so the invalid branches `return 0`."),
        C("From globals to main()", "Inside main(), balance is a local variable. Other functions can't see it, so it's passed in: `show_balance(balance)`, `withdraw(balance)`."),
    ],
    examples=[
        X("The finished banking program", BANK_SOLUTION,
          "The sample input shows the balance, deposits 100, withdraws 49.99, shows the balance again and exits.",
          stdin=["1", "2", "100", "3", "49.99", "1", "4"]),
        X("Why every branch needs a return", r'''
            def deposit(amount):
                if amount < 0:
                    print("That's not a valid amount")
                else:
                    return amount

            result = deposit(-5)
            print(result)
        ''', "The invalid branch prints a message but returns nothing, so the function gives None. Adding None to a number is exactly the TypeError from the video."),
    ],
    syntax=[
        S("def name():\n    pass", "A placeholder function you fill in later"),
        S("while is_running:", "Loop until the flag becomes False"),
        S('if choice == "1":', "Compare menu input as a string"),
        S('f"${balance:.2f}"', "Show money with two decimal places"),
        S("balance += deposit()", "Use a function's return value"),
        S('if __name__ == "__main__":\n    main()', "Run main() only when the file is executed directly"),
    ],
    mistakes=[
        M("Comparing input to an int: `if choice == 1:`.", "input() returns a string. Compare to \"1\" or convert with int() first."),
        M("A branch that doesn't return anything.", "It returns None and `balance += None` crashes. Return 0 for rejected amounts.",
          'def deposit():\n    amount = float(input())\n    if amount < 0:\n        print("That\'s not a valid amount")\n    else:\n        return amount'),
        M("Using balance inside functions after moving it into main().", "balance is now local to main(). Pass it as an argument: `def withdraw(balance):`."),
        M("Allowing withdrawals larger than the balance.", "Check `amount > balance` before returning the amount."),
    ],
    accuracy=[
        "Real banking software never stores money in floats: 0.1 + 0.2 isn't exactly 0.3 in binary. It uses whole cents (integers) or the decimal module. For a practice program float is fine.",
        "`float(input())` crashes with ValueError on text like \"abc\". Exception handling, covered in a later lesson, fixes that.",
        "The video's deposit check is `amount < 0`, so depositing 0 is accepted (it changes nothing).",
    ],
    guided=[
        G("Make the menu loop stop when the user types 4 (expected output ends with `Goodbye`).",
          'is_running = True\n\nwhile is_running:\n    choice = input("Enter your choice (1-4): ")\n    if choice == "4":\n        is_running = ___\n    else:\n        print("You chose", choice)\n\nprint("Goodbye")',
          'is_running = True\n\nwhile is_running:\n    choice = input("Enter your choice (1-4): ")\n    if choice == "4":\n        is_running = False\n    else:\n        print("You chose", choice)\n\nprint("Goodbye")',
          "The while condition is checked before each pass. What value makes it stop?",
          stdin=["1", "4"]),
    ],
    check=[
        Q("predict", "What is printed?", "None", 'def f(x):\n    if x > 0:\n        return x\n\nprint(f(-1))'),
        Q("predict", "What is printed?", "$5.50", 'balance = 5.5\nprint(f"${balance:.2f}")'),
        Q("concept", "Why does the finished program pass balance into withdraw() instead of reading it as a global?",
          "balance now lives inside main(), so it's local there. Passing it as an argument makes the function's inputs explicit and lets the function be tested on its own."),
    ],
    takeaways=[
        "Sketch the functions first (with pass), then fill them in one by one.",
        "A menu is a while loop + input + if/elif/else.",
        "Every path through a function that returns a value must return something.",
        "Keep state in main() and pass it to the functions that need it.",
    ],
    cards=[
        Card("predict", "What is printed?", "None", 'def deposit(amount):\n    if amount > 0:\n        return amount\n\nprint(deposit(0))'),
        Card("debug", "Choosing option 1 never shows the balance. Why?", "input() returns a string, so choice == 1 is never True. Compare with \"1\".",
             'choice = input("Enter your choice: ")\nif choice == 1:\n    print("Balance")'),
        Card("syntax", "Print the float `balance` as money with two decimals, e.g. $100.00.", 'print(f"${balance:.2f}")'),
        Card("explain", "Why does `balance += deposit()` crash if deposit has no return in its error branch?", "That branch returns None, and None can't be added to a number (TypeError). Return 0 instead."),
        Card("concept", "What does `pass` do in `def withdraw(): pass`?", "Nothing. It's a placeholder so the function is syntactically complete and the program runs before you write the body."),
        Card("apply", "How do you make a menu loop end when the user picks Exit?", "Use a flag: `while is_running:` and set `is_running = False` in the Exit branch."),
    ],
    exercises=[
        E("beginner", "Show the balance",
          objective="Format money with a format specifier.",
          prompt="""
              Fix `show_balance(balance)` so it always shows two decimal places:
              `Your balance is $100.00`, `Your balance is $49.50`.
          """,
          example_in="49.5", example_out="Your balance is $49.50",
          starter='def show_balance(balance):\n    print(f"Your balance is ${balance}")\n\n\nbalance = float(input("Enter a balance: "))\nshow_balance(balance)\n',
          hints=["Add a format specifier after the variable inside the braces.",
                 "`:.2f` means a float with 2 decimal places.",
                 'print(f"Your balance is ${balance:.2f}")'],
          tests=[T(stdin=["100"], expect=["Your balance is $100.00"]),
                 T(stdin=["49.5"], expect=["Your balance is $49.50"])],
          solution='def show_balance(balance):\n    print(f"Your balance is ${balance:.2f}")\n\n\nbalance = float(input("Enter a balance: "))\nshow_balance(balance)',
          explain="Without a specifier, 100.0 prints as 100.0. `:.2f` rounds to exactly two decimals, which is how money is shown."),
        E("intermediate", "Fix the deposit crash",
          objective="Make every branch of a function return a value.",
          prompt="""
              This is the bug from the video: a negative deposit crashes the program with TypeError.
              Fix `deposit()` so that an invalid amount (0 or less) prints `That's not a valid amount`
              and adds nothing to the balance. Don't change the code below the function.
          """,
          example_in="100, then -5", example_out="That's not a valid amount\nBalance: $100.00",
          starter=r'''
              def deposit():
                  amount = float(input("Enter an amount to be deposited: "))
                  if amount <= 0:
                      print("That's not a valid amount")
                  else:
                      return amount


              balance = 0
              balance += deposit()
              balance += deposit()
              print(f"Balance: ${balance:.2f}")
          ''',
          hints=["What does the function return when amount <= 0?",
                 "It returns None, and `0 + None` is a TypeError.",
                 "Add `return 0` after the print in the if branch."],
          tests=[T(stdin=["100", "-5"], expect=["That's not a valid amount", "Balance: $100.00"]),
                 T(stdin=["0", "50"], expect=["That's not a valid amount", "Balance: $50.00"]),
                 T(stdin=["20", "30.5"], expect=["Balance: $50.50"], absent=["not a valid"])],
          solution=r'''
              def deposit():
                  amount = float(input("Enter an amount to be deposited: "))
                  if amount <= 0:
                      print("That's not a valid amount")
                      return 0
                  else:
                      return amount


              balance = 0
              balance += deposit()
              balance += deposit()
              print(f"Balance: ${balance:.2f}")
          ''',
          explain="A function without a return statement on some path returns None there. Returning 0 means 'deposit nothing', which can safely be added to the balance."),
        E("problem", "Withdraw with checks",
          objective="Validate against a value passed in as an argument.",
          prompt="""
              Write `withdraw(balance)`. It asks for an amount (float) and:
              - prints `Insufficient funds` and returns 0 if the amount is more than the balance
              - prints `Amount must be greater than 0` and returns 0 if the amount is 0 or less
              - otherwise returns the amount

              The code below the function tries three withdrawals from $100.
          """,
          example_in="1000, -5, 49.99", example_out="Insufficient funds\nAmount must be greater than 0\nBalance: $50.01",
          starter=r'''
              def withdraw(balance):
                  amount = float(input("Enter amount to be withdrawn: "))


              balance = 100
              for attempt in range(3):
                  balance -= withdraw(balance)
              print(f"Balance: ${balance:.2f}")
          ''',
          hints=["Use if / elif / else on amount.",
                 "Check `amount > balance` first, then `amount <= 0`.",
                 "Every branch ends with return: 0, 0, amount."],
          tests=[T(stdin=["1000", "-5", "49.99"], expect=["Insufficient funds", "Amount must be greater than 0", "Balance: $50.01"]),
                 T(stdin=["100", "1", "1"], expect=["Insufficient funds", "Insufficient funds", "Balance: $0.00"]),
                 T(stdin=["10", "20", "0"], expect=["Amount must be greater than 0", "Balance: $70.00"], absent=["Insufficient"])],
          solution=r'''
              def withdraw(balance):
                  amount = float(input("Enter amount to be withdrawn: "))
                  if amount > balance:
                      print("Insufficient funds")
                      return 0
                  elif amount <= 0:
                      print("Amount must be greater than 0")
                      return 0
                  else:
                      return amount


              balance = 100
              for attempt in range(3):
                  balance -= withdraw(balance)
              print(f"Balance: ${balance:.2f}")
          ''',
          explain="The function gets the current balance as a parameter, so it always compares against the up-to-date value. Returning 0 for rejected amounts keeps `balance -= ...` safe."),
        E("challenge", "No more globals",
          objective="Refactor a working program into main() without changing its behaviour.",
          prompt="""
              The starter works, but balance and is_running are global variables. Refactor it like the
              end of the video:

              - put the variables and the loop inside `main()`
              - pass `balance` to `show_balance` and `withdraw` as a parameter
              - call main() under `if __name__ == "__main__":`

              The menu text and messages must stay the same. The tests also check that importing your file
              runs nothing and that there are no global `balance` / `is_running` variables.
          """,
          example_in="1, 2, 100, 3, 30, 1, 4", example_out="Your balance is $0.00\nYour balance is $70.00\nThank you! Have a nice day!",
          starter=BANK_GLOBAL_STARTER,
          hints=["Indent everything from `balance = 0` to the final print into `def main():`.",
                 "Python will now complain inside show_balance and withdraw: add a `balance` parameter and pass it in the calls.",
                 'At the bottom:\nif __name__ == "__main__":\n    main()'],
          tests=[T(stdin=["1", "2", "100", "3", "30", "1", "4"],
                   expect=["Your balance is $0.00", "Your balance is $70.00", "Thank you! Have a nice day!"],
                   name="deposit, withdraw and show balance"),
                 T(stdin=["5", "3", "10", "4"], expect=["That is not a valid choice", "Insufficient funds", "Thank you! Have a nice day!"],
                   name="invalid choice and insufficient funds"),
                 T(stdin=["4"], check="'balance' not in globals() and 'is_running' not in globals()",
                   name="no global balance / is_running"),
                 T(stdin=["4"], check="imported_output() == ''", name="importing the file runs nothing")],
          solution=BANK_SOLUTION,
          explain="Inside main(), balance and is_running are local, so nothing outside can change them by accident. Functions get exactly what they need through parameters and hand results back with return; main() combines them. The __name__ guard means another file can import these functions without starting the menu."),
    ],
)

# ---------------------------------------------------------------- 045
SLOT_SOLUTION = r'''
    import random


    def spin_row():
        symbols = ["🍒", "🍉", "🍋", "🔔", "⭐"]
        return [random.choice(symbols) for _ in range(3)]


    def print_row(row):
        print("*************")
        print(" | ".join(row))
        print("*************")


    def get_payout(row, bet):
        if row[0] == row[1] == row[2]:
            if row[0] == "🍒":
                return bet * 3
            elif row[0] == "🍉":
                return bet * 4
            elif row[0] == "🍋":
                return bet * 5
            elif row[0] == "🔔":
                return bet * 10
            elif row[0] == "⭐":
                return bet * 20
        return 0


    def main():
        balance = 100

        print("*************************")
        print("Welcome to Python Slots ")
        print("Symbols: 🍒 🍉 🍋 🔔 ⭐")
        print("*************************")

        while balance > 0:
            print(f"Current balance: ${balance}")

            bet = input("Place your bet amount: ")

            if not bet.isdigit():
                print("Please enter a valid number")
                continue

            bet = int(bet)

            if bet > balance:
                print("Insufficient funds")
                continue

            if bet <= 0:
                print("Bet must be greater than 0")
                continue

            balance -= bet

            row = spin_row()
            print("Spinning...\n")
            print_row(row)

            payout = get_payout(row, bet)

            if payout > 0:
                print(f"You won ${payout}")
            else:
                print("Sorry you lost this round")

            balance += payout

            play_again = input("Do you want to spin again? (Y/N): ").upper()

            if play_again != "Y":
                break

        print("*******************************************")
        print(f"Game over! Your final balance is ${balance}")
        print("*******************************************")


    if __name__ == "__main__":
        main()
'''

lesson(
    45,
    summary="""
        A project video: a slot machine. It is planned as functions (spin_row, print_row, get_payout) plus
        a main() run under the __name__ guard, and uses emojis as symbols. main() starts the balance at
        $100 and loops `while balance > 0`. The bet is validated with `not bet.isdigit()` and `continue`,
        then cast to int and checked against the balance and against zero before it's subtracted.
        spin_row first builds the result with a loop and append(random.choice(symbols)), then replaces that
        with a list comprehension, using `_` as the name of the unused loop variable. print_row joins the
        symbols with " | ". get_payout checks that all three symbols match and pays 3× (cherry), 4×
        (watermelon), 5× (lemon), 10× (bell) or 20× (star), otherwise 0. After each spin the player is asked
        whether to play again, with `.upper()` so that "y" also works, and the game ends with the final balance.
    """,
    objectives=[
        "Validate numeric input with isdigit() and skip bad input with continue",
        "Generate random results with random.choice inside a list comprehension",
        "Use `_` for a loop variable you don't need",
        "Join a list into one string with str.join()",
        "Write a payout function that checks whether three values are equal",
    ],
    why="""
        Games combine everything so far: loops, input validation, functions with return values,
        lists and randomness. Writing the spin, display and payout as separate functions also makes each
        piece easy to test on its own, which is how the exercises below check your code.
    """,
    terms=["isdigit()", "continue", "random.choice", "list comprehension", "_ (throwaway variable)", "str.join()"],
    concepts=[
        C("Validate before converting", "`int(\"pizza\")` crashes. `bet.isdigit()` is True only if every character is 0–9, so check it first; `continue` jumps back to the top of the loop to ask again."),
        C("Order of the checks", "isdigit() → int() → more than the balance? → zero or less? Only after all checks pass is the bet subtracted."),
        C("Spinning with a comprehension", "`[random.choice(symbols) for _ in range(3)]` calls random.choice three times. The loop variable isn't used, so `_` signals 'I don't need this'."),
        C("join()", "`\" | \".join(row)` glues the strings of a list together with \" | \" between them: `🍒 | 🍋 | ⭐`. Every item must be a string."),
        C("Three of a kind", "`row[0] == row[1] == row[2]` is a chained comparison: True only if all three are equal. Then checking row[0] is enough to know which symbol it is."),
    ],
    examples=[
        X("Spinning and joining", r'''
            import random

            symbols = ["🍒", "🍉", "🍋", "🔔", "⭐"]
            row = [random.choice(symbols) for _ in range(3)]

            print(row)
            print(" | ".join(row))
        ''', "Run it a few times: each run builds a new random row. print(row) shows the list itself; join gives a clean display."),
        X("Rejecting bad bets", r'''
            balance = 100

            while True:
                bet = input("Place your bet amount: ")
                if not bet.isdigit():
                    print("Please enter a valid number")
                    continue
                bet = int(bet)
                if bet > balance:
                    print("Insufficient funds")
                    continue
                if bet <= 0:
                    print("Bet must be greater than 0")
                    continue
                break

            print(f"Bet accepted: ${bet}")
        ''', "Each `continue` skips the rest of the loop and asks again; `break` leaves once a bet passes every check.",
          stdin=["pizza", "500", "0", "10"]),
        X("The complete slot machine", SLOT_SOLUTION,
          "With the sample input you bet $10 once and then stop. Run it yourself for real randomness.",
          stdin=["10", "N"]),
    ],
    syntax=[
        S("if not bet.isdigit():", "Is the text NOT a whole number?"),
        S("continue", "Skip to the next loop iteration"),
        S("random.choice(seq)", "Pick one random item"),
        S("[expr for _ in range(3)]", "Build a list of 3 results"),
        S('" | ".join(row)', "Join strings with a separator"),
        S("a == b == c", "True if all three are equal"),
        S("input(...).upper()", "Accept y and Y alike"),
    ],
    mistakes=[
        M("Converting with int() before validating.", "int(\"pizza\") raises ValueError. Check isdigit() first."),
        M("Subtracting the bet before checking it.", "Validate everything first, then `balance -= bet`. Otherwise an invalid bet still costs money."),
        M("Comparing play_again to \"Y\" without .upper().", "\"y\" != \"Y\". Normalise the input with .upper() (or .lower())."),
        M("Checking only two symbols.", "`row[0] == row[1]` pays out for two of a kind. Chain all three: row[0] == row[1] == row[2]."),
        M("Joining a list that contains numbers.", "join() needs strings. Convert first: \" \".join(str(n) for n in numbers)."),
    ],
    accuracy=[
        "isdigit() rejects negative numbers (\"-5\" has a minus sign), so in the video's order they get 'Please enter a valid number' and the `bet <= 0` check only ever catches 0.",
        "Emojis are ordinary Unicode characters in Python strings. Some terminals can't display them; if you see boxes or an encoding error, swap them for letters like \"C\", \"W\", \"L\".",
        "In a real casino every outcome's probability is set so the house wins on average. Here the chance of three matching symbols is 5 / 125 = 1 in 25, so on average you lose money, as the video's last run shows.",
    ],
    guided=[
        G("Complete get_payout so three bells pay 10× the bet and anything else pays 0. Expected output: `100` then `0`.",
          'def get_payout(row, bet):\n    if row[0] == row[1] ___ row[2]:\n        if row[0] == "🔔":\n            return bet * ___\n    return ___\n\nprint(get_payout(["🔔", "🔔", "🔔"], 10))\nprint(get_payout(["🔔", "🍒", "🔔"], 10))',
          'def get_payout(row, bet):\n    if row[0] == row[1] == row[2]:\n        if row[0] == "🔔":\n            return bet * 10\n    return 0\n\nprint(get_payout(["🔔", "🔔", "🔔"], 10))\nprint(get_payout(["🔔", "🍒", "🔔"], 10))',
          "Chain the comparison to cover all three symbols; the final return handles every losing row."),
    ],
    check=[
        Q("predict", "What is printed?", "A | B | C", 'print(" | ".join(["A", "B", "C"]))'),
        Q("predict", "What is printed?", "True\nFalse\nFalse", 'print("25".isdigit())\nprint("-5".isdigit())\nprint("pizza".isdigit())'),
        Q("debug", "Typing a lowercase y ends the game. Why?", "\"y\" != \"Y\". Use input(...).upper() so both work.",
          'play_again = input("Spin again? (Y/N): ")\nif play_again != "Y":\n    print("Bye")'),
    ],
    takeaways=[
        "Validate input before converting it; use continue to ask again.",
        "List comprehension + random.choice builds a random row in one line; `_` marks an unused variable.",
        "join() turns a list of strings into one display string.",
        "Small functions (spin, print, payout) make a game easy to test.",
    ],
    cards=[
        Card("predict", "What is printed?", "🍒-🍒", 'print("-".join(["🍒", "🍒"]))'),
        Card("predict", "What is printed?", "True", 'row = ["⭐", "⭐", "⭐"]\nprint(row[0] == row[1] == row[2])'),
        Card("syntax", "Build a list of 3 random items from `symbols` in one line.", "[random.choice(symbols) for _ in range(3)]"),
        Card("debug", "This crashes when the user types 'pizza'. Fix it.", "Check `bet.isdigit()` before calling int(), and ask again (continue) if it's False.",
             'bet = int(input("Bet: "))'),
        Card("explain", "Why does the loop use `_` in `for _ in range(3)`?", "The loop only needs to run 3 times; the counter itself isn't used. `_` is the convention for a throwaway variable."),
        Card("concept", "What does `continue` do inside a while loop?", "It skips the rest of the current iteration and jumps back to the loop condition."),
    ],
    exercises=[
        E("beginner", "Display the row",
          objective="Use str.join() with a separator.",
          prompt="""
              Change `print_row(row)` so it prints the symbols separated by ` | `:

                  🍒 | 🍋 | ⭐
          """,
          example_in='print_row(["A", "B", "C"])', example_out="A | B | C",
          starter='def print_row(row):\n    print(row)\n\n\nprint_row(["🍒", "🍋", "⭐"])\nprint_row(["A", "B", "C"])\n',
          hints=["Strings have a join() method; call it on the separator.",
                 'print(" | ".join(row))'],
          tests=[T(expect=["🍒 | 🍋 | ⭐", "A | B | C"], absent=["["])],
          solution='def print_row(row):\n    print(" | ".join(row))\n\n\nprint_row(["🍒", "🍋", "⭐"])\nprint_row(["A", "B", "C"])',
          explain="The separator string's join() method puts \" | \" between every pair of items and returns one string, so no list brackets appear."),
        E("intermediate", "Payout table",
          objective="Check for three of a kind and return the right multiple.",
          prompt="""
              Write `get_payout(row, bet)`. If all three symbols match, return the bet times:
              🍒 3, 🍉 4, 🍋 5, 🔔 10, ⭐ 20. Otherwise return 0.
          """,
          example_in='get_payout(["⭐", "⭐", "⭐"], 2)', example_out="40",
          starter="def get_payout(row, bet):\n    return 0\n",
          hints=["First `if row[0] == row[1] == row[2]:`.",
                 "Inside it, if/elif on row[0] for each symbol.",
                 "Put `return 0` at the end, outside the if, for every losing row."],
          tests=[T(check='get_payout(["🍒", "🍒", "🍒"], 10) == 30'),
                 T(check='get_payout(["🍉", "🍉", "🍉"], 10) == 40'),
                 T(check='get_payout(["🍋", "🍋", "🍋"], 1) == 5'),
                 T(check='get_payout(["🔔", "🔔", "🔔"], 3) == 30'),
                 T(check='get_payout(["⭐", "⭐", "⭐"], 2) == 40'),
                 T(check='get_payout(["⭐", "⭐", "🍒"], 10) == 0', name="two of a kind pays nothing"),
                 T(check='get_payout(["🍒", "⭐", "⭐"], 10) == 0', name="first symbol differs")],
          solution=r'''
              def get_payout(row, bet):
                  if row[0] == row[1] == row[2]:
                      if row[0] == "🍒":
                          return bet * 3
                      elif row[0] == "🍉":
                          return bet * 4
                      elif row[0] == "🍋":
                          return bet * 5
                      elif row[0] == "🔔":
                          return bet * 10
                      elif row[0] == "⭐":
                          return bet * 20
                  return 0
          ''',
          explain="Once all three are equal, row[0] tells you which symbol it is. Any row that isn't three of a kind falls through to `return 0`. (A dictionary like {\"🍒\": 3, ...} would shorten this; you've seen dictionaries in an earlier lesson.)"),
        E("problem", "Bet validation loop",
          objective="Keep asking until the input passes every check.",
          prompt="""
              The balance is 100. Keep asking `Place your bet amount: ` until the bet is valid, printing:
              - `Please enter a valid number` if it isn't a whole number
              - `Insufficient funds` if it's more than the balance
              - `Bet must be greater than 0` if it's 0

              Then print `Bet accepted: $10` (with the real bet).
          """,
          example_in="pizza, 500, 0, 10", example_out="Please enter a valid number\nInsufficient funds\nBet must be greater than 0\nBet accepted: $10",
          starter='balance = 100\n\nbet = int(input("Place your bet amount: "))\nprint(f"Bet accepted: ${bet}")\n',
          hints=["Wrap the input in `while True:` and `break` when the bet is good.",
                 "Check `not bet.isdigit()` BEFORE converting with int().",
                 "Each failed check prints its message and uses `continue`."],
          tests=[T(stdin=["pizza", "500", "0", "10"],
                   expect=["Please enter a valid number", "Insufficient funds", "Bet must be greater than 0", "Bet accepted: $10"]),
                 T(stdin=["100"], expect=["Bet accepted: $100"], absent=["Insufficient"]),
                 T(stdin=["-5", "3.5", "7"], expect=["Please enter a valid number", "Please enter a valid number", "Bet accepted: $7"])],
          solution=r'''
              balance = 100

              while True:
                  bet = input("Place your bet amount: ")
                  if not bet.isdigit():
                      print("Please enter a valid number")
                      continue
                  bet = int(bet)
                  if bet > balance:
                      print("Insufficient funds")
                      continue
                  if bet <= 0:
                      print("Bet must be greater than 0")
                      continue
                  break

              print(f"Bet accepted: ${bet}")
          ''',
          explain="isdigit() guards int(): \"pizza\", \"-5\" and \"3.5\" all contain a non-digit. After converting, the range checks run in order. `continue` restarts the loop and `break` exits once nothing failed."),
        E("challenge", "The whole slot machine",
          objective="Combine the functions into the full game.",
          prompt="""
              Write the complete game from the video:

              - `spin_row()` returns a list of 3 random symbols from 🍒 🍉 🍋 🔔 ⭐ (use random.choice)
              - main(): start at $100, loop while the balance is above 0, validate the bet as in the problem
                exercise, subtract it, spin, print the row, then print `You won $100` or
                `Sorry you lost this round` and add the payout
              - ask `Do you want to spin again? (Y/N): ` and stop unless the answer is y or Y
              - finish with `Game over! Your final balance is $190`

              The tests fix random.choice so the spins are predictable.
          """,
          example_in="10, N  (with three bells)", example_out="You won $100\nGame over! Your final balance is $190",
          starter=r'''
              import random


              def spin_row():
                  pass


              def print_row(row):
                  print(" | ".join(row))


              def get_payout(row, bet):
                  if row[0] == row[1] == row[2]:
                      return bet * {"🍒": 3, "🍉": 4, "🍋": 5, "🔔": 10, "⭐": 20}[row[0]]
                  return 0


              def main():
                  balance = 100
                  # your game loop here


              if __name__ == "__main__":
                  main()
          ''',
          hints=["spin_row: `return [random.choice(symbols) for _ in range(3)]`.",
                 "Loop: `while balance > 0:` → bet checks (continue) → `balance -= bet` → row = spin_row() → print_row(row) → payout.",
                 "play_again = input(...).upper(); `if play_again != \"Y\": break`. After the loop print the final balance."],
          tests=[T(stdin=["10", "N"], rand={"choice": ["🔔"]},
                   expect=["You won $100", "Game over! Your final balance is $190"], name="three bells pay 10x"),
                 T(stdin=["10", "y", "20", "n"], rand={"choice": ["🍒", "🍋", "⭐"]},
                   expect=["Sorry you lost this round", "Sorry you lost this round", "Game over! Your final balance is $70"],
                   name="two losing spins, lowercase y continues"),
                 T(stdin=["pizza", "100", "n"], rand={"choice": ["🍒", "🍋", "⭐"]},
                   expect=["Please enter a valid number", "Game over! Your final balance is $0"], name="invalid bet, then all-in"),
                 T(stdin=["1", "n"], rand={"choice": ["⭐"]}, check='spin_row() == ["⭐", "⭐", "⭐"]', name="spin_row uses random.choice 3 times")],
          solution=SLOT_SOLUTION,
          explain="Each function does one job, and main() is the game loop that connects them: validate → pay → spin → show → pay out → ask again. Because spin_row only calls random.choice, a test can control the outcome, which is why separating randomness from logic makes code testable."),
    ],
)

# ---------------------------------------------------------------- 046
HANGMAN_SOLUTION = r'''
    import random

    words = ("apple", "orange", "banana", "coconut", "pineapple")

    hangman_art = {0: ("   ",
                       "   ",
                       "   "),
                   1: (" o ",
                       "   ",
                       "   "),
                   2: (" o ",
                       " | ",
                       "   "),
                   3: (" o ",
                       "/| ",
                       "   "),
                   4: (" o ",
                       "/|\\",
                       "   "),
                   5: (" o ",
                       "/|\\",
                       "/  "),
                   6: (" o ",
                       "/|\\",
                       "/ \\")}


    def display_man(wrong_guesses):
        print("**********")
        for line in hangman_art[wrong_guesses]:
            print(line)
        print("**********")


    def display_hint(hint):
        print(" ".join(hint))


    def display_answer(answer):
        print(" ".join(answer))


    def main():
        answer = random.choice(words)
        hint = ["_"] * len(answer)
        wrong_guesses = 0
        guessed_letters = set()
        is_running = True

        while is_running:
            display_man(wrong_guesses)
            display_hint(hint)
            guess = input("Enter a letter: ").lower()

            if len(guess) != 1 or not guess.isalpha():
                print("Invalid input")
                continue

            if guess in guessed_letters:
                print(f"{guess} is already guessed")
                continue

            guessed_letters.add(guess)

            if guess in answer:
                for i in range(len(answer)):
                    if answer[i] == guess:
                        hint[i] = guess
            else:
                wrong_guesses += 1

            if "_" not in hint:
                display_man(wrong_guesses)
                display_answer(answer)
                print("YOU WIN!")
                is_running = False
            elif wrong_guesses >= len(hangman_art) - 1:
                display_man(wrong_guesses)
                display_answer(answer)
                print("YOU LOSE!")
                is_running = False


    if __name__ == "__main__":
        main()
'''

lesson(
    46,
    summary="""
        A project video: hangman. The data comes first: a collection of words (fruit) and a dictionary
        `hangman_art` whose keys 0–6 are the number of wrong guesses and whose values are tuples of three
        strings of ASCII art (a backslash has to be written as `\\\\` inside a string). Then the skeleton:
        display_man(wrong_guesses), display_hint(hint), display_answer(answer) and main() under the __name__
        guard. main() picks the answer with random.choice, builds the hint as `["_"] * len(answer)`, and
        tracks wrong_guesses, a set of guessed_letters and an is_running flag. Each guess is lower-cased and
        validated (exactly one letter: `len(guess) != 1 or not guess.isalpha()`), rejected if already guessed,
        then either revealed at every matching index (`for i in range(len(answer))`) or counted as wrong.
        No "_" left in the hint means a win; `wrong_guesses >= len(hangman_art) - 1` (6) means a loss. Finally
        the words move into a separate file, words_list.py, imported with `from words_list import words`.
    """,
    objectives=[
        "Store game data in a dictionary of tuples and print it with a loop",
        "Build a hint with list repetition and update it by index",
        "Validate a guess with len() and isalpha() and track guesses in a set",
        "Detect win and lose conditions to end a game loop",
        "Move data into its own module and import it",
    ],
    why="""
        Hangman is a complete state machine: data (answer, hint, guesses) changes on every turn, and the
        program decides each round whether the game continues. Learning to keep that state consistent is
        the foundation for every interactive program, from games to web apps.
    """,
    terms=["ASCII art", "escape sequence", "list repetition", "isalpha()", "set.add()", "win condition", "module"],
    concepts=[
        C("Data first", "`hangman_art` maps the number of wrong guesses (0–6) to a tuple of three text rows. `display_man` just loops over `hangman_art[wrong_guesses]` and prints each row."),
        C("Backslashes", "In a string, `\\` starts an escape sequence (like `\\n`). To print one backslash, write two: `\"/|\\\\\"` prints `/|\\`."),
        C("The hint", "`[\"_\"] * len(answer)` repeats the list, giving one underscore per letter. A correct guess replaces the underscore at every index where `answer[i] == guess`. `\" \".join(hint)` displays it."),
        C("Validating a guess", "Reject anything that isn't exactly one letter (`len(guess) != 1 or not guess.isalpha()`) and anything already in the `guessed_letters` set. `continue` asks again without counting it."),
        C("Ending the game", "Win: `\"_\" not in hint`. Lose: wrong_guesses reached 6, the last key of the art (`len(hangman_art) - 1`). Either way set `is_running = False`."),
        C("Words in their own file", "Put `words = (...)` in words_list.py and write `from words_list import words` in the game. Bigger word lists don't clutter the game code."),
    ],
    examples=[
        X("Building and revealing the hint", r'''
            answer = "banana"
            hint = ["_"] * len(answer)
            print(" ".join(hint))

            guess = "a"
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess

            print(" ".join(hint))
        ''', "The loop checks every position, so all three a's are revealed at once."),
        X("ASCII art from a dictionary", r'''
            hangman_art = {4: (" o ",
                               "/|\\",
                               "   ")}

            for line in hangman_art[4]:
                print(line)
        ''', "`\\\\` in the source becomes a single backslash in the output."),
        X("The complete game", HANGMAN_SOLUTION,
          "The sample input plays one game; the answer is random, so the result varies. Run it yourself to play properly.",
          stdin=["a", "e", "o", "n", "p", "l", "c", "i", "r", "g", "t", "u", "b"]),
    ],
    syntax=[
        S('["_"] * len(answer)', "One underscore per letter"),
        S('" ".join(hint)', "Show the hint with spaces"),
        S("hint[i] = guess", "Reveal a letter at index i"),
        S("guess.isalpha()", "Is it made only of letters?"),
        S("guessed_letters = set()", "An empty set (not {}, which is a dict)"),
        S("guessed_letters.add(guess)", "Remember a guess"),
        S("from words_list import words", "Import a name from your own module"),
    ],
    mistakes=[
        M("Creating an empty set with {}.", "`{}` is an empty dictionary. Use `set()`."),
        M("A single backslash in the art.", "\"/|\\\" is an unterminated or escaped string. Write \"/|\\\\\"."),
        M("Revealing only the first match.", "`answer.index(guess)` finds one position. Loop over every index so repeated letters are all shown."),
        M("Counting repeated or invalid guesses as wrong.", "Validate and check guessed_letters first, then `continue` before updating the game."),
        M("Using random.choice on a set of words.", "random.choice needs a sequence it can index. A set raises TypeError: use a tuple or list (or random.choice(list(words)))."),
    ],
    accuracy=[
        "random.choice picks by position, so it works on lists, tuples and strings but raises TypeError for a set. Keep word collections as tuples or lists.",
        "`or` evaluates left to right and stops at the first True (short-circuit evaluation), so for \"pizza\" Python never even calls isalpha().",
        "Store each guess in lowercase (`.lower()`) and keep the words lowercase too, or a capital letter will count as a wrong guess.",
    ],
    guided=[
        G("Reveal every position where the guess matches. Expected output: `_ o _ o _ _ _`.",
          'answer = "coconut"\nhint = ["_"] * len(answer)\nguess = "o"\n\nfor i in range(___(answer)):\n    if answer[i] == ___:\n        hint[i] = guess\n\nprint(" ".join(hint))',
          'answer = "coconut"\nhint = ["_"] * len(answer)\nguess = "o"\n\nfor i in range(len(answer)):\n    if answer[i] == guess:\n        hint[i] = guess\n\nprint(" ".join(hint))',
          "Loop over every index of the answer and compare that letter to the guess."),
    ],
    check=[
        Q("predict", "What is printed?", "_ _ _", 'print(" ".join(["_"] * 3))'),
        Q("predict", "What is printed?", "/|\\", 'print("/|\\\\")'),
        Q("debug", "This crashes with AttributeError on add. Why?", "{} creates an empty dictionary, which has no add(). Use set().",
          'guessed = {}\nguessed.add("a")'),
    ],
    takeaways=[
        "Model the data first (words, art, hint), then write functions that display it.",
        "A list of underscores plus index assignment is an easy, visible game state.",
        "Validate input, remember guesses in a set, and only then update the state.",
        "Each turn: check the win, then the loss, and stop the loop when either happens.",
    ],
    cards=[
        Card("predict", "What is printed?", "_ a _ a _ a", 'answer = "banana"\nhint = ["_"] * 6\nfor i in range(len(answer)):\n    if answer[i] == "a":\n        hint[i] = "a"\nprint(" ".join(hint))'),
        Card("predict", "What is printed?", "False\nFalse\nTrue", 'print("ab".isalpha() and len("ab") == 1)\nprint("1".isalpha())\nprint("q".isalpha())'),
        Card("syntax", "Create an empty set called guessed.", "guessed = set()"),
        Card("debug", "The word 'banana' only reveals one a. Why?", "index() returns the first match only. Loop over every index and replace each match.",
             'i = answer.index(guess)\nhint[i] = guess'),
        Card("explain", "Why does the lose check use `len(hangman_art) - 1`?", "The art has keys 0 to 6 (7 entries). The last picture, 6, is the full figure, so 7 - 1 = 6 wrong guesses ends the game. It also keeps working if you add more pictures."),
        Card("apply", "How do you check that the player has guessed every letter?", 'if "_" not in hint:  # no underscores left'),
    ],
    exercises=[
        E("beginner", "Show the blanks",
          objective="Build the hint with list repetition and display it with join().",
          prompt="""
              Ask for a word. Create `hint`, a list with one `"_"` per letter, and print it with spaces:
              `banana` → `_ _ _ _ _ _`
          """,
          example_in="apple", example_out="_ _ _ _ _",
          starter='answer = input("Secret word: ")\nhint = []\nprint(hint)\n',
          hints=['A list times a number repeats it: ["_"] * 3 is ["_", "_", "_"].',
                 'hint = ["_"] * len(answer)',
                 'print(" ".join(hint))'],
          tests=[T(stdin=["apple"], expect=["_ _ _ _ _"], absent=["["], check="hint == ['_'] * 5"),
                 T(stdin=["banana"], expect=["_ _ _ _ _ _"], check="hint == ['_'] * 6")],
          solution='answer = input("Secret word: ")\nhint = ["_"] * len(answer)\nprint(" ".join(hint))',
          explain="Repeating a one-element list makes a list of the right length that we can later change item by item; join() displays it without brackets or quotes."),
        E("intermediate", "Reveal the letters",
          objective="Update a list in place at every matching index.",
          prompt="""
              Write `reveal(answer, hint, guess)`: replace the `"_"` in `hint` at **every** index where
              `answer` has `guess`, and return True if the guess was found, otherwise False.
          """,
          example_in='reveal("banana", hint, "a")', example_out="_ a _ a _ a",
          starter=r'''
              def reveal(answer, hint, guess):
                  pass


              answer = "banana"
              hint = ["_"] * len(answer)
              found_a = reveal(answer, hint, "a")
              found_q = reveal(answer, hint, "q")
              print(" ".join(hint))
          ''',
          hints=["`for i in range(len(answer)):` visits every index.",
                 "`if answer[i] == guess: hint[i] = guess`.",
                 "After the loop, `return guess in answer`."],
          tests=[T(expect=["_ a _ a _ a"]),
                 T(check="found_a is True and found_q is False", name="returns True / False"),
                 T(check="hint == ['_', 'a', '_', 'a', '_', 'a']", name="hint updated in place"),
                 T(check="reveal('apple', ['_'] * 5, 'p') is True")],
          solution=r'''
              def reveal(answer, hint, guess):
                  for i in range(len(answer)):
                      if answer[i] == guess:
                          hint[i] = guess
                  return guess in answer


              answer = "banana"
              hint = ["_"] * len(answer)
              found_a = reveal(answer, hint, "a")
              found_q = reveal(answer, hint, "q")
              print(" ".join(hint))
          ''',
          explain="Lists are mutable, so changing hint[i] inside the function changes the caller's list too; nothing needs to be returned for that. The Boolean return tells the game whether to count a wrong guess."),
        E("problem", "Validate a guess",
          objective="Decide whether a guess counts, using len(), isalpha() and a set.",
          prompt="""
              Write `validate_guess(guess, guessed)` that returns:
              - `"invalid"` if the guess isn't exactly one letter
              - `"repeat"` if it's already in the set `guessed`
              - `"ok"` otherwise, **and** adds it to `guessed`
          """,
          example_in='validate_guess("pizza", set())', example_out="invalid",
          starter=r'''
              def validate_guess(guess, guessed):
                  return "ok"


              guessed = set()
              first = validate_guess("e", guessed)
              second = validate_guess("e", guessed)
          ''',
          hints=["Check the length and isalpha() first: `if len(guess) != 1 or not guess.isalpha():`.",
                 "Then `if guess in guessed: return \"repeat\"`.",
                 "Before returning \"ok\", call guessed.add(guess)."],
          tests=[T(check="validate_guess('pizza', set()) == 'invalid'", name="whole word"),
                 T(check="validate_guess('1', set()) == 'invalid'", name="digit"),
                 T(check="validate_guess('', set()) == 'invalid'", name="empty input"),
                 T(check="validate_guess('a', {'a'}) == 'repeat'"),
                 T(check="first == 'ok' and second == 'repeat' and guessed == {'e'}", name="ok guesses are remembered")],
          solution=r'''
              def validate_guess(guess, guessed):
                  if len(guess) != 1 or not guess.isalpha():
                      return "invalid"
                  if guess in guessed:
                      return "repeat"
                  guessed.add(guess)
                  return "ok"


              guessed = set()
              first = validate_guess("e", guessed)
              second = validate_guess("e", guessed)
          ''',
          explain="The order matters: an invalid guess must never be stored, so validation comes first. A set is ideal for 'have I seen this?' because membership checks are fast and duplicates are impossible."),
        E("challenge", "Play hangman",
          objective="Build the complete game loop with win and lose conditions.",
          prompt="""
              Write the full game (the ASCII art is optional). Pick the answer with
              `random.choice(words)`, then repeatedly show the hint and ask `Enter a letter: `.

              - lowercase the guess; reject non-single-letters with `Invalid input`
              - repeated letters: `a is already guessed` (not counted as wrong)
              - when every letter is found: print the answer spaced out (`a p p l e`) and `YOU WIN!`
              - after 6 wrong guesses: print the answer the same way and `YOU LOSE!`

              The tests make random.choice return "apple".
          """,
          example_in="a, q, p, l, e", example_out="...\na p p l e\nYOU WIN!",
          starter=r'''
              import random

              words = ("apple", "orange", "banana", "coconut", "pineapple")


              def main():
                  answer = random.choice(words)
                  hint = ["_"] * len(answer)
                  # your game loop here


              if __name__ == "__main__":
                  main()
          ''',
          hints=["State: wrong_guesses = 0, guessed_letters = set(), is_running = True; then `while is_running:`.",
                 "Per turn: print the hint, read and validate the guess (continue on problems), add it to the set, reveal or count a wrong guess.",
                 'After updating: `if "_" not in hint:` → win; `elif wrong_guesses >= 6:` → lose. Print " ".join(answer) and stop the loop.'],
          tests=[T(stdin=["a", "q", "p", "l", "e"], rand={"choice": ["apple"]},
                   expect=["a p p l e", "YOU WIN!"], absent=["YOU LOSE!"], name="win with one wrong guess"),
                 T(stdin=["q", "z", "x", "w", "v", "u"], rand={"choice": ["apple"]},
                   expect=["a p p l e", "YOU LOSE!"], absent=["YOU WIN!"], name="six wrong guesses lose"),
                 T(stdin=["pizza", "1", "a", "a", "p", "l", "e"], rand={"choice": ["apple"]},
                   expect=["Invalid input", "Invalid input", "a is already guessed", "YOU WIN!"], name="validation"),
                 T(stdin=["A", "P", "L", "E"], rand={"choice": ["apple"]}, expect=["YOU WIN!"], name="uppercase guesses"),
                 T(stdin=["q", "z", "x", "w", "v", "q", "a", "p", "l", "e"], rand={"choice": ["apple"]},
                   expect=["q is already guessed", "YOU WIN!"], absent=["YOU LOSE!"], name="5 wrong + a repeat is not a loss")],
          solution=HANGMAN_SOLUTION,
          explain="The loop body is: show state → read → validate (continue) → remember → update → check win/loss. A repeated wrong letter must not cost a life, which is why the set check comes before the update. Win is checked first so a last correct letter always wins."),
    ],
)
