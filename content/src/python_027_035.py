from dsl import lesson, C, X, S, M, G, Q, Card, T, E

# ---------------------------------------------------------------- 027
lesson(
    27,
    summary="""
        The random module: help(random), random.randint(1, 6) for a die (and 1–20 for a D&D
        die, or between variables low and high), random.random() for a float between 0 and 1,
        random.choice(options) to pick from a sequence, random.shuffle(cards) to shuffle a list
        in place. Exercise: a number-guessing loop with 'too low' / 'too high' hints and a
        guess counter.
    """,
    objectives=[
        "Generate random integers and floats",
        "Pick a random element and shuffle a list",
        "Remember that randint includes BOTH ends",
        "Build a loop that reacts to random values",
    ],
    why="""
        Games, simulations, sampling data, shuffling training examples in machine learning and
        generating test data all depend on randomness.
    """,
    concepts=[
        C("random.randint(a, b)", "A random integer from a to b INCLUSIVE (unlike range)."),
        C("random.random()", "A random float in [0.0, 1.0)."),
        C("random.choice(seq)", "One random element of a non-empty sequence."),
        C("random.shuffle(lst)", "Shuffles a list in place; returns None. Doesn't work on tuples or strings (immutable)."),
        C("Pseudo-random", "These numbers come from a deterministic algorithm. Fine for games, NOT for passwords/keys (use the secrets module)."),
    ],
    examples=[
        X("Random tools", '''
            import random
            low, high = 1, 100
            print(random.randint(1, 6))
            print(random.randint(low, high))
            print(random.random())
            options = ("rock", "paper", "scissors")
            print(random.choice(options))
            cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
            random.shuffle(cards)
            print(cards)
        ''', "Run it several times — the output changes."),
        X("Guessing loop", '''
            import random
            low, high = 1, 100
            number = random.randint(low, high)
            guesses = 0
            while True:
                guess = int(input(f"Enter a number between ({low} - {high}): "))
                guesses += 1
                if guess < number:
                    print(f"{guess} is too low")
                elif guess > number:
                    print(f"{guess} is too high")
                else:
                    print(f"{guess} is correct!")
                    break
            print(f"This round took you {guesses} guesses")
        ''', "Binary search (halving the range) finds any number 1–100 in at most 7 guesses.", stdin=[str(i) for i in range(1, 101)]),
    ],
    syntax=[S("import random", "Load the module"), S("random.randint(a, b)", "Integer a..b inclusive"), S("random.random()", "Float 0..1"),
            S("random.choice(seq)", "Random element"), S("random.shuffle(lst)", "Shuffle in place")],
    mistakes=[
        M("Assuming randint excludes the end like range.", "randint(1, 6) can return 6."),
        M("cards = random.shuffle(cards)", "shuffle returns None; just call random.shuffle(cards)."),
        M("Shuffling a tuple.", "Tuples are immutable — convert to a list first."),
        M("Using random for security.", "Use the secrets module for tokens and passwords."),
    ],
    accuracy=["The random module is a pseudo-random generator (Mersenne Twister): predictable if its state is known. That matters later in the cybersecurity phase."],
    guided=[G("Simulate rolling two dice and print their sum.", 'import random\ndie1 = random.___(1, 6)\ndie2 = random.___(1, 6)\nprint(die1 + die2)',
              'import random\ndie1 = random.randint(1, 6)\ndie2 = random.randint(1, 6)\nprint(die1 + die2)', "randint includes both ends.")],
    check=[
        Q("concept", "Can random.randint(1, 6) return 6? Can range(1, 6) contain 6?", "Yes; no. randint is inclusive, range's stop is exclusive."),
        Q("predict", "What is printed?", "None", 'import random\nprint(random.shuffle([1, 2, 3]))'),
        Q("concept", "Why shouldn't you generate passwords with random?", "It's pseudo-random and predictable; secrets uses a cryptographically secure source."),
    ],
    takeaways=["randint is inclusive at both ends.", "choice picks, shuffle reorders in place (returns None).", "random is for games/simulations, secrets for security."],
    cards=[
        Card("concept", "What range of values can random.randint(1, 20) return?", "1 to 20 inclusive."),
        Card("debug", "Why is cards None?", "random.shuffle shuffles in place and returns None.", "cards = random.shuffle(cards)"),
        Card("syntax", "Pick a random element from options.", "random.choice(options)"),
        Card("concept", "Is Python's random module safe for generating passwords?", "No — it's predictable pseudo-randomness. Use secrets."),
        Card("apply", "Simulate a coin flip.", 'random.choice(("heads", "tails"))  or  random.randint(0, 1)'),
    ],
    exercises=[
        E("beginner", "Dice roll",
          objective="Use randint with variables.",
          prompt="Ask how many sides the die has and print `You rolled <n>` where n is random between 1 and sides (inclusive). Store the roll in a variable named roll.",
          example_in="20", example_out="You rolled 16",
          starter="import random\n", hints=["sides = int(input(...))", "random.randint(1, sides)", 'print(f"You rolled {roll}")'],
          tests=[T(stdin=["20"], expect=["You rolled 16"], rand={"randint": [16]}),
                 T(stdin=["6"], check="1 <= roll <= 6", name="roll stored in variable `roll` is in range")],
          solution='import random\nsides = int(input("Sides: "))\nroll = random.randint(1, sides)\nprint(f"You rolled {roll}")',
          explain="randint's upper bound is inclusive, so randint(1, sides) can produce every face. (The first test pins randint to 16 so the output is predictable; the second runs real randomness and checks the range — store your roll in a variable named roll.)"),
        E("intermediate", "Guess the number",
          objective="React to a random secret in a loop.",
          prompt="""
              Pick a secret with random.randint(1, 100). Loop: read a guess, print `Too low`,
              `Too high`, or `Correct!` (then stop). Finally print `Guesses: <n>`.
          """,
          example_in="50\n25\n37", example_out="Too high\nToo low\nCorrect!\nGuesses: 3",
          starter="import random\n", hints=["while True with a break on correct.", "Count every guess.", "Print the count after the loop."],
          tests=[T(stdin=["50", "25", "37"], expect=["Too high", "Too low", "Correct!", "Guesses: 3"], rand={"randint": [37]}),
                 T(stdin=["99"], expect=["Correct!", "Guesses: 1"], rand={"randint": [99]})],
          solution='import random\nsecret = random.randint(1, 100)\nguesses = 0\nwhile True:\n    guess = int(input("Guess: "))\n    guesses += 1\n    if guess < secret:\n        print("Too low")\n    elif guess > secret:\n        print("Too high")\n    else:\n        print("Correct!")\n        break\nprint(f"Guesses: {guesses}")',
          explain="The counter increases on every guess including the correct one, which is why it's incremented before the comparisons."),
        E("problem", "Shuffle a deck",
          objective="Shuffle a list and deal from it.",
          prompt="""
              Build the list ["2", ..., "10", "J", "Q", "K", "A"] (13 cards), shuffle it, then deal
              the first 5 cards: print `Hand: <c1> <c2> <c3> <c4> <c5>` and `Left: 8`.
          """,
          example_in="(no input)", example_out="Hand: A K Q J 10\nLeft: 8",
          starter="import random\n", hints=["You can build 2–10 with a loop and str(n).", "random.shuffle(cards) — don't assign its result.", "hand = cards[:5]; remove them with cards = cards[5:]"],
          tests=[T(expect=["Hand: A K Q J 10", "Left: 8"], rand={"shuffle": "reverse"}),
                 T(check="len(cards) == 8", name="8 cards remain in `cards`")],
          solution='import random\ncards = []\nfor n in range(2, 11):\n    cards.append(str(n))\ncards += ["J", "Q", "K", "A"]\nrandom.shuffle(cards)\nhand = cards[:5]\ncards = cards[5:]\nprint("Hand:", " ".join(hand))\nprint(f"Left: {len(cards)}")',
          explain="Shuffling then slicing models dealing from the top of a deck. (The test replaces shuffle with 'reverse' so the hand is predictable.)"),
        E("challenge", "Monte Carlo π",
          objective="Use random floats to estimate a value statistically.",
          prompt="""
              Ask for n. Generate n random points (x, y) with random.random(). Count how many land
              inside the quarter circle (x*x + y*y <= 1). Print `Estimate: <4 * inside / n>`.
              With large n the estimate approaches π. Store the count in a variable named inside.
          """,
          example_in="100000", example_out="Estimate: 3.14…",
          starter="import random\n", hints=["Two random.random() calls per point.", "if x * x + y * y <= 1: inside += 1", "The quarter circle covers π/4 of the unit square."],
          tests=[T(stdin=["4"], expect=["Estimate: 2.0"], rand={"random": [0.1, 0.2, 0.9, 0.9, 0.5, 0.5, 0.99, 0.5]}),
                 T(stdin=["20000"], check="2.9 < 4 * inside / 20000 < 3.4", name="estimate close to pi with real randomness")],
          solution='import random\nn = int(input("Points: "))\ninside = 0\nfor i in range(n):\n    x = random.random()\n    y = random.random()\n    if x * x + y * y <= 1:\n        inside += 1\nprint(f"Estimate: {4 * inside / n}")',
          explain="The probability that a random point in the unit square lands in the quarter circle is (area of quarter circle)/(area of square) = π/4. Monte Carlo methods use randomness to estimate quantities — a technique used in ML and physics."),
    ],
)

# ---------------------------------------------------------------- 028
lesson(
    28,
    summary="""
        Number guessing game project: lowest_num = 1, highest_num = 100, answer =
        random.randint(lowest_num, highest_num), guesses = 0, is_running = True. While running:
        read a guess; if guess.isdigit() convert it and count it; reject out-of-range numbers;
        print 'Too low! Try again!' / 'Too high! Try again!'; when correct print the answer and
        number of guesses and set is_running = False. Non-digits print 'Invalid guess'.
    """,
    objectives=[
        "Validate that input is numeric before converting (isdigit)",
        "Control a game loop with a boolean flag",
        "Handle out-of-range values separately from wrong guesses",
    ],
    why="""
        A complete small game is the first time several concepts — input validation, random,
        loops, conditionals, counters — must work together. That integration is the real skill.
    """,
    concepts=[
        C("isdigit() before int()", "int(\"pizza\") crashes; checking guess.isdigit() first lets you reject it politely."),
        C("Boolean game flag", "while is_running: … is_running = False ends the game — easy to find, unlike a buried break."),
        C("Validation layers", "1) is it a number? 2) is it in range? 3) is it right?"),
    ],
    examples=[
        X("Number guessing game", '''
            import random

            lowest_num = 1
            highest_num = 100
            answer = random.randint(lowest_num, highest_num)
            guesses = 0
            is_running = True

            print("Python Number Guessing Game")
            print(f"Select a number between {lowest_num} and {highest_num}")

            while is_running:
                guess = input("Enter your guess: ")
                if guess.isdigit():
                    guess = int(guess)
                    guesses += 1
                    if guess < lowest_num or guess > highest_num:
                        print("That number is out of range")
                    elif guess < answer:
                        print("Too low! Try again!")
                    elif guess > answer:
                        print("Too high! Try again!")
                    else:
                        print(f"CORRECT! The answer was {answer}")
                        print(f"Number of guesses: {guesses}")
                        is_running = False
                else:
                    print("Invalid guess")
                    print(f"Please select a number between {lowest_num} and {highest_num}")
        ''', "Type 'pizza' and 1000 to see the validation.", stdin=["pizza", "1000"] + [str(i) for i in range(1, 101)]),
    ],
    syntax=[S("if s.isdigit(): n = int(s)", "Convert only if numeric"), S("while is_running: ... is_running = False", "Flag-controlled loop")],
    mistakes=[
        M("Calling int() before checking.", "int(\"pizza\") raises ValueError. Check isdigit() first."),
        M("Counting invalid input as a guess.", "Increment guesses only after the input is a valid number (decide whether out-of-range counts)."),
        M("isdigit() rejects negatives.", "\"-5\".isdigit() is False — fine here because the range starts at 1."),
    ],
    guided=[G("Only convert s to int if it's all digits; otherwise print `not a number`.", 's = "42"\nif s.___():\n    print(int(s) + 1)\nelse:\n    print("not a number")',
              's = "42"\nif s.isdigit():\n    print(int(s) + 1)\nelse:\n    print("not a number")', "Which string method checks for digits?")],
    check=[
        Q("predict", "What is printed?", "True False False", 'print("42".isdigit(), "4.2".isdigit(), "-4".isdigit())'),
        Q("concept", "Why might a boolean flag be clearer than while True + break in a long game loop?", "The exit condition has a name, and you can search for every place it's set."),
    ],
    takeaways=["Validate before converting.", "Flags make loop exits visible.", "Layer validation: type → range → logic."],
    cards=[
        Card("predict", "What is printed?", "False", 'print("3.5".isdigit())'),
        Card("debug", "This crashes when the user types 'abc'. Fix it.", "Check guess.isdigit() before int(guess).", 'guess = int(input("Guess: "))'),
        Card("concept", "Why use is_running = False instead of break?", "Readability: the loop condition documents what keeps it going, and every exit is easy to find."),
        Card("apply", "What's the maximum number of guesses needed for 1–100 with optimal play, and why?", "7 — each guess halves the remaining range (2^7 = 128 ≥ 100). This is binary search."),
    ],
    exercises=[
        E("beginner", "Validated guessing game",
          objective="Rebuild the game with validation.",
          prompt="""
              Secret = random.randint(1, 100). Loop with a boolean flag. For each input:
              non-digits → `Invalid guess`; outside 1–100 → `Out of range`; otherwise
              `Too low!`, `Too high!` or `CORRECT! The answer was <n>` then
              `Number of guesses: <count of valid in-range guesses>`.
          """,
          example_in="pizza\n500\n50\n75\n60", example_out="Invalid guess\nOut of range\nToo low!\nToo high!\nCORRECT! The answer was 60\nNumber of guesses: 3",
          starter="import random\n", hints=["if guess.isdigit(): ... else: print(\"Invalid guess\")", "Range check before comparing to the answer.", "Only count guesses that are in range."],
          tests=[T(stdin=["pizza", "500", "50", "75", "60"], expect=["Invalid guess", "Out of range", "Too low!", "Too high!", "CORRECT! The answer was 60", "Number of guesses: 3"], rand={"randint": [60]})],
          solution='import random\nanswer = random.randint(1, 100)\nguesses = 0\nis_running = True\nwhile is_running:\n    guess = input("Guess: ")\n    if not guess.isdigit():\n        print("Invalid guess")\n        continue\n    guess = int(guess)\n    if guess < 1 or guess > 100:\n        print("Out of range")\n        continue\n    guesses += 1\n    if guess < answer:\n        print("Too low!")\n    elif guess > answer:\n        print("Too high!")\n    else:\n        print(f"CORRECT! The answer was {answer}")\n        print(f"Number of guesses: {guesses}")\n        is_running = False',
          explain="continue skips the rest of the iteration for invalid input, keeping the happy path un-nested."),
        E("intermediate", "Limited attempts",
          objective="Add a second exit condition to the game loop.",
          prompt="Same game (1–100) but the player has at most 5 valid guesses. After 5 wrong guesses print `Out of guesses! The answer was <n>`.",
          example_in="10\n20\n30\n40\n50", example_out="Too low!\nToo low!\nToo low!\nToo low!\nToo low!\nOut of guesses! The answer was 77",
          starter="import random\n", hints=["Loop condition: while guesses < 5 and not won (or similar).", "After the loop, check whether the player won.", "Keep a `won` boolean."],
          tests=[T(stdin=["10", "20", "30", "40", "50"], expect=["Too low!", "Out of guesses! The answer was 77"], rand={"randint": [77]}),
                 T(stdin=["90", "77"], expect=["Too high!", "CORRECT! The answer was 77"], absent=["Out of guesses"], rand={"randint": [77]})],
          solution='import random\nanswer = random.randint(1, 100)\nguesses = 0\nwon = False\nwhile guesses < 5 and not won:\n    guess = input("Guess: ")\n    if not guess.isdigit():\n        print("Invalid guess")\n        continue\n    guess = int(guess)\n    guesses += 1\n    if guess < answer:\n        print("Too low!")\n    elif guess > answer:\n        print("Too high!")\n    else:\n        print(f"CORRECT! The answer was {answer}")\n        won = True\nif not won:\n    print(f"Out of guesses! The answer was {answer}")',
          explain="Two exit reasons (win or run out) are combined in the loop condition; a flag records which one happened."),
        E("problem", "Computer guesses YOUR number",
          objective="Invert the game: implement binary search.",
          prompt="""
              Think of a number 1–100. The computer guesses the middle of the remaining range
              (int((low + high) / 2)) and prints `Is it <g>?`. You answer `h` (too high),
              `l` (too low) or `c` (correct). On correct print `Got it in <n> guesses`.
          """,
          example_in="h\nl\nc", example_out="Is it 50?\nIs it 25?\nIs it 37?\nGot it in 3 guesses",
          starter="", hints=["Keep low = 1, high = 100.", "Too high → high = guess - 1. Too low → low = guess + 1.", "guess = int((low + high) / 2)"],
          tests=[T(stdin=["h", "l", "c"], expect=["Is it 50?", "Is it 25?", "Is it 37?", "Got it in 3 guesses"]),
                 T(stdin=["l", "l", "l", "l", "l", "l", "c"], expect=["Is it 75?", "Is it 100?", "Got it in 7 guesses"])],
          solution='low = 1\nhigh = 100\nguesses = 0\nwhile True:\n    guess = int((low + high) / 2)\n    guesses += 1\n    print(f"Is it {guess}?")\n    answer = input("h/l/c: ")\n    if answer == "h":\n        high = guess - 1\n    elif answer == "l":\n        low = guess + 1\n    else:\n        print(f"Got it in {guesses} guesses")\n        break',
          explain="Each answer throws away half the remaining range. This is binary search, a core algorithm in the CS phase: O(log n) guesses instead of up to n."),
        E("challenge", "Hot and cold",
          objective="Track state across iterations (previous guess).",
          prompt="""
              Secret 1–100. After the first guess print `Too low!`/`Too high!` as usual. From the
              second guess on, ALSO print `Warmer` if this guess is closer to the secret than the
              previous one, else `Colder`. On correct print `CORRECT!`.
          """,
          example_in="10\n50\n90\n70", example_out="Too low!\nToo low!\nWarmer\nToo high!\nColder\nCORRECT!",
          starter="import random\n", hints=["Distance = abs(guess - secret).", "Remember the previous distance in a variable (None before the first guess).", "Compare only when previous is not None."],
          tests=[T(stdin=["10", "50", "90", "70"], expect=["Too low!", "Too low!", "Warmer", "Too high!", "Colder", "CORRECT!"], rand={"randint": [70]})],
          solution='import random\nsecret = random.randint(1, 100)\nprevious = None\nwhile True:\n    guess = int(input("Guess: "))\n    if guess == secret:\n        print("CORRECT!")\n        break\n    print("Too low!" if guess < secret else "Too high!")\n    distance = abs(guess - secret)\n    if previous is not None:\n        print("Warmer" if distance < previous else "Colder")\n    previous = distance',
          explain="Comparing with the previous iteration requires remembering it in a variable updated at the end of each loop. None marks 'no previous value yet'."),
    ],
)

# ---------------------------------------------------------------- 029
lesson(
    29,
    summary="""
        Rock paper scissors: options tuple, the computer picks random.choice(options), the
        player's input is re-prompted with `while player not in options`, then win conditions:
        tie if equal, and three 'you win' cases using and (rock/scissors, paper/rock,
        scissors/paper), else 'you lose'. The whole game is wrapped in `while running:` and a
        'Play again? (y/n)' prompt sets running = False (shown both with a variable and inline
        with `if not input(...).lower() == "y"`).
    """,
    objectives=[
        "Validate a choice with `not in`",
        "Express game rules with and/or conditions",
        "Wrap a game in a play-again loop and reset state each round",
    ],
    why="""
        Encoding rules as conditions is the essence of programming business logic. Resetting
        state at the start of each round is a classic source of bugs in loops.
    """,
    concepts=[
        C("while choice not in options", "Keeps asking until the input is one of the valid options."),
        C("Win table", "Each winning pair is one `player == A and computer == B` clause."),
        C("Reset per round", "player and computer are re-assigned at the top of each game loop iteration."),
        C("Replay flag", "running = False when the player doesn't want to play again."),
    ],
    examples=[
        X("Rock paper scissors", '''
            import random

            options = ("rock", "paper", "scissors")
            running = True

            while running:
                player = None
                computer = random.choice(options)

                while player not in options:
                    player = input("Enter a choice (rock, paper, scissors): ")

                print(f"Player: {player}")
                print(f"Computer: {computer}")

                if player == computer:
                    print("It's a tie!")
                elif player == "rock" and computer == "scissors":
                    print("You win!")
                elif player == "paper" and computer == "rock":
                    print("You win!")
                elif player == "scissors" and computer == "paper":
                    print("You win!")
                else:
                    print("You lose!")

                if not input("Play again? (y/n): ").lower() == "y":
                    running = False

            print("Thanks for playing!")
        ''', "Try typing 'gun' — it's rejected.", stdin=["gun", "rock", "y", "paper", "n"]),
    ],
    syntax=[S("while x not in options:", "Re-prompt until valid"), S("random.choice(options)", "Computer's move"), S('if not input("again? ").lower() == "y":', "Inline replay check")],
    mistakes=[
        M("Forgetting to reset player = None each round.", "Then the validation loop is skipped in round 2 because player is still valid from round 1."),
        M("Writing the lose cases explicitly and missing one.", "List ties and wins; everything else is a loss (else)."),
        M("Case sensitivity: 'Rock' not in options.", "Lowercase the input first."),
    ],
    guided=[G("Print `You win!` if player beats computer with rock vs scissors or paper vs rock.", 'player, computer = "paper", "rock"\nif (player == "rock" ___ computer == "scissors") ___ (player == "paper" and computer == "rock"):\n    print("You win!")',
              'player, computer = "paper", "rock"\nif (player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock"):\n    print("You win!")', "Each pair is an and; the pairs are joined by or.")],
    check=[
        Q("predict", "What is printed?", "True", 'options = ("rock", "paper", "scissors")\nprint("gun" not in options)'),
        Q("concept", "Why is player set to None at the start of each round?", "So the `while player not in options` loop runs again and asks for a new choice."),
    ],
    takeaways=["`not in` + while = input validation against a set of options.", "Encode rules as and-pairs; let else catch the rest.", "Reset per-round state at the top of the game loop."],
    cards=[
        Card("debug", "Round 2 never asks for the player's choice. Why?", "player still holds the valid choice from round 1; reset player = None at the start of each round."),
        Card("concept", "Why only code the tie and win cases?", "With three outcomes, anything that isn't a tie or a win must be a loss, so else covers it."),
        Card("syntax", "Keep asking until choice is one of the options.", "while choice not in options:\n    choice = input(...)"),
        Card("apply", "How would you add 'lizard' and 'spock'?", "Add them to options and add the new winning pairs — a dict mapping each choice to what it beats scales better."),
    ],
    exercises=[
        E("beginner", "One round",
          objective="Implement validation and the win rules.",
          prompt="""
              computer = random.choice(("rock", "paper", "scissors")). Ask the player until they
              type a valid option (lowercase it). Print `Computer: <c>` then `It's a tie!`,
              `You win!` or `You lose!`.
          """,
          example_in="gun\nRock", example_out="Computer: scissors\nYou win!",
          starter="import random\noptions = (\"rock\", \"paper\", \"scissors\")\n", hints=["player = None before the validation loop.", "while player not in options:", "Three elif win clauses."],
          tests=[T(stdin=["gun", "Rock"], expect=["Computer: scissors", "You win!"], rand={"choice": ["scissors"]}),
                 T(stdin=["paper"], expect=["Computer: paper", "It's a tie!"], rand={"choice": ["paper"]}),
                 T(stdin=["scissors"], expect=["You lose!"], rand={"choice": ["rock"]})],
          solution='import random\noptions = ("rock", "paper", "scissors")\ncomputer = random.choice(options)\nplayer = None\nwhile player not in options:\n    player = input("Enter a choice: ").lower()\nprint(f"Computer: {computer}")\nif player == computer:\n    print("It\'s a tie!")\nelif player == "rock" and computer == "scissors":\n    print("You win!")\nelif player == "paper" and computer == "rock":\n    print("You win!")\nelif player == "scissors" and computer == "paper":\n    print("You win!")\nelse:\n    print("You lose!")',
          explain="The validation loop guarantees player is valid; then the tie and three win pairs are checked, and else handles all losses."),
        E("intermediate", "Best of N with replay",
          objective="Wrap a round in a play-again loop with a scoreboard.",
          prompt="""
              Play rounds until the player answers anything except y to `Play again?`. Track
              wins, losses and ties and print `Wins: <w> Losses: <l> Ties: <t>` at the end.
          """,
          example_in="rock\ny\nrock\ny\nrock\nn", example_out="Wins: 1 Losses: 1 Ties: 1",
          starter="import random\noptions = (\"rock\", \"paper\", \"scissors\")\n", hints=["Three counters before the outer loop.", "Reset player and computer at the top of each round.", "Ask `Play again?` at the bottom of the loop."],
          tests=[T(stdin=["rock", "y", "rock", "y", "rock", "n"], expect=["Wins: 1 Losses: 1 Ties: 1"], rand={"choice": ["scissors", "paper", "rock"]})],
          solution='import random\noptions = ("rock", "paper", "scissors")\nwins = losses = ties = 0\nrunning = True\nwhile running:\n    computer = random.choice(options)\n    player = None\n    while player not in options:\n        player = input("Choice: ").lower()\n    if player == computer:\n        ties += 1\n    elif (player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper"):\n        wins += 1\n    else:\n        losses += 1\n    if input("Play again? (y/n): ").lower() != "y":\n        running = False\nprint(f"Wins: {wins} Losses: {losses} Ties: {ties}")',
          explain="Per-round state (choices) is reset inside the loop; cumulative state (counters) lives outside it."),
        E("problem", "Rules as data",
          objective="Replace if-chains with a dictionary lookup.",
          prompt="""
              Use beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"} to decide one
              round: print `It's a tie!`, `You win!` or `You lose!`. No and-chains allowed.
          """,
          example_in="paper", example_out="You win!",
          starter='import random\nbeats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}\n', hints=["computer = random.choice(list(beats))", "You win if beats[player] == computer.", "Validate with `while player not in beats`."],
          tests=[T(stdin=["paper"], expect=["You win!"], rand={"choice": ["rock"]}), T(stdin=["rock"], expect=["You lose!"], rand={"choice": ["paper"]}),
                 T(stdin=["x", "rock"], expect=["It's a tie!"], rand={"choice": ["rock"]})],
          solution='import random\nbeats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}\ncomputer = random.choice(list(beats))\nplayer = None\nwhile player not in beats:\n    player = input("Choice: ").lower()\nif player == computer:\n    print("It\'s a tie!")\nelif beats[player] == computer:\n    print("You win!")\nelse:\n    print("You lose!")',
          explain="Encoding rules as data means adding a new move is one dictionary entry, not three new elif lines — a classic refactoring."),
        E("challenge", "Rock paper scissors lizard spock",
          objective="Extend the data model when one move beats several others.",
          prompt="""
              Moves: rock, paper, scissors, lizard, spock. Each beats two others:
              rock → scissors, lizard; paper → rock, spock; scissors → paper, lizard;
              lizard → spock, paper; spock → scissors, rock. Decide one round as before.
          """,
          example_in="spock", example_out="You win!",
          starter="import random\n", hints=["Values can be tuples: {\"rock\": (\"scissors\", \"lizard\"), ...}", "Win if computer in beats[player].", "Same tie / win / lose structure."],
          tests=[T(stdin=["spock"], expect=["You win!"], rand={"choice": ["rock"]}), T(stdin=["lizard"], expect=["You lose!"], rand={"choice": ["rock"]}),
                 T(stdin=["paper"], expect=["You win!"], rand={"choice": ["spock"]})],
          solution='import random\nbeats = {"rock": ("scissors", "lizard"), "paper": ("rock", "spock"), "scissors": ("paper", "lizard"), "lizard": ("spock", "paper"), "spock": ("scissors", "rock")}\ncomputer = random.choice(list(beats))\nplayer = None\nwhile player not in beats:\n    player = input("Choice: ").lower()\nif player == computer:\n    print("It\'s a tie!")\nelif computer in beats[player]:\n    print("You win!")\nelse:\n    print("You lose!")',
          explain="Making each value a tuple and testing membership with `in` scales the data-driven design without changing the decision logic."),
    ],
)

# ---------------------------------------------------------------- 030
lesson(
    30,
    summary="""
        Dice roller with ASCII art: Unicode box-drawing characters (┌ ─ ┐ │ └ ┘ ●) build die faces;
        dice_art is a dictionary mapping 1–6 to a tuple of 5 strings; roll random.randint(1, 6)
        num_of_dice times into a list, total the dice, and print the art vertically with nested
        loops (for each die, for each line) or horizontally (for each of the 5 lines, for each die,
        print(end="")).
    """,
    objectives=[
        "Store multi-line art as a dict of tuples",
        "Roll and total several dice",
        "Print the same data vertically or side by side with nested loops",
    ],
    why="""
        Rendering data as text is the same problem as rendering pixels: loop over rows, then over
        the things in each row. The horizontal printer forces you to think 'line by line across
        all dice' — a genuine perspective shift.
    """,
    concepts=[
        C("Dict of tuples", "dice_art[3] is a tuple of 5 strings — the 5 lines of the face showing 3."),
        C("Vertical printing", "for die in dice: for line in dice_art[die]: print(line)."),
        C("Horizontal printing", "for line in range(5): for die in dice: print(dice_art[die][line], end=\"\"); then print()."),
        C("Unicode", "Characters like ● and ┌ are ordinary string characters; '\\u25CF' is ●."),
    ],
    examples=[
        X("Dice roller", '''
            import random

            dice_art = {
                1: ("┌─────────┐", "│         │", "│    ●    │", "│         │", "└─────────┘"),
                2: ("┌─────────┐", "│  ●      │", "│         │", "│      ●  │", "└─────────┘"),
                3: ("┌─────────┐", "│  ●      │", "│    ●    │", "│      ●  │", "└─────────┘"),
                4: ("┌─────────┐", "│  ●   ●  │", "│         │", "│  ●   ●  │", "└─────────┘"),
                5: ("┌─────────┐", "│  ●   ●  │", "│    ●    │", "│  ●   ●  │", "└─────────┘"),
                6: ("┌─────────┐", "│  ●   ●  │", "│  ●   ●  │", "│  ●   ●  │", "└─────────┘"),
            }
            dice = []
            total = 0
            num_of_dice = int(input("How many dice?: "))

            for die in range(num_of_dice):
                dice.append(random.randint(1, 6))

            for line in range(5):
                for die in dice:
                    print(dice_art.get(die)[line], end="")
                print()

            for die in dice:
                total += die
            print(f"total: {total}")
        ''', "Horizontal version: line 0 of every die, then line 1 of every die…", stdin=["3"]),
    ],
    syntax=[S("art[n][i]", "Line i of face n"), S("for line in range(5):\\n    for die in dice:", "Side-by-side printing"), S('"\\u25CF"', "Unicode escape for ●")],
    mistakes=[
        M("Using the loop counter as the die value.", "In `for die in range(num_of_dice)` die is 0,1,2…, not the rolled value — index dice[die] or loop over dice directly."),
        M("Forgetting end=\"\" in the horizontal printer.", "Each fragment then lands on its own line."),
    ],
    guided=[G("Print two 3-line 'faces' side by side.", 'faces = {1: ("+-+", "|1|", "+-+"), 2: ("+-+", "|2|", "+-+")}\nrolls = [1, 2]\nfor line in range(___):\n    for r in rolls:\n        print(faces[r][___], end="")\n    print()',
              'faces = {1: ("+-+", "|1|", "+-+"), 2: ("+-+", "|2|", "+-+")}\nrolls = [1, 2]\nfor line in range(3):\n    for r in rolls:\n        print(faces[r][line], end="")\n    print()', "Outer loop over line numbers, inner over dice.")],
    check=[
        Q("predict", "What is printed?", "+-++-+\n|1||2|\n+-++-+", 'faces = {1: ("+-+", "|1|", "+-+"), 2: ("+-+", "|2|", "+-+")}\nfor line in range(3):\n    for r in [1, 2]:\n        print(faces[r][line], end="")\n    print()'),
        Q("concept", "Why does horizontal printing need the line loop on the OUTSIDE?", "The console prints top to bottom; you must finish line 0 for every die before you can print line 1."),
    ],
    takeaways=["Store art as data (dict → tuple of lines).", "Swap loop nesting to change the layout.", "Unicode characters are just strings."],
    cards=[
        Card("concept", "To print dice side by side, which loop is outer: dice or lines?", "Lines — print line 0 of every die, newline, then line 1 of every die, and so on."),
        Card("predict", "What is printed?", "ab\ncd", 'art = {1: ("a", "c"), 2: ("b", "d")}\nfor i in range(2):\n    for k in (1, 2):\n        print(art[k][i], end="")\n    print()'),
        Card("syntax", "Get line 2 of the face for the value 5 from dice_art.", "dice_art[5][2]  (or dice_art.get(5)[2])"),
        Card("apply", "How would you total the dice without a manual loop?", "sum(dice)"),
    ],
    exercises=[
        E("beginner", "Roll and total",
          objective="Roll several dice into a list and total them.",
          prompt="Ask how many dice. Roll each with random.randint(1, 6), print the list of rolls and `Total: <sum>`.",
          example_in="3", example_out="[4, 1, 6]\nTotal: 11",
          starter="import random\n", hints=["dice = [] then append in a for loop.", "Add them with a loop (or sum()).", "print(dice)"],
          tests=[T(stdin=["3"], expect=["[4, 1, 6]", "Total: 11"], rand={"randint": [4, 1, 6]}), T(stdin=["1"], expect=["[2]", "Total: 2"], rand={"randint": [2]})],
          solution='import random\nn = int(input("How many dice?: "))\ndice = []\nfor i in range(n):\n    dice.append(random.randint(1, 6))\ntotal = 0\nfor die in dice:\n    total += die\nprint(dice)\nprint(f"Total: {total}")',
          explain="Collect first, then summarise — the same shape as the shopping cart."),
        E("intermediate", "Text dice, side by side",
          objective="Print stored art horizontally.",
          prompt="""
              Use faces = {1: ("[ ]", "[1]", "[ ]"), 2: ("[ ]", "[2]", "[ ]"), 3: ("[ ]", "[3]", "[ ]"),
              4: ("[ ]", "[4]", "[ ]"), 5: ("[ ]", "[5]", "[ ]"), 6: ("[ ]", "[6]", "[ ]")}.
              Roll n dice and print their 3 lines side by side (no separator), then `Total: <sum>`.
          """,
          example_in="2", example_out="[ ][ ]\n[3][5]\n[ ][ ]\nTotal: 8",
          starter='import random\nfaces = {n: ("[ ]", f"[{n}]", "[ ]") for n in range(1, 7)}\n', hints=["Outer loop: for line in range(3)", "Inner loop: for die in dice", 'print(faces[die][line], end="")'],
          tests=[T(stdin=["2"], expect=["[ ][ ]\n[3][5]\n[ ][ ]\n", "Total: 8"], rand={"randint": [3, 5]})],
          solution='import random\nfaces = {n: ("[ ]", f"[{n}]", "[ ]") for n in range(1, 7)}\nn = int(input("Dice: "))\ndice = []\nfor i in range(n):\n    dice.append(random.randint(1, 6))\nfor line in range(3):\n    for die in dice:\n        print(faces[die][line], end="")\n    print()\nprint(f"Total: {sum(dice)}")',
          explain="The outer loop walks the art's lines; the inner loop places each die's fragment of that line next to the others."),
        E("problem", "Roll statistics",
          objective="Count outcomes with a dictionary.",
          prompt="""
              Ask for n, roll one die n times and count each face in a dict. Print `<face>: <count>`
              for faces 1–6 in order (0 if never rolled).
          """,
          example_in="5", example_out="1: 0\n2: 2\n3: 0\n4: 0\n5: 1\n6: 2",
          starter="import random\n", hints=["counts = {1: 0, 2: 0, ...} or use get(face, 0).", "for face in range(1, 7): print(...)", "counts[roll] += 1"],
          tests=[T(stdin=["5"], expect=["1: 0", "2: 2", "3: 0", "4: 0", "5: 1", "6: 2"], rand={"randint": [2, 6, 5, 2, 6]}),
                 T(stdin=["600"], check="sum(counts.values()) == 600", name="counts add up to n (dict named counts)")],
          solution='import random\nn = int(input("Rolls: "))\ncounts = {}\nfor face in range(1, 7):\n    counts[face] = 0\nfor i in range(n):\n    counts[random.randint(1, 6)] += 1\nfor face in range(1, 7):\n    print(f"{face}: {counts[face]}")',
          explain="Pre-filling the dict with zeros guarantees every face prints, even unrolled ones. Over many rolls each face approaches n/6 — the law of large numbers."),
        E("challenge", "Yahtzee check",
          objective="Analyse a roll for patterns.",
          prompt="""
              Roll 5 dice. Print the list, then exactly one of: `Yahtzee!` (all five equal),
              `Four of a kind`, `Three of a kind`, or `Nothing special`.
          """,
          example_in="(no input)", example_out="[3, 3, 5, 3, 1]\nThree of a kind",
          starter="import random\n", hints=["Count each value (dict or list.count).", "Find the highest count.", "max(dice.count(v) for v in dice) — or a loop keeping the best count."],
          tests=[T(expect=["[3, 3, 5, 3, 1]", "Three of a kind"], rand={"randint": [3, 3, 5, 3, 1]}), T(expect=["Yahtzee!"], rand={"randint": [6]}),
                 T(expect=["Four of a kind"], rand={"randint": [2, 2, 2, 2, 4]}), T(expect=["Nothing special"], rand={"randint": [1, 2, 3, 4, 6]})],
          solution='import random\ndice = []\nfor i in range(5):\n    dice.append(random.randint(1, 6))\nprint(dice)\nbest = 0\nfor value in dice:\n    if dice.count(value) > best:\n        best = dice.count(value)\nif best == 5:\n    print("Yahtzee!")\nelif best == 4:\n    print("Four of a kind")\nelif best == 3:\n    print("Three of a kind")\nelse:\n    print("Nothing special")',
          explain="Reducing the roll to one number — the largest group size — turns several pattern checks into a simple if/elif chain."),
    ],
)

# ---------------------------------------------------------------- 031
lesson(
    31,
    summary="""
        Substitution-cipher encryption: chars = " " + string.punctuation + string.digits +
        string.ascii_letters, converted to a list; key = chars.copy() then random.shuffle(key).
        To encrypt, for each letter find chars.index(letter) and append key[index] to the cipher
        text; to decrypt, reverse it with key.index(letter) → chars[index]. (The video's author
        submitted it in an intro cybersecurity course.)
    """,
    objectives=[
        "Build a character set from the string module",
        "Create a random substitution key by copying and shuffling",
        "Encrypt and decrypt by mapping indexes between two lists",
        "Explain why a substitution cipher is NOT secure",
    ],
    why="""
        Encryption is a foundation of cybersecurity (Phase 4). Building a toy cipher shows the core
        idea — a reversible transformation controlled by a key — and, just as importantly, why
        naïve schemes are easy to break.
    """,
    concepts=[
        C("string constants", "string.punctuation, string.digits, string.ascii_letters are ready-made strings of characters."),
        C("list(chars)", "Turns a string into a list of single characters (so it can be shuffled)."),
        C("copy()", "key = chars.copy() makes a separate list; key = chars would be the SAME list."),
        C("Substitution cipher", "Each plaintext character is replaced by the key character at the same index."),
        C("Decryption", "The inverse mapping: find the index in key, read chars at that index."),
    ],
    examples=[
        X("Substitution cipher", '''
            import random
            import string

            chars = " " + string.punctuation + string.digits + string.ascii_letters
            chars = list(chars)
            key = chars.copy()
            random.shuffle(key)

            # ENCRYPT
            plain_text = input("Enter a message to encrypt: ")
            cipher_text = ""
            for letter in plain_text:
                index = chars.index(letter)
                cipher_text += key[index]
            print(f"original message : {plain_text}")
            print(f"encrypted message: {cipher_text}")

            # DECRYPT
            plain_text = ""
            for letter in cipher_text:
                index = key.index(letter)
                plain_text += chars[index]
            print(f"decrypted message: {plain_text}")
        ''', "The same key both encrypts and decrypts. Run twice: a new key each time.", stdin=["I like pizza"]),
    ],
    syntax=[S("import string", "Character-set constants"), S("key = chars.copy()", "Independent copy of a list"), S("chars.index(c) / key[i]", "Map a character through the key")],
    mistakes=[
        M("key = chars (no copy).", "Both names refer to ONE list; shuffling key shuffles chars too, and decryption breaks."),
        M("Characters not in chars (é, emoji, newline).", "chars.index raises ValueError. Extend chars or skip/handle unknown characters."),
        M("Believing this is secure.", "Each character always maps to the same substitute, so letter frequencies leak; it's breakable with frequency analysis."),
    ],
    accuracy=[
        "This is a learning toy, not real encryption: a simple substitution cipher is broken by frequency analysis, and random.shuffle isn't cryptographically secure. Real systems use vetted algorithms like AES (Phase 4: cryptography fundamentals).",
    ],
    guided=[G("Encrypt \"abc\" with a shifted key (each letter → the next one) to get \"bcd\".", 'chars = list("abcd")\nkey = list("bcda")\ncipher = ""\nfor letter in "abc":\n    cipher += key[chars.___(letter)]\nprint(cipher)',
              'chars = list("abcd")\nkey = list("bcda")\ncipher = ""\nfor letter in "abc":\n    cipher += key[chars.index(letter)]\nprint(cipher)', "Find the letter's position in chars, read key at that position.")],
    check=[
        Q("predict", "What is printed?", "['z', 'b'] ['z', 'b'] — b is the SAME list as a.", 'a = ["a", "b"]\nb = a\nb[0] = "z"\nprint(a, b)'),
        Q("concept", "Why can a substitution cipher be broken without the key?", "Each letter always maps to the same symbol, so the most common symbols correspond to the most common letters (frequency analysis)."),
    ],
    takeaways=["Cipher = reversible mapping controlled by a key.", "Use .copy() when you need an independent list.", "Toy ciphers teach the idea; real security needs real cryptography."],
    cards=[
        Card("debug", "Decryption gives garbage. Why?", "key = chars makes both names point to one list, so shuffling key also shuffles chars. Use key = chars.copy().", 'key = chars\nrandom.shuffle(key)'),
        Card("concept", "How do you decrypt a substitution cipher if you have the key?", "For each cipher character: i = key.index(c), plaintext char = chars[i]."),
        Card("concept", "Why is a simple substitution cipher insecure?", "It preserves letter frequencies and patterns, so frequency analysis recovers the mapping."),
        Card("predict", "What is printed?", "3", 'import string\nprint(string.digits.index("3"))'),
        Card("apply", "Name one change that would make this cipher *harder* (still not secure) to break.", "E.g. use different keys per position (a polyalphabetic cipher like Vigenère) — but use real crypto libraries for real security."),
    ],
    exercises=[
        E("beginner", "Caesar shift",
          objective="Encrypt by shifting positions in an alphabet.",
          prompt="""
              Using alphabet = string.ascii_lowercase, ask for a lowercase word and a shift. Replace
              each letter with the one `shift` places later, wrapping around (z+1 → a). Print it.
          """,
          example_in="xyz\n2", example_out="zab",
          starter="import string\nalphabet = string.ascii_lowercase\n", hints=["index = alphabet.index(letter)", "(index + shift) % 26 wraps around.", "Build the result with +="],
          tests=[T(stdin=["xyz", "2"], expect=["zab"]), T(stdin=["hello", "3"], expect=["khoor"]), T(stdin=["abc", "26"], expect=["abc"])],
          solution='import string\nalphabet = string.ascii_lowercase\nword = input("Word: ")\nshift = int(input("Shift: "))\nresult = ""\nfor letter in word:\n    index = alphabet.index(letter)\n    result += alphabet[(index + shift) % 26]\nprint(result)',
          explain="% 26 wraps indexes past z back to the start — modulus again, as in clocks. The Caesar cipher is a substitution cipher with a very predictable key."),
        E("intermediate", "Encrypt and decrypt",
          objective="Rebuild the video's cipher and prove the round trip.",
          prompt="""
              Build chars = list(" " + string.punctuation + string.digits + string.ascii_letters),
              key = chars.copy(), random.shuffle(key). Encrypt the input, print it, decrypt it,
              and print `Round trip OK` if the decrypted text equals the original.
              Keep your results in variables named cipher_text and decrypted.
          """,
          example_in="I like pizza", example_out="<scrambled>\nRound trip OK",
          starter="import random\nimport string\n", hints=["Encrypt: key[chars.index(letter)]", "Decrypt: chars[key.index(letter)]", "Compare decrypted == plain_text"],
          tests=[T(stdin=["I like pizza"], expect=["Round trip OK"], check='decrypted == "I like pizza" and cipher_text != "I like pizza"', rand={"shuffle": "reverse"}),
                 T(stdin=["Secret 123!"], expect=["Round trip OK"], check='decrypted == "Secret 123!"')],
          solution='import random\nimport string\nchars = list(" " + string.punctuation + string.digits + string.ascii_letters)\nkey = chars.copy()\nrandom.shuffle(key)\nplain_text = input("Message: ")\ncipher_text = ""\nfor letter in plain_text:\n    cipher_text += key[chars.index(letter)]\nprint(cipher_text)\ndecrypted = ""\nfor letter in cipher_text:\n    decrypted += chars[key.index(letter)]\nif decrypted == plain_text:\n    print("Round trip OK")',
          explain="Decryption is the inverse lookup. The second test uses a real random shuffle, so it only passes if your mapping is truly reversible."),
        E("problem", "Frequency analysis",
          objective="See why substitution ciphers leak information.",
          prompt="""
              Ask for a ciphertext. Count every character except spaces and print the 3 most common
              as `<char>: <count>` lines, most common first (ties: whichever appeared first).
          """,
          example_in="xyyzzz q", example_out="z: 3\ny: 2\nx: 1",
          starter="", hints=["Count with a dict (get(c, 0) + 1).", "Repeatedly find the max count, print it, then remove that key — 3 times.", "Skip spaces with continue."],
          tests=[T(stdin=["xyyzzz q"], expect=["z: 3", "y: 2", "x: 1"], absent=["q: 1"]), T(stdin=["aab"], expect=["a: 2", "b: 1"])],
          solution='text = input("Ciphertext: ")\ncounts = {}\nfor c in text:\n    if c == " ":\n        continue\n    counts[c] = counts.get(c, 0) + 1\nfor i in range(3):\n    if not counts:\n        break\n    best = None\n    for c, n in counts.items():\n        if best is None or n > counts[best]:\n            best = c\n    print(f"{best}: {counts[best]}")\n    counts.pop(best)',
          explain="In English, e, t and a are the most common letters. If the cipher maps letters one-to-one, its most frequent symbols probably stand for those — which is how substitution ciphers are cracked by hand."),
        E("challenge", "Vigenère cipher",
          objective="Use a repeating key so the same letter encrypts differently.",
          prompt="""
              Ask for a lowercase message (letters only) and a lowercase keyword. Shift the i-th
              letter by the alphabet position of keyword[i % len(keyword)] (a=0, b=1 …), wrapping.
              Print the result. ("attackatdawn", "lemon" → "lxfopvefrnhr")
          """,
          example_in="attackatdawn\nlemon", example_out="lxfopvefrnhr",
          starter="import string\nalphabet = string.ascii_lowercase\n", hints=["Loop with an index: for i in range(len(message)):", "shift = alphabet.index(keyword[i % len(keyword)])", "Same wrap-around as Caesar: (index + shift) % 26"],
          tests=[T(stdin=["attackatdawn", "lemon"], expect=["lxfopvefrnhr"]), T(stdin=["aaaa", "ab"], expect=["abab"])],
          solution='import string\nalphabet = string.ascii_lowercase\nmessage = input("Message: ")\nkeyword = input("Keyword: ")\nresult = ""\nfor i in range(len(message)):\n    shift = alphabet.index(keyword[i % len(keyword)])\n    result += alphabet[(alphabet.index(message[i]) + shift) % 26]\nprint(result)',
          explain="Because the shift changes with position, 'aaaa' becomes 'abab' — letter frequencies are smeared, defeating simple frequency analysis. (It's still breakable; that's a Phase 4 topic.)"),
    ],
)

# ---------------------------------------------------------------- 032
lesson(
    32,
    summary="""
        Functions: reusable blocks of code defined with def and invoked with parentheses.
        happy_birthday() is called three times instead of repeating code; arguments are sent to
        matching parameters (name, then name and age) and their ORDER matters; display_invoice
        (username, amount, due_date) uses :.2f; return sends a value back to the caller (add,
        subtract, multiply, divide) and create_name(first, last) capitalises and returns a full name.
    """,
    objectives=[
        "Define and call functions",
        "Pass arguments to parameters in the right order",
        "Return a value and use it at the call site",
        "Explain the difference between printing and returning",
    ],
    why="""
        Functions let you write logic once, give it a name and reuse it. They are the main tool for
        breaking big problems into small, testable pieces — from here on, most exercises ask you to
        write functions that tests can call.
    """,
    concepts=[
        C("def", "def name(parameters): followed by an indented body defines a function. Nothing runs until it's called."),
        C("Call / invoke", "name(arguments) runs the body. Each call is independent."),
        C("Parameters vs arguments", "Parameters are the placeholder names in the definition; arguments are the actual values in the call."),
        C("Positional arguments", "Matched to parameters by position: swapping them swaps their meaning."),
        C("return", "Ends the function and sends a value back; the call expression 'becomes' that value. Without return, a function returns None."),
    ],
    examples=[
        X("Parameters and order", '''
            def happy_birthday(name, age):
                print(f"Happy birthday to {name}!")
                print(f"You are {age} years old!")
                print()

            happy_birthday("Bro", 20)
            happy_birthday("Steve", 30)
            happy_birthday(30, "Joe")   # wrong order -> nonsense
        ''', "Positional arguments map to parameters by position."),
        X("Returning values", '''
            def add(x, y):
                z = x + y
                return z

            def create_name(first, last):
                first = first.capitalize()
                last = last.capitalize()
                return first + " " + last

            print(add(1, 2))
            full_name = create_name("spongebob", "squarepants")
            print(full_name)
        ''', "add(1, 2) evaluates to 3, which print() then displays."),
        X("Invoice", '''
            def display_invoice(username, amount, due_date):
                print(f"Hello {username}")
                print(f"Your bill of ${amount:.2f} is due: {due_date}")

            display_invoice("BroCode", 42.50, "01/01")
        ''', "Functions can format output too."),
    ],
    syntax=[S("def f(a, b):\\n    ...", "Define"), S("f(1, 2)", "Call with positional arguments"), S("return value", "Send a value back"), S("result = f(1, 2)", "Store a returned value")],
    mistakes=[
        M("Printing instead of returning.", "A function that prints can't be used in calculations; total = add(1, 2) would be None.", "def add(x, y):\n    print(x + y)\n\ntotal = add(1, 2)   # total is None"),
        M("Calling before defining.", "Python runs top to bottom; define the function above its first call."),
        M("Wrong number of arguments.", "TypeError: happy_birthday() missing 1 required positional argument."),
        M("Forgetting the parentheses: happy_birthday", "Without () you refer to the function object instead of calling it."),
        M("Code after return.", "return ends the function immediately; later lines in that path never run."),
    ],
    guided=[G("Write square(n) that RETURNS n * n; print(square(4)) shows 16.", 'def square(___):\n    ___ n * n\n\nprint(square(4))', 'def square(n):\n    return n * n\n\nprint(square(4))', "One parameter, one return statement.")],
    check=[
        Q("predict", "What is printed?", "None", 'def f():\n    x = 1\n\nprint(f())'),
        Q("predict", "What is printed?", "5", 'def f(a, b):\n    return a - b\n\nprint(f(8, 3))'),
        Q("predict", "What is printed?", "-5", 'def f(a, b):\n    return a - b\n\nprint(f(3, 8))'),
        Q("concept", "Why is returning usually better than printing inside a function?", "The caller decides what to do with a returned value (print it, store it, compute with it, test it)."),
    ],
    takeaways=["def defines; name() calls.", "Arguments fill parameters by position.", "return hands a value back; no return means None.", "Prefer returning values to printing them."],
    cards=[
        Card("concept", "Parameter vs argument?", "Parameter: the name in the def line. Argument: the value passed in the call."),
        Card("predict", "What is printed?", "hi\nNone\n(greet() prints hi, then returns None, which is stored in x)", 'def greet():\n    print("hi")\n\nx = greet()\nprint(x)'),
        Card("predict", "What is printed?", "Happy birthday to 20, you are Bro", 'def hb(name, age):\n    print(f"Happy birthday to {name}, you are {age}")\n\nhb(20, "Bro")'),
        Card("debug", "total is None. Why?", "The function prints instead of returning. Use return x + y.", "def add(x, y):\n    print(x + y)\n\ntotal = add(2, 3)"),
        Card("concept", "What happens to code after a return statement in the same block?", "It never runs; return exits the function immediately."),
        Card("apply", "Write a function that returns the area of a rectangle.", "def area(width, height):\n    return width * height"),
        Card("explain", "Why do functions make code easier to test?", "A function with inputs (parameters) and an output (return) can be called with known inputs and its result checked, independent of the rest of the program."),
    ],
    exercises=[
        E("beginner", "Four arithmetic functions",
          objective="Define functions that return values.",
          prompt="Write add, subtract, multiply and divide, each taking (x, y) and RETURNING the result.",
          example_in="add(1, 2)", example_out="3",
          starter="def add(x, y):\n    pass\n", hints=["Replace pass with return x + y.", "Define all four functions.", "Don't print inside them."],
          tests=[T(check="add(1, 2) == 3"), T(check="subtract(1, 2) == -1"), T(check="multiply(3, 4) == 12"), T(check="divide(1, 2) == 0.5")],
          solution="def add(x, y):\n    return x + y\n\ndef subtract(x, y):\n    return x - y\n\ndef multiply(x, y):\n    return x * y\n\ndef divide(x, y):\n    return x / y",
          explain="Each call evaluates to its returned value, which the tests compare against the expected number."),
        E("intermediate", "Full name formatter",
          objective="Transform arguments and return a new string.",
          prompt="Write create_name(first, last) that returns the capitalised full name, e.g. create_name(\"spongebob\", \"SQUAREPANTS\") → \"Spongebob Squarepants\".",
          example_in='create_name("spongebob", "SQUAREPANTS")', example_out="Spongebob Squarepants",
          starter="def create_name(first, last):\n    pass\n", hints=["capitalize() lowercases the rest too.", "Join with a space.", 'return first.capitalize() + " " + last.capitalize()'],
          tests=[T(check='create_name("spongebob", "SQUAREPANTS") == "Spongebob Squarepants"'), T(check='create_name("ADA", "lovelace") == "Ada Lovelace"')],
          solution='def create_name(first, last):\n    first = first.capitalize()\n    last = last.capitalize()\n    return first + " " + last',
          explain="Reassigning parameters inside a function only changes the function's local names; the result is handed back with return."),
        E("problem", "Invoice text",
          objective="Return formatted text instead of printing it.",
          prompt="""
              Write invoice(username, amount, due_date) that RETURNS the string
              "Hello <username>, your bill of $<amount:.2f> is due: <due_date>".
          """,
          example_in='invoice("BroCode", 42.5, "01/01")', example_out="Hello BroCode, your bill of $42.50 is due: 01/01",
          starter="", hints=["Build an f-string and return it.", "Use :.2f for the amount.", "Parameter order matters."],
          tests=[T(check='invoice("BroCode", 42.5, "01/01") == "Hello BroCode, your bill of $42.50 is due: 01/01"'),
                 T(check='invoice("Joe", 100.01, "1/2") == "Hello Joe, your bill of $100.01 is due: 1/2"')],
          solution='def invoice(username, amount, due_date):\n    return f"Hello {username}, your bill of ${amount:.2f} is due: {due_date}"',
          explain="Returning the text (instead of printing it) means the caller can print it, email it, or test it."),
        E("challenge", "Reusable validators",
          objective="Decompose earlier programs into small functions.",
          prompt="""
              Write is_even(n) → bool, grade(score) → "A".."F" (90/80/70/60 boundaries), and
              clamp(value, low, high) → value limited to the range [low, high].
          """,
          example_in="grade(85), clamp(15, 0, 10)", example_out="'B', 10",
          starter="", hints=["is_even: return n % 2 == 0 (a comparison already IS a bool).", "grade: if/elif returning a letter in each branch.", "clamp: if value < low: return low; ..."],
          tests=[T(check="is_even(4) is True and is_even(7) is False"), T(check='grade(90) == "A" and grade(85) == "B" and grade(59) == "F"'),
                 T(check="clamp(15, 0, 10) == 10 and clamp(-3, 0, 10) == 0 and clamp(5, 0, 10) == 5")],
          solution='def is_even(n):\n    return n % 2 == 0\n\ndef grade(score):\n    if score >= 90:\n        return "A"\n    elif score >= 80:\n        return "B"\n    elif score >= 70:\n        return "C"\n    elif score >= 60:\n        return "D"\n    return "F"\n\ndef clamp(value, low, high):\n    if value < low:\n        return low\n    if value > high:\n        return high\n    return value',
          explain="Because return exits immediately, you don't need else after a returning branch. Small, named functions turn earlier scripts into reusable building blocks."),
    ],
)

# ---------------------------------------------------------------- 033
lesson(
    33,
    summary="""
        Default arguments: parameters with a default value used when the argument is omitted.
        net_price(list_price, discount=0, tax=0.05) returns list_price * (1 - discount) *
        (1 + tax), so net_price(500) uses the defaults and net_price(500, 0.1) or
        net_price(500, 0.1, 0) override them. A count(end, start=0) timer shows that
        non-default parameters must come before default ones.
    """,
    objectives=[
        "Give parameters default values",
        "Override defaults positionally",
        "Order parameters: required first, defaults after",
    ],
    why="""
        Defaults make functions convenient for the common case while still flexible for the rare
        one — you've already used them: print's end=\"\\n\" is a default.
    """,
    concepts=[
        C("Default value", "def f(x, y=10): y is 10 unless the caller passes something else."),
        C("Order rule", "Parameters with defaults must come after those without: def count(end, start=0)."),
        C("Four argument styles", "positional, default, keyword (next lesson) and arbitrary (*args/**kwargs)."),
    ],
    examples=[
        X("Net price", '''
            def net_price(list_price, discount=0, tax=0.05):
                return list_price * (1 - discount) * (1 + tax)

            print(net_price(500))
            print(net_price(500, 0.1))
            print(net_price(500, 0.1, 0))
        ''', "525.0, 472.5, 450.0"),
        X("Count with a default start", '''
            import time

            def count(end, start=0):
                for x in range(start, end + 1):
                    print(x)
                    time.sleep(1)
                print("DONE!")

            count(3)
            count(5, 3)
        ''', "end + 1 because range's stop is exclusive."),
    ],
    syntax=[S("def f(a, b=0):", "b defaults to 0"), S("f(1)  f(1, 5)", "Use / override the default")],
    mistakes=[
        M("def count(start=0, end):", "SyntaxError: non-default argument follows default argument. Put required parameters first."),
        M("Using a mutable default like def add(item, items=[]):", "The SAME list is reused across calls. Use items=None and create a new list inside."),
    ],
    accuracy=["The mutable-default pitfall isn't in the video but is one of Python's most famous gotchas; it's worth knowing early."],
    guided=[G("Give greeting a default of \"Hello\" so greet(\"Ada\") returns \"Hello Ada\".", 'def greet(name, greeting=___):\n    return f"{greeting} {name}"\n\nprint(greet("Ada"))',
              'def greet(name, greeting="Hello"):\n    return f"{greeting} {name}"\n\nprint(greet("Ada"))', "A default is written with = in the def line.")],
    check=[
        Q("predict", "What is printed?", "525.0", 'def net_price(p, discount=0, tax=0.05):\n    return p * (1 - discount) * (1 + tax)\n\nprint(net_price(500))'),
        Q("predict", "What is printed?", "[1]\n[1, 2] — the default list is shared between calls!", 'def add(x, items=[]):\n    items.append(x)\n    return items\n\nprint(add(1))\nprint(add(2))'),
    ],
    takeaways=["Defaults cover the common case.", "Required parameters first, defaulted ones after.", "Avoid mutable default values."],
    cards=[
        Card("predict", "What is printed?", "450.0", 'def net_price(p, discount=0, tax=0.05):\n    return p * (1 - discount) * (1 + tax)\n\nprint(net_price(500, 0.1, 0))'),
        Card("debug", "Why is this a SyntaxError?", "A parameter without a default can't follow one with a default. Use def count(end, start=0).", "def count(start=0, end):\n    pass"),
        Card("concept", "When is a default value used?", "Only when the caller omits that argument."),
        Card("debug", "Why does the list keep growing across calls?", "The default list is created once at definition time and shared. Use items=None, then items = [] inside.", "def add(x, items=[]):\n    items.append(x)\n    return items"),
        Card("apply", "Which built-in function parameter you've already used has a default?", "print's end (default \"\\n\") and sep (default \" \")."),
    ],
    exercises=[
        E("beginner", "Net price",
          objective="Write a function with two defaults.",
          prompt="Write net_price(list_price, discount=0, tax=0.05) returning list_price * (1 - discount) * (1 + tax), rounded to 2 decimals.",
          example_in="net_price(500)", example_out="525.0",
          starter="", hints=["Defaults go in the def line.", "return round(..., 2)", "Required parameter first."],
          tests=[T(check="net_price(500) == 525.0"), T(check="net_price(500, 0.1) == 472.5"), T(check="net_price(500, 0.1, 0) == 450.0")],
          solution="def net_price(list_price, discount=0, tax=0.05):\n    return round(list_price * (1 - discount) * (1 + tax), 2)",
          explain="Omitted arguments fall back to their defaults; passed arguments override them in order."),
        E("intermediate", "Count range",
          objective="Order required and default parameters correctly.",
          prompt="Write count(end, start=0, step=1) that RETURNS a list of the numbers from start to end inclusive, counting by step.",
          example_in="count(5)", example_out="[0, 1, 2, 3, 4, 5]",
          starter="", hints=["range(start, end + 1, step)", "Build a list with append (or list(range(...))).", "end is required, so it comes first."],
          tests=[T(check="count(5) == [0, 1, 2, 3, 4, 5]"), T(check="count(5, 3) == [3, 4, 5]"), T(check="count(10, 0, 5) == [0, 5, 10]")],
          solution="def count(end, start=0, step=1):\n    numbers = []\n    for x in range(start, end + 1, step):\n        numbers.append(x)\n    return numbers",
          explain="Required parameter first, then the optional ones in order of how often you'd change them."),
        E("problem", "Banner maker",
          objective="Design sensible defaults for a utility function.",
          prompt="""
              Write banner(text, width=20, char="*") that returns a 3-line string: a line of `char`
              repeated width times, the text centred in width, then the char line again (lines
              joined with "\\n").
          """,
          example_in='banner("Hi", 6, "-")', example_out="------\n  Hi  \n------",
          starter="", hints=["char * width", 'f"{text:^{width}}" centres using a nested placeholder.', 'return line + "\\n" + middle + "\\n" + line'],
          tests=[T(check='banner("Hi", 6, "-") == "------\\n  Hi  \\n------"'), T(check='banner("Python").split("\\n")[0] == "*" * 20')],
          solution='def banner(text, width=20, char="*"):\n    line = char * width\n    middle = f"{text:^{width}}"\n    return line + "\\n" + middle + "\\n" + line',
          explain="Defaults encode the 'usual' look; callers override only what they need. Format specs can themselves contain placeholders ({width})."),
        E("challenge", "Safe list default",
          objective="Avoid the mutable default argument trap.",
          prompt="""
              Write add_item(item, items=None) that appends item to items and returns the list.
              When items is not given, start a NEW empty list each call (so add_item("a") twice
              returns ["a"] both times).
          """,
          example_in='add_item("a"); add_item("a")', example_out="['a'] and ['a']",
          starter="", hints=["Never write items=[] as a default.", "if items is None: items = []", "Then append and return."],
          tests=[T(check='add_item("a") == ["a"] and add_item("a") == ["a"]'), T(check='add_item("b", ["a"]) == ["a", "b"]')],
          solution="def add_item(item, items=None):\n    if items is None:\n        items = []\n    items.append(item)\n    return items",
          explain="Default values are evaluated once, when def runs. None is immutable, so using it as a sentinel and creating the list inside gives a fresh list per call."),
    ],
)

# ---------------------------------------------------------------- 034
lesson(
    34,
    summary="""
        Keyword arguments: arguments preceded by the parameter name (title="Mr.", first="Spongebob"),
        which improve readability and make order irrelevant. Positional arguments must come before
        keyword ones. Built-ins use them too: print(..., end=" ") and print(..., sep="-").
        Exercise: get_phone(country, area, first, last) returning "1-123-456-7890".
    """,
    objectives=[
        "Call functions with keyword arguments",
        "Mix positional and keyword arguments in the right order",
        "Use print's end and sep keyword arguments",
    ],
    why="""
        When a function has several parameters of the same type, keyword arguments document intent
        at the call site and prevent mix-ups like first and last name being swapped.
    """,
    concepts=[
        C("Keyword argument", "name=value in a call; matched by name, not position."),
        C("Order rule", "Positional arguments first, then keyword arguments: hello(\"Hello\", title=\"Mr.\", ...)."),
        C("sep and end", "print(1, 2, 3, sep=\"-\") → 1-2-3; end replaces the final newline."),
    ],
    examples=[
        X("Keyword arguments", '''
            def hello(greeting, title, first, last):
                print(f"{greeting} {title}{first} {last}")

            hello("Hello", title="Mr.", last="John", first="James")
        ''', "Order of keyword arguments doesn't matter."),
        X("Built-in keywords", '''
            for x in range(1, 6):
                print(x, end=" ")
            print()
            print("1", "2", "3", "4", "5", sep="-")
        ''', "end and sep are keyword arguments of print."),
        X("Phone number", '''
            def get_phone(country, area, first, last):
                return f"{country}-{area}-{first}-{last}"

            phone_num = get_phone(country=1, area=123, first=456, last=7890)
            print(phone_num)
        ''', "Each value is labelled, so the call explains itself."),
    ],
    syntax=[S("f(a, key=value)", "Positional then keyword"), S('print(*items, sep=", ")', "Custom separator"), S('print(x, end="")', "No newline")],
    mistakes=[
        M("Positional after keyword: hello(title=\"Mr.\", \"Hello\").", "SyntaxError: positional argument follows keyword argument."),
        M("Misspelling the parameter name.", "TypeError: got an unexpected keyword argument 'frist'."),
        M("Giving the same parameter twice.", "hello(\"Hi\", greeting=\"Yo\", ...) → TypeError: multiple values for argument 'greeting'."),
    ],
    guided=[G("Print 2026/12/05 using sep.", 'print("2026", "12", "05", ___="/")', 'print("2026", "12", "05", sep="/")', "print's separator keyword is sep.")],
    check=[
        Q("predict", "What is printed?", "a-b-c!", 'print("a", "b", "c", sep="-", end="!")'),
        Q("predict", "What is printed?", "Hello Mr.James John", 'def hello(greeting, title, first, last):\n    print(f"{greeting} {title}{first} {last}")\n\nhello("Hello", title="Mr.", last="John", first="James")'),
    ],
    takeaways=["Keyword arguments match by name — order-free and self-documenting.", "Positional before keyword.", "print has sep and end."],
    cards=[
        Card("predict", "What is printed?", "1-2-3", 'print(1, 2, 3, sep="-")'),
        Card("debug", "Why is this a SyntaxError?", "A positional argument can't follow a keyword argument. Put \"Hello\" first.", 'hello(title="Mr.", "Hello", first="A", last="B")'),
        Card("concept", "Two benefits of keyword arguments?", "Readability (each value is labelled) and order independence."),
        Card("apply", "Call get_phone so nobody can confuse area code and country code.", "get_phone(country=1, area=123, first=456, last=7890)"),
    ],
    exercises=[
        E("beginner", "Phone number",
          objective="Write a function meant to be called with keywords.",
          prompt='Write get_phone(country, area, first, last) returning "country-area-first-last".',
          example_in="get_phone(country=1, area=123, first=456, last=7890)", example_out="1-123-456-7890",
          starter="", hints=["Return an f-string with dashes.", "Parameters in the order country, area, first, last.", "Keyword calls work automatically."],
          tests=[T(check='get_phone(country=1, area=123, first=456, last=7890) == "1-123-456-7890"'), T(check='get_phone(last=7890, first=456, area=123, country=44) == "44-123-456-7890"')],
          solution='def get_phone(country, area, first, last):\n    return f"{country}-{area}-{first}-{last}"',
          explain="Any function can be called with keyword arguments; the second test passes them in reverse order and still works."),
        E("intermediate", "Join with sep",
          objective="Use print's sep and end.",
          prompt="Ask for 3 words and print them on ONE line separated by \" | \" and ending with \" <END>\\n\" — using a single print call with sep and end.",
          example_in="a\nb\nc", example_out="a | b | c <END>",
          starter="", hints=["Read three inputs.", 'print(w1, w2, w3, sep=" | ", end=" <END>\\n")', "One print call only."],
          tests=[T(stdin=["a", "b", "c"], expect=["a | b | c <END>\n"]), T(stdin=["x", "y", "z"], expect=["x | y | z <END>"])],
          solution='w1 = input("Word 1: ")\nw2 = input("Word 2: ")\nw3 = input("Word 3: ")\nprint(w1, w2, w3, sep=" | ", end=" <END>\\n")',
          explain="sep goes between the values; end goes once after the last one."),
        E("problem", "Formal greeting",
          objective="Mix positional and keyword arguments with a default.",
          prompt="""
              Write hello(greeting, first, last, title="") that returns
              "<greeting> <title> <first> <last>" — but without a double space when title is empty.
              hello("Hi", first="Ada", last="Lovelace", title="Dr.") → "Hi Dr. Ada Lovelace";
              hello("Hi", first="Ada", last="Lovelace") → "Hi Ada Lovelace".
          """,
          example_in='hello("Hi", first="Ada", last="Lovelace", title="Dr.")', example_out="Hi Dr. Ada Lovelace",
          starter="", hints=["Build the name part first.", 'if title: name = title + " " + first ...', "Or put the parts in a list and join the non-empty ones."],
          tests=[T(check='hello("Hi", first="Ada", last="Lovelace", title="Dr.") == "Hi Dr. Ada Lovelace"'), T(check='hello("Hi", first="Ada", last="Lovelace") == "Hi Ada Lovelace"')],
          solution='def hello(greeting, first, last, title=""):\n    if title:\n        return f"{greeting} {title} {first} {last}"\n    return f"{greeting} {first} {last}"',
          explain="An empty string is falsy, so `if title:` handles the optional part cleanly."),
        E("challenge", "Keyword-only parameters",
          objective="Force callers to use keywords (an unfamiliar syntax).",
          prompt="""
              Write transfer(amount, *, source, target) that returns
              "Moved <amount> from <source> to <target>". The bare * means source and target
              MUST be passed by keyword. Verify that transfer(5, "A", "B") raises TypeError.
          """,
          example_in='transfer(5, source="A", target="B")', example_out="Moved 5 from A to B",
          starter="", hints=["Parameters after a lone * are keyword-only.", "def transfer(amount, *, source, target):", "The positional call raises TypeError automatically."],
          tests=[T(check='transfer(5, source="A", target="B") == "Moved 5 from A to B"'),
                 T(check='raises(TypeError, transfer, 5, "A", "B")', name="positional call raises TypeError")],
          solution='def transfer(amount, *, source, target):\n    return f"Moved {amount} from {source} to {target}"',
          explain="Keyword-only parameters prevent dangerous mix-ups (which account is the source?) by making the call site spell it out. The second test uses the checker's raises() helper to confirm a positional call fails."),
    ],
)

# ---------------------------------------------------------------- 035
lesson(
    35,
    summary="""
        Arbitrary arguments: *args packs any number of positional arguments into a tuple
        (add(*args) sums them; display_name(*args) prints any number of names) and **kwargs packs
        keyword arguments into a dictionary (print_address(**kwargs) loops over values/keys/items).
        A shipping_label(*args, **kwargs) exercise prints the name, then street (plus apartment or
        PO box if present via `"apt" in kwargs`) and city/state/zip using kwargs.get().
        *args must come before **kwargs.
    """,
    objectives=[
        "Accept any number of positional arguments with *args",
        "Accept any number of keyword arguments with **kwargs",
        "Treat args as a tuple and kwargs as a dict",
        "Combine both in the correct order",
    ],
    why="""
        Some functions can't know in advance how many inputs they'll get — print() itself accepts
        any number of values. *args and **kwargs make that possible and appear throughout
        libraries you'll use later.
    """,
    concepts=[
        C("*args", "Collects extra positional arguments into a tuple named args (the name is convention; the * matters)."),
        C("**kwargs", "Collects extra keyword arguments into a dict named kwargs."),
        C("Order", "def f(*args, **kwargs) — and in calls, positional arguments before keyword ones."),
        C("Packing vs unpacking", "In a def, * PACKS arguments into a tuple. In a call, *seq UNPACKS a sequence into separate arguments."),
    ],
    examples=[
        X("*args", '''
            def add(*args):
                total = 0
                for arg in args:
                    total += arg
                return total

            def display_name(*args):
                for arg in args:
                    print(arg, end=" ")
                print()

            print(add(1, 2, 3, 4))
            display_name("Dr.", "Spongebob", "Harold", "Squarepants", "III")
        ''', "args is a tuple: (1, 2, 3, 4)."),
        X("**kwargs", '''
            def print_address(**kwargs):
                for key, value in kwargs.items():
                    print(f"{key}: {value}")

            print_address(street="123 Fake St.", city="Detroit", state="MI", zip="54321")
        ''', "kwargs is a dict built from the keyword arguments."),
        X("Shipping label", '''
            def shipping_label(*args, **kwargs):
                for arg in args:
                    print(arg, end=" ")
                print()
                if "apt" in kwargs:
                    print(f"{kwargs.get('street')} {kwargs.get('apt')}")
                elif "pobox" in kwargs:
                    print(f"{kwargs.get('street')}")
                    print(f"{kwargs.get('pobox')}")
                else:
                    print(f"{kwargs.get('street')}")
                print(f"{kwargs.get('city')}, {kwargs.get('state')} {kwargs.get('zip')}")

            shipping_label("Dr.", "Spongebob", "Squarepants",
                           street="123 Fake St.", pobox="PO box #1001",
                           city="Detroit", state="MI", zip="54321")
        ''', "Note the single quotes inside the double-quoted f-strings."),
    ],
    syntax=[S("def f(*args):", "args is a tuple"), S("def f(**kwargs):", "kwargs is a dict"), S("def f(*args, **kwargs):", "Both, in this order"), S("f(*my_list)", "Unpack a list into positional arguments")],
    mistakes=[
        M("def f(**kwargs, *args):", "SyntaxError — *args must come before **kwargs."),
        M("Using double quotes inside a double-quoted f-string (Python < 3.12).", "Use single quotes for the dict key: f\"{kwargs.get('city')}\"."),
        M("Calling with keyword arguments before positional ones.", "shipping_label(street=..., \"Dr.\") is a SyntaxError."),
    ],
    accuracy=["The video calls * the 'unpacking operator'. In a function DEFINITION it actually packs arguments into a tuple; it unpacks when used in a CALL, e.g. add(*[1, 2, 3])."],
    guided=[G("Write longest(*words) returning the longest word.", 'def longest(*words):\n    best = ""\n    for w in ___:\n        if len(w) > len(best):\n            best = ___\n    return best\n\nprint(longest("a", "abc", "ab"))',
              'def longest(*words):\n    best = ""\n    for w in words:\n        if len(w) > len(best):\n            best = w\n    return best\n\nprint(longest("a", "abc", "ab"))', "words is a tuple you can loop over.")],
    check=[
        Q("predict", "What is printed?", "<class 'tuple'> (1, 2)", 'def f(*args):\n    print(type(args), args)\n\nf(1, 2)'),
        Q("predict", "What is printed?", "{'a': 1, 'b': 2}", 'def f(**kwargs):\n    print(kwargs)\n\nf(a=1, b=2)'),
        Q("predict", "What is printed?", "6", 'def add(*args):\n    return sum(args)\n\nnums = [1, 2, 3]\nprint(add(*nums))'),
    ],
    takeaways=["*args → tuple of extra positional arguments.", "**kwargs → dict of extra keyword arguments.", "Order: regular, *args, **kwargs.", "* packs in a def, unpacks in a call."],
    cards=[
        Card("concept", "What type is args inside def f(*args)? And kwargs inside def f(**kwargs)?", "args is a tuple; kwargs is a dict."),
        Card("predict", "What is printed?", "3", 'def count(*args):\n    return len(args)\n\nprint(count("a", "b", "c"))'),
        Card("debug", "Why is this a SyntaxError?", "*args must come before **kwargs.", "def f(**kwargs, *args):\n    pass"),
        Card("syntax", "Check whether the keyword argument apt was passed.", '"apt" in kwargs'),
        Card("explain", "What does * do in add(*[1, 2, 3]) versus def add(*args)?", "In the call it unpacks the list into three separate arguments; in the def it packs incoming positional arguments into a tuple."),
        Card("apply", "How does print() accept any number of values?", "It's defined with *args (def print(*objects, sep=' ', end='\\n', ...))."),
    ],
    exercises=[
        E("beginner", "Sum anything",
          objective="Write a function with *args.",
          prompt="Write add(*args) that returns the sum of any number of numbers (0 numbers → 0). Don't use sum().",
          example_in="add(1, 2, 3)", example_out="6",
          starter="", hints=["args is a tuple.", "total = 0, then loop and +=.", "return total"],
          tests=[T(check="add(1, 2, 3) == 6"), T(check="add() == 0"), T(check="add(2.5) == 2.5")],
          solution="def add(*args):\n    total = 0\n    for arg in args:\n        total += arg\n    return total",
          explain="With no arguments, args is an empty tuple, the loop doesn't run, and 0 is returned."),
        E("intermediate", "Average with *args",
          objective="Handle the empty case for arbitrary arguments.",
          prompt="Write average(*nums) returning the mean rounded to 2 decimals, or None if no numbers were given.",
          example_in="average(1, 2, 4)", example_out="2.33",
          starter="", hints=["len(nums) tells you how many arguments came in.", "if not nums: return None", "round(sum(nums) / len(nums), 2)"],
          tests=[T(check="average(1, 2, 4) == 2.33"), T(check="average() is None"), T(check="average(10) == 10")],
          solution="def average(*nums):\n    if not nums:\n        return None\n    return round(sum(nums) / len(nums), 2)",
          explain="An empty tuple is falsy, so `if not nums` detects 'no arguments' and avoids dividing by zero."),
        E("problem", "Shipping label",
          objective="Combine *args and **kwargs and handle optional keys.",
          prompt="""
              Write shipping_label(*args, **kwargs) that RETURNS a string of lines joined by "\\n":
              line 1: the args joined by spaces; line 2: street, plus " " + apt if apt is given;
              line 3: "<city>, <state> <zip>".
          """,
          example_in='shipping_label("Dr.", "Spongebob", street="123 Fake St.", apt="#100", city="Detroit", state="MI", zip="54321")',
          example_out="Dr. Spongebob\n123 Fake St. #100\nDetroit, MI 54321",
          starter="", hints=['" ".join(args) builds line 1.', 'if "apt" in kwargs: street += " " + kwargs["apt"]', "Build a list of 3 lines and \"\\n\".join() it."],
          tests=[T(check='shipping_label("Dr.", "Spongebob", street="123 Fake St.", apt="#100", city="Detroit", state="MI", zip="54321") == "Dr. Spongebob\\n123 Fake St. #100\\nDetroit, MI 54321"'),
                 T(check='shipping_label("Ada", street="1 Main", city="X", state="Y", zip="1") == "Ada\\n1 Main\\nX, Y 1"')],
          solution='def shipping_label(*args, **kwargs):\n    name = " ".join(args)\n    street = kwargs.get("street")\n    if "apt" in kwargs:\n        street += " " + kwargs["apt"]\n    city_line = f"{kwargs.get(\'city\')}, {kwargs.get(\'state\')} {kwargs.get(\'zip\')}"\n    return "\\n".join([name, street, city_line])',
          explain="args holds however many name parts were given; kwargs holds the address fields, and `in` checks for the optional one."),
        E("challenge", "Config merger",
          objective="Use **kwargs to override defaults.",
          prompt="""
              Write make_config(**overrides) that starts from defaults
              {"host": "localhost", "port": 8000, "debug": False}, applies any overrides, and
              returns the resulting dict. Unknown keys must raise ValueError("unknown option: <key>").
          """,
          example_in="make_config(port=9000)", example_out="{'host': 'localhost', 'port': 9000, 'debug': False}",
          starter="", hints=["Copy the defaults into a new dict each call.", "for key, value in overrides.items(): ...", 'if key not in config: raise ValueError(f"unknown option: {key}")'],
          tests=[T(check='make_config(port=9000) == {"host": "localhost", "port": 9000, "debug": False}'), T(check='make_config() == {"host": "localhost", "port": 8000, "debug": False}'),
                 T(check='raises(ValueError, make_config, colour="red")', name="unknown key raises ValueError")],
          solution='def make_config(**overrides):\n    config = {"host": "localhost", "port": 8000, "debug": False}\n    for key, value in overrides.items():\n        if key not in config:\n            raise ValueError(f"unknown option: {key}")\n        config[key] = value\n    return config',
          explain="**kwargs is ideal for 'optional settings' APIs. Validating keys catches typos like prot=9000 that would otherwise be silently ignored. (raise is covered properly in lesson 67.)"),
    ],
)
