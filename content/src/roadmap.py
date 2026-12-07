"""Long-term roadmap: five phases, each with prerequisites, objectives, modules,
milestones and projects. Python modules point at playlist lesson numbers.

Ideas adapted from Coding Interview University (jwasham/coding-interview-university):
  * one topic per day: learn it, then IMPLEMENT it yourself ("The Daily Plan")
  * you won't remember it all -> flashcards, but few and not trivia ("Don't Make My Mistakes" #1-2)
  * answer a card correctly several times before calling it known
  * do 2-3 practice problems right after each topic, and again later (#3)
  * focus; understand enough to write your own implementation, don't memorise code
  * fundamentals (Big-O, data structures, algorithms) before interview tricks
"""

CIU_URL = "https://github.com/jwasham/coding-interview-university"

METHOD = [
    {"title": "Active recall before re-reading",
     "text": "Every lesson ends with retrieval: flashcards, predict-the-output questions and exercises you solve from memory. Re-watching is a last resort, not a study method.",
     "source": "Learning science; CIU 'Use Flashcards'"},
    {"title": "Spaced repetition (FSRS)",
     "text": "Flashcards are scheduled by the FSRS algorithm so you review each one just before you'd forget it. A card isn't 'mastered' until its predicted memory stability reaches 21 days — one lucky answer isn't enough.",
     "source": "CIU: 'see the same card and answer it several times correctly before you really know it'"},
    {"title": "Implement it yourself",
     "text": "CIU's daily plan is: pick the next topic, learn it, then write your own implementation. Here every lesson has four exercise levels, and the last two have no step-by-step walkthrough.",
     "source": "CIU 'The Daily Plan'"},
    {"title": "Practice problems while learning, not after",
     "text": "Solve 2–3 problems right after a topic and come back to that topic's problems later. Mixed practice pulls exercises from earlier lessons for exactly this reason.",
     "source": "CIU 'Do Coding Interview Questions While You're Learning'"},
    {"title": "Interleaving",
     "text": "Mixed practice deliberately shuffles exercises from different lessons, so you practise choosing the right tool, not just repeating the one you just watched.",
     "source": "Learning science"},
    {"title": "Feynman technique",
     "text": "Each lesson asks you to explain the core idea in your own words. If you can't explain it simply, mark the lesson 'needs revision'.",
     "source": "Learning science"},
    {"title": "Few, meaningful cards",
     "text": "CIU's author warns his 1,200+ flashcards were mostly trivia he didn't need. Cards here test understanding: predicting output, finding bugs, explaining why, applying ideas.",
     "source": "CIU 'I DON'T RECOMMEND using my flashcards'"},
    {"title": "Watched ≠ practised ≠ mastered",
     "text": "The platform tracks three separate things: videos watched (exposure), exercises passed by automated tests (practice), and long-term card retention plus your own explanation (mastery).",
     "source": "Your requirement"},
]

R = lambda title, url, kind="reading": {"title": title, "url": url, "kind": kind}


def M(id, title, *, lessons=None, topics=(), objectives=(), exercises=(), resources=(), track=None, ciu=False):
    return {"id": id, "title": title, "lessons": list(lessons or []), "topics": list(topics),
            "objectives": list(objectives), "exercises": list(exercises), "resources": list(resources),
            "track": track, "ciu": ciu}


PHASES = [
    {
        "id": "p1", "number": 1, "title": "Python Fundamentals", "track": "python",
        "summary": "From zero to writing complete programs: variables, control flow, collections, functions, modules, OOP, files, errors and external libraries — following the Bro Code playlist (lessons 1–79).",
        "prerequisites": ["None — start here."],
        "objectives": [
            "Write, run and debug Python scripts confidently",
            "Choose between list, tuple, set and dict for a problem",
            "Decompose programs into functions and classes",
            "Read and write files, handle errors, use third-party packages",
        ],
        "modules": [
            M("p1m1", "First programs & decisions", lessons=range(1, 12), topics=["print, comments", "variables & types", "casting & input", "arithmetic & math", "if/elif/else", "logical operators", "conditional expressions"],
              objectives=["Build small interactive calculators and converters"]),
            M("p1m2", "Strings & loops", lessons=range(12, 21), topics=["string methods", "indexing & slicing", "format specifiers", "while loops", "for loops", "nested loops"],
              objectives=["Process text and repeat work with loops"]),
            M("p1m3", "Collections & games", lessons=range(21, 32), topics=["lists, sets, tuples", "2D collections", "dictionaries", "random", "first games", "substitution cipher"],
              objectives=["Model data with the right collection", "Build complete small games"]),
            M("p1m4", "Functions, scope & modules", lessons=range(32, 47), topics=["functions & return", "default/keyword/arbitrary args", "iterables & membership", "list comprehensions", "match-case", "modules & scope", "__name__ == '__main__'", "projects: banking, slot machine, hangman"],
              objectives=["Structure programs as reusable functions and modules"]),
            M("p1m5", "Object-oriented programming", lessons=range(47, 63), topics=["classes & objects", "class variables", "inheritance & super()", "abstract classes", "polymorphism & duck typing", "aggregation & composition", "static/class methods", "magic methods", "decorators & @property"],
              objectives=["Design classes that model a problem domain"]),
            M("p1m6", "Advanced Python & libraries", lessons=range(63, 80), topics=["lambda, sorting, zip", "recursion", "exceptions", "files", "dates & time", "iterators & generators", "dataclasses", "threading", "requesting APIs"],
              objectives=["Handle errors and files", "Use generators and external packages"]),
        ],
        "milestones": [
            {"id": "p1-practice", "text": "Pass the problem-solving AND challenge exercises in at least 80% of Phase 1 lessons", "auto": "practice_ratio", "lessons": [1, 79], "threshold": 0.8},
            {"id": "p1-retention", "text": "At least 70% of Phase 1 flashcards you've studied have stability ≥ 7 days", "auto": "retention_ratio", "lessons": [1, 79], "threshold": 0.7},
            {"id": "p1-rebuild", "text": "Rebuild one playlist project (quiz, hangman or banking) from a blank file without the video", "auto": None},
            {"id": "p1-explain", "text": "Explain in your journal: list vs tuple vs set vs dict, and when to use each", "auto": None},
        ],
        "projects": [
            {"id": "p1-proj-1", "title": "Personal expense tracker (CLI)", "skills": ["dicts", "loops", "functions", "files"], "description": "Add expenses with category and amount, list them, show totals per category, save/load from a file."},
            {"id": "p1-proj-2", "title": "Flashcard quiz from a file", "skills": ["files", "random", "dicts"], "description": "Load question/answer pairs from a text file, quiz yourself in random order, track your score."},
            {"id": "p1-proj-3", "title": "Text adventure game", "skills": ["classes", "dicts", "loops"], "description": "Rooms as objects, an inventory, commands parsed from input."},
        ],
    },
    {
        "id": "p2", "number": 2, "title": "Intermediate Python & Software Development", "track": "software",
        "summary": "Turn scripts into maintainable software: version control, debugging, testing, environments, APIs, JSON, databases, clean code — plus the playlist's PyQt5 GUI lessons (80–93).",
        "prerequisites": ["Phase 1 milestones", "Comfortable writing functions and classes"],
        "objectives": ["Track work with Git and GitHub", "Write automated tests with pytest", "Call web APIs and store data in SQLite", "Build a small GUI application"],
        "modules": [
            M("p2m1", "Git & GitHub", topics=["commits, branches, merges", "remotes & pull requests", ".gitignore"], exercises=["Put this learning platform's notebooks folder under git and commit your daily work"],
              resources=[R("Pro Git (free book)", "https://git-scm.com/book/en/v2"), R("The Missing Semester — version control", "https://missing.csail.mit.edu/", "course")]),
            M("p2m2", "Debugging & testing", topics=["reading tracebacks", "breakpoints in VS Code", "unit tests with pytest", "test-driven thinking"], exercises=["Write pytest tests for three functions from Phase 1"],
              resources=[R("pytest documentation", "https://docs.pytest.org/")]),
            M("p2m3", "Environments & packages", topics=["venv", "pip & requirements.txt", "project layout"], resources=[R("venv — Python docs", "https://docs.python.org/3/library/venv.html")]),
            M("p2m4", "APIs, JSON & HTTP clients", topics=["HTTP methods & status codes", "JSON", "requests", "API keys & rate limits"], resources=[R("Requests documentation", "https://requests.readthedocs.io/")]),
            M("p2m5", "Databases", topics=["relational model", "SQL: SELECT/INSERT/UPDATE/JOIN", "sqlite3 module", "SQL injection & parameters"], resources=[R("sqlite3 — Python docs", "https://docs.python.org/3/library/sqlite3.html")]),
            M("p2m6", "GUI applications (playlist)", lessons=range(80, 94), topics=["PyQt5 widgets & layouts", "signals & slots", "styling", "projects: clock, stopwatch, weather app"]),
            M("p2m7", "Clean, maintainable code", topics=["naming", "small functions", "PEP 8", "type hints", "docstrings"], resources=[R("PEP 8 style guide", "https://peps.python.org/pep-0008/")]),
        ],
        "milestones": [
            {"id": "p2-git", "text": "A public or private GitHub repo with at least 20 meaningful commits of your own code", "auto": None},
            {"id": "p2-tests", "text": "A project with a pytest suite that passes", "auto": None},
            {"id": "p2-api", "text": "A program that calls a real API, parses JSON and stores results in SQLite", "auto": None},
        ],
        "projects": [
            {"id": "p2-proj-1", "title": "Weather dashboard with history", "skills": ["requests", "JSON", "sqlite3", "PyQt5"], "description": "Extend the playlist's weather app to store every lookup in SQLite and chart the history."},
            {"id": "p2-proj-2", "title": "CLI todo app with tests", "skills": ["argparse", "sqlite3", "pytest", "git"], "description": "Add/list/complete tasks, fully tested, developed with small commits."},
        ],
    },
    {
        "id": "p3", "number": 3, "title": "Computer Science Fundamentals", "track": "cs",
        "summary": "How computers actually work, plus the data structures and algorithms core from Coding Interview University. Two tracks run side by side: general CS (systems) and interview-oriented DSA.",
        "prerequisites": ["Phase 1 milestones", "Phase 2: git + testing (so you can test your data structure implementations)"],
        "objectives": ["Reason about time and space complexity", "Implement core data structures from scratch", "Explain memory, processes, threads and networking at a high level"],
        "modules": [
            M("p3m1", "Number systems & data representation", track="cs", ciu=True, topics=["binary, hexadecimal", "bitwise operations", "floating point", "Unicode & UTF-8", "endianness"],
              exercises=["Write int → binary/hex converters without bin()/hex()", "Explain why 0.1 + 0.2 != 0.3"],
              resources=[R("CS50x", "https://cs50.harvard.edu/x/", "course")]),
            M("p3m2", "Computer architecture & memory", track="cs", ciu=True, topics=["CPU, registers, instructions", "memory hierarchy & caches", "stack vs heap", "how a program is executed"],
              resources=[R("Nand2Tetris", "https://www.nand2tetris.org/", "course")]),
            M("p3m3", "Operating systems", track="cs", ciu=True, topics=["processes & threads", "scheduling", "concurrency & locks", "file systems", "virtual memory"],
              resources=[R("Operating Systems: Three Easy Pieces (free)", "https://pages.cs.wisc.edu/~remzi/OSTEP/")]),
            M("p3m4", "Networking fundamentals", track="cs", ciu=True, topics=["OSI/TCP-IP layers", "IP, TCP, UDP", "DNS", "HTTP", "sockets in Python"],
              resources=[R("Beej's Guide to Network Programming", "https://beej.us/guide/bgnet/")]),
            M("p3m5", "Complexity: Big-O", track="dsa", ciu=True, topics=["asymptotic analysis", "best/average/worst case", "amortised analysis"], exercises=["Classify 10 of your Phase 1 functions by Big-O"]),
            M("p3m6", "Core data structures", track="dsa", ciu=True, topics=["arrays & dynamic arrays", "linked lists", "stacks & queues", "hash tables"], exercises=["Implement each with tests; then solve 2–3 problems per structure (CIU)"]),
            M("p3m7", "Searching, sorting & recursion", track="dsa", ciu=True, topics=["binary search", "selection/insertion sort", "merge sort, quicksort, heapsort", "recursion & backtracking"]),
            M("p3m8", "Trees & graphs", track="dsa", ciu=True, topics=["BST", "heaps/priority queues", "tries", "traversals: pre/in/post-order, BFS, DFS", "graph representations", "shortest paths"]),
            M("p3m9", "Dynamic programming & problem solving", track="dsa", ciu=True, topics=["memoisation vs tabulation", "classic DP problems", "problem-solving framework: clarify → examples → brute force → optimise → test"],
              resources=[R("Coding Interview University", CIU_URL, "repo"), R("LeetCode practice", "https://leetcode.com/", "practice")]),
            M("p3m10", "Databases & languages", track="cs", topics=["indexes & B-trees", "transactions", "how interpreters & compilers work", "tokenising & parsing"],
              resources=[R("Crafting Interpreters (free)", "https://craftinginterpreters.com/")]),
        ],
        "milestones": [
            {"id": "p3-ds", "text": "Own tested implementations of: dynamic array, linked list, stack, queue, hash table, BST, heap", "auto": None},
            {"id": "p3-algos", "text": "Implement binary search, merge sort, quicksort, BFS, DFS from memory", "auto": None},
            {"id": "p3-problems", "text": "Solve 50 practice problems across topics (2–3 per topic, revisited later, CIU-style)", "auto": None},
            {"id": "p3-explain", "text": "Explain in your journal what happens between typing a URL and seeing a page", "auto": None},
        ],
        "projects": [
            {"id": "p3-proj-1", "title": "Tiny interpreter", "skills": ["tokenising", "parsing", "recursion"], "description": "An arithmetic expression evaluator with variables — tokenizer, recursive-descent parser, evaluator."},
            {"id": "p3-proj-2", "title": "Multithreaded port checker for your own machine", "skills": ["sockets", "threads"], "description": "Check which ports are open on localhost only; measure the speed-up from threads."},
        ],
    },
    {
        "id": "p4", "number": 4, "title": "Cybersecurity", "track": "security",
        "summary": "Linux and the command line, networking for security, cryptography, web application security (OWASP Top 10), vulnerability analysis and ethical hacking — practised only in legal, authorised labs.",
        "prerequisites": ["Phase 3 networking & OS modules", "Comfortable with Python scripting and the command line"],
        "objectives": ["Operate fluently in a Linux shell", "Explain how authentication and encryption protect data", "Find and fix OWASP Top 10 issues in your own code", "Work methodically in authorised lab environments"],
        "modules": [
            M("p4m1", "Linux & command line", topics=["filesystem & permissions", "processes", "bash scripting", "ssh"], resources=[R("OverTheWire: Bandit", "https://overthewire.org/wargames/bandit/", "practice"), R("The Missing Semester", "https://missing.csail.mit.edu/", "course")]),
            M("p4m2", "Networking for security", topics=["TCP/IP deep dive", "DNS, HTTP, HTTPS/TLS", "packet capture with Wireshark", "firewalls"]),
            M("p4m3", "Authentication & cryptography", topics=["hashing vs encryption", "salting & password storage", "symmetric (AES) vs asymmetric (RSA, ECC)", "TLS", "why lesson 31's cipher is weak"],
              exercises=["Break a substitution cipher with frequency analysis", "Store passwords correctly with a slow hash"], resources=[R("Cryptopals challenges", "https://cryptopals.com/", "practice")]),
            M("p4m4", "Web application security", topics=["OWASP Top 10", "injection & SQLi", "XSS, CSRF", "authentication flaws", "secure coding"],
              resources=[R("OWASP Top 10", "https://owasp.org/www-project-top-ten/"), R("PortSwigger Web Security Academy", "https://portswigger.net/web-security", "practice")]),
            M("p4m5", "Vulnerability analysis & ethical hacking", topics=["reconnaissance", "scanning", "exploitation basics", "reporting", "legal & ethical boundaries"],
              resources=[R("TryHackMe (guided labs)", "https://tryhackme.com/", "practice")]),
        ],
        "milestones": [
            {"id": "p4-bandit", "text": "Complete OverTheWire Bandit levels 0–20", "auto": None},
            {"id": "p4-owasp", "text": "Find and fix an injection flaw and an XSS flaw in an app YOU wrote", "auto": None},
            {"id": "p4-lab", "text": "Complete a beginner path in an authorised lab platform and write up your methodology", "auto": None},
        ],
        "projects": [
            {"id": "p4-proj-1", "title": "Password manager (learning project)", "skills": ["cryptography library", "key derivation", "threat modelling"], "description": "Encrypt a vault with a key derived from a master password; document the threat model and limitations."},
            {"id": "p4-proj-2", "title": "Log analyser", "skills": ["regex", "files", "networking"], "description": "Parse web server logs to flag brute-force attempts and suspicious requests."},
        ],
    },
    {
        "id": "p5", "number": 5, "title": "Artificial Intelligence & LLMs", "track": "ai",
        "summary": "The maths and mechanics behind models like ChatGPT — from linear algebra and gradient descent to tokenisation, embeddings, attention and transformers — ending with your own small language model.",
        "prerequisites": ["Phase 1–3 (Python, data structures, Big-O)", "High-school algebra (we build the rest)"],
        "objectives": ["Explain and implement gradient descent and backpropagation", "Explain tokenisation, embeddings and self-attention", "Train a small transformer language model from scratch", "Understand fine-tuning, RAG, quantisation and evaluation"],
        "modules": [
            M("p5m1", "Linear algebra", topics=["vectors & dot products", "matrices & matrix multiplication", "transpose (see lesson 23!)", "linear transformations"],
              resources=[R("3Blue1Brown — Essence of linear algebra", "https://www.3blue1brown.com/topics/linear-algebra", "video"), R("Khan Academy — Linear algebra", "https://www.khanacademy.org/math/linear-algebra", "course")]),
            M("p5m2", "Probability, statistics & calculus", topics=["distributions, expectation", "softmax & cross-entropy", "derivatives & the chain rule", "partial derivatives & gradients"]),
            M("p5m3", "Machine learning basics", topics=["training vs test data", "linear & logistic regression", "loss functions", "overfitting & regularisation", "gradient descent"]),
            M("p5m4", "Neural networks", topics=["neurons & layers", "activation functions", "backpropagation", "build an autograd engine"],
              resources=[R("Karpathy — Neural Networks: Zero to Hero", "https://karpathy.ai/zero-to-hero.html", "course"), R("3Blue1Brown — Neural networks", "https://www.3blue1brown.com/topics/neural-networks", "video")]),
            M("p5m5", "NLP: tokens & embeddings", topics=["tokenisation (BPE)", "word embeddings", "positional embeddings", "language modelling objective"]),
            M("p5m6", "Transformers & attention", topics=["self-attention", "multi-head attention", "transformer blocks", "training & inference (sampling, temperature)"],
              resources=[R("Attention Is All You Need (paper)", "https://arxiv.org/abs/1706.03762", "paper"), R("The Illustrated Transformer", "https://jalammar.github.io/illustrated-transformer/"), R("nanoGPT", "https://github.com/karpathy/nanoGPT", "repo")]),
            M("p5m7", "LLM engineering", topics=["fine-tuning", "retrieval-augmented generation (RAG)", "quantisation", "evaluation"], resources=[R("Hugging Face LLM course", "https://huggingface.co/learn/llm-course", "course")]),
        ],
        "milestones": [
            {"id": "p5-autograd", "text": "Implement a tiny autograd engine and train an MLP with it", "auto": None},
            {"id": "p5-attention", "text": "Implement scaled dot-product attention in NumPy and explain each matrix's shape", "auto": None},
            {"id": "p5-gpt", "text": "Train a character-level transformer that generates text", "auto": None},
        ],
        "projects": [
            {"id": "p5-proj-1", "title": "Build-your-own GPT", "skills": ["PyTorch", "attention", "training loops"], "description": "A small transformer language model trained on text you choose, with a written explanation of every component."},
            {"id": "p5-proj-2", "title": "RAG over your learning journal", "skills": ["embeddings", "vector search", "LLM APIs"], "description": "Ask questions about your own notes; evaluate answer quality."},
        ],
    },
]
