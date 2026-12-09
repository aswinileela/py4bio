MODULE = {
    "id": "m6",
    "title": "Module 6: File Management, Error Handling & Packages",
    "icon": "📂",
    "summary": "Read and write files, handle runtime errors with try/except, and use packages such as math and numpy.",
    "exercises": [
        {
            "id": "m6_e1",
            "title": "Print the myDNA FASTA file",
            "question": "Write a script to open the myDNA FASTA file (`m6_myDNA.fasta`) and print its content.",
            "starter_code": "# Answer here\nmydna = open(\"m6_myDNA.fasta\", \"r\")\n",
            "check_type": "contains",
            "expected_output": ">seq1 human_insulin_fragment\nATGGCCCTGTGGATGCGCCTCCTGCCCCTGCTGGCGCTGCTGGCC\nCTCTGGGGACCTGACCCAGCC\n>seq2 gfp_fragment\nATGAGTAAAGGAGAAGAACTTTTCACTGGAGTTGTCCCAATTCTT\n>seq3 test_sequence\nGATTACAGATTACAGATTACA",
            "expected_description": "The whole file printed: all three identifier lines and all their sequence lines, ending with GATTACAGATTACAGATTACA",
            "hints": [
                "A file object has a method that returns the whole text of the file as one string.",
                "The method is read(). Store its result in a variable, then print that variable (not the file object).",
            ],
            "solution": "mydna = open(\"m6_myDNA.fasta\", \"r\")\nread_contents = mydna.read()\nprint(read_contents)\n",
            "topic": "File management",
        },
        {
            "id": "m6_e2",
            "title": "Print the identifier lines",
            "question": "Write a script that reads the myDNA FASTA file and prints all the identifier lines (the lines starting with `>`). Use `.strip()` on each line so no blank lines are printed between them.",
            "starter_code": "# Answer here\nmydna = open(\"m6_myDNA.fasta\", \"r\")\nfor line in mydna:\n    pass  # replace this\n",
            "check_type": "exact",
            "expected_output": ">seq1 human_insulin_fragment\n>seq2 gfp_fragment\n>seq3 test_sequence",
            "expected_description": "The three identifier lines, one per line",
            "hints": [
                "Loop over the file object: each line is a string.",
                "Strings have a method startswith() that answers True or False. Use it in an if statement.",
                "Each line ends with a newline character; strip() removes it. Call it on the line before printing.",
            ],
            "solution": "mydna = open(\"m6_myDNA.fasta\", \"r\")\nfor line in mydna:\n    if line.startswith(\">\"):\n        print(line.strip())\n",
            "topic": "File management",
        },
        {
            "id": "m6_e3",
            "title": "Count the sequences",
            "question": "How many sequences (identifier lines) are in `m6_myDNA.fasta`? Print the number.",
            "starter_code": "count = 0\nwith open(\"m6_myDNA.fasta\") as f:\n    for line in f:\n        pass  # replace this\nprint(count)\n",
            "check_type": "number",
            "expected_output": "3",
            "expected_description": "3",
            "hints": [
                "Every sequence starts with one line beginning with >.",
                "Use an if statement with startswith() to spot identifier lines, and add 1 to count each time.",
            ],
            "solution": "count = 0\nwith open(\"m6_myDNA.fasta\") as f:\n    for line in f:\n        if line.startswith(\">\"):\n            count += 1\nprint(count)\n",
            "topic": "File management",
        },
        {
            "id": "m6_e4",
            "title": "Catch a ZeroDivisionError",
            "question": "Divide 7 by 0 inside a `try` block. In the `except ZeroDivisionError` block print `Cannot divide by zero`.",
            "starter_code": "try:\n    result = 7 / 0\n    print(result)\n# add the except block here\n",
            "check_type": "exact",
            "expected_output": "Cannot divide by zero",
            "expected_description": "Cannot divide by zero",
            "hints": [
                "The structure is try: ... except ZeroDivisionError: ...",
                "Remember the colon and the indentation.",
            ],
            "solution": "try:\n    result = 7 / 0\n    print(result)\nexcept ZeroDivisionError:\n    print(\"Cannot divide by zero\")\n",
            "topic": "Error handling",
        },
        {
            "id": "m6_e5",
            "title": "Open a missing file safely",
            "question": "Try to open `no_such_file.fasta` for reading. Catch the `FileNotFoundError` and print `File not found`.",
            "starter_code": "try:\n    f = open(\"no_such_file.fasta\")\n    print(f.read())\n# add the except block here\n",
            "check_type": "exact",
            "expected_output": "File not found",
            "expected_description": "File not found",
            "hints": [
                "Opening a file that does not exist raises an error named FileNotFoundError. Use that name after except.",
                "Put the print statement inside the except block, indented under it.",
            ],
            "solution": "try:\n    f = open(\"no_such_file.fasta\")\n    print(f.read())\nexcept FileNotFoundError:\n    print(\"File not found\")\n",
            "topic": "Error handling",
        },
        {
            "id": "m6_e6",
            "title": "Factorial with math",
            "question": "Import the `math` package and print the factorial of 5.",
            "starter_code": "# import math and print math.factorial(5)\n",
            "check_type": "number",
            "expected_output": "120",
            "expected_description": "120",
            "hints": [
                "Start with import math.",
                "Use dot notation: math.factorial(...)",
            ],
            "solution": "import math\nprint(math.factorial(5))\n",
            "topic": "Packages",
        },
        {
            "id": "m6_e7",
            "title": "Mean of GC percentages with numpy",
            "question": "Import numpy as `np` and print the mean of the GC percentages `[40, 45, 50, 55, 60]`.",
            "starter_code": "gc = [40, 45, 50, 55, 60]\n# import numpy as np and print the mean\n",
            "check_type": "number",
            "expected_output": "50.0",
            "expected_description": "50.0",
            "hints": [
                "import numpy as np",
                "np.mean(gc)",
            ],
            "solution": "import numpy as np\ngc = [40, 45, 50, 55, 60]\nprint(np.mean(gc))\n",
            "topic": "Packages",
        },
    ],
}

LESSON = {
    "intro": (
        "Welcome to Module 6. In this module we learn how to **open and read files** in Python, "
        "how to **handle errors** (exceptions) so a program does not simply crash, and how to "
        "**use packages** written by other people.\n\n"
        "In Colab you upload files to the session folder; here the files used in the examples "
        "(`m6_file.txt` and `m6_myDNA.fasta`) are already in your working folder."
    ),
    "sections": [
        {
            "heading": "10. File Management",
            "content": (
                "In this session, we will learn how to open a file in the Python environment. "
                "You will also learn how to read from the file using Python's built-in functions.\n\n"
                "The objective of this session is to:\n\n"
                "- be familiar with the basics of file management in Python\n"
                "- know how to manipulate files in Python"
            ),
            "examples": [],
        },
        {
            "heading": "10.1 Reading text from a file",
            "content": (
                "The Python function that carries out the job of opening a file is called `open`. "
                "It takes one argument, a string which contains the name of the file, and returns a **file object**. "
                "A file object represents a file on your computer's hard drive."
            ),
            "examples": [
                {
                    "title": "Opening a file",
                    "code": "my_file = open(\"m6_file.txt\")\nprint(\"File opened\")",
                    "note": "In the Colab notebook the file is called file.txt; here it is m6_file.txt.",
                },
                {
                    "title": "Reading the contents",
                    "code": "my_file = open(\"m6_file.txt\")\nfile_contents = my_file.read()\nprint(file_contents)",
                    "note": "The file object has a read() method. It takes no arguments and returns a string, which we can store in a variable and print like any other string.",
                },
                {
                    "title": "Explicit mode",
                    "code": "file1 = open(\"m6_file.txt\", \"r\")\nprint(file1.read())",
                    "note": "By default files are opened in read mode (they cannot be modified). This is equivalent to open(name) because \"r\" is the default.",
                },
                {
                    "title": "Reading line by line",
                    "code": "my_file = open(\"m6_file.txt\")\nfor line in my_file:\n    print(line.strip())\nmy_file.close()",
                    "note": "A file object can be looped over: each iteration gives one line. strip() removes the newline at the end. close() frees the file when you are done.",
                },
                {
                    "title": "Using with (automatic closing)",
                    "code": "with open(\"m6_file.txt\") as f:\n    lines = f.readlines()\nprint(len(lines))\nprint(lines[0])",
                    "note": "The with statement closes the file for you, even if an error happens.",
                },
            ],
        },
        {
            "heading": "File modes",
            "content": (
                "Here, we explicitly specify the mode by passing the `\"r\"` argument, which means the file is opened for reading. "
                "The available modes are:\n\n"
                "| Mode | Description |\n"
                "|------|-------------|\n"
                "| `r` | Open a file for reading. (default) |\n"
                "| `w` | Open a file for writing. Creates a new file if it does not exist or truncates the file if it exists. |\n"
                "| `x` | Open a file for exclusive creation. If the file already exists, the operation fails. |\n"
                "| `a` | Open a file for appending at the end of the file without truncating it. Creates a new file if it does not exist. |\n"
                "| `t` | Open in text mode. (default) |\n"
                "| `b` | Open in binary mode. |\n"
                "| `+` | Open a file for updating (reading and writing). |"
            ),
            "examples": [],
        },
        {
            "heading": "10.2 Files, contents and file names",
            "content": (
                "When learning to work with files it is very easy to get confused between a file object, a file name, and the contents of a file. "
                "Take a look at the following bit of code:\n\n"
                "```python\n"
                "my_file_name = \"m6_file.txt\"\n"
                "my_file = open(my_file_name)\n"
                "my_file_contents = my_file.read()\n"
                "```\n\n"
                "What is going on here?\n\n"
                "- On line 1, we store the string `m6_file.txt` in the variable `my_file_name`.\n"
                "- On line 2, we use the variable `my_file_name` as the argument to the `open` function, and store the resulting file object in the variable `my_file`.\n"
                "- On line 3, we call the `read` method on the variable `my_file`, and store the resulting string in the variable `my_file_contents`.\n\n"
                "The important thing to understand is that there are three separate variables which have different types and store three very different things:\n\n"
                "- `my_file_name` is a string, and it stores the name of a file on disk.\n"
                "- `my_file` is a file object, and it represents the file itself.\n"
                "- `my_file_contents` is a string, and it stores the text that is in the file."
            ),
            "examples": [
                {
                    "title": "Three variables, three types",
                    "code": "my_file_name = \"m6_file.txt\"\nmy_file = open(my_file_name)\nmy_file_contents = my_file.read()\nprint(type(my_file_name))\nprint(type(my_file))\nprint(type(my_file_contents))",
                    "note": "",
                },
                {
                    "title": "Common error 1: read() on the file name",
                    "code": "my_file_name = \"m6_file.txt\"\nmy_contents = my_file_name.read()",
                    "note": "read is a method that only works on file objects, not on strings. This raises an AttributeError.",
                    "intentional_error": True,
                },
                {
                    "title": "Common error 2: printing the file object",
                    "code": "my_file_name = \"m6_file.txt\"\nmy_file = open(my_file_name)\nprint(my_file)",
                    "note": "This does not fail, but prints a description of the file object instead of the text. We meant to print the file contents.",
                },
            ],
        },
        {
            "heading": "10.3 Opening and Reading a File in Different Modes",
            "content": "Here are a few simple examples of how to open a file in different modes.",
            "examples": [
                {
                    "title": "Read mode and write mode",
                    "code": "file1 = open(\"m6_file.txt\")        # equivalent to 'r' or 'rt'\nprint(file1.mode)\nfile1.close()\n\nfile2 = open(\"m6_new.txt\", \"w\")   # write in text mode\nprint(file2.mode)\nfile2.close()",
                    "note": "Warning: opening an existing file with \"w\" erases its contents. We use a new file name here to be safe. The working folder is temporary, so files you write here are deleted after the run.",
                },
                {
                    "title": "Writing, appending and reading back",
                    "code": "with open(\"m6_new.txt\", \"w\") as f:\n    f.write(\"ATGC\\n\")\n\nwith open(\"m6_new.txt\", \"a\") as f:\n    f.write(\"GGCC\\n\")\n\nwith open(\"m6_new.txt\", \"r\") as f:\n    print(f.read())",
                    "note": "\"w\" starts a fresh file; \"a\" adds to the end without deleting what is there.",
                },
                {
                    "title": "Open a file and read its content",
                    "code": "# open a file\nfile = open(\"m6_file.txt\", \"r\")\n\n# read the file\nread_content = file.read()\nprint(read_content)",
                    "note": "",
                },
                {
                    "title": "Exclusive creation with x",
                    "code": "try:\n    f = open(\"m6_file.txt\", \"x\")\nexcept FileExistsError:\n    print(\"The file already exists, so x mode failed\")",
                    "note": "Mode x refuses to overwrite an existing file.",
                },
            ],
        },
        {
            "heading": "10.4 Exercises",
            "content": (
                "The exercises use the myDNA FASTA file, `m6_myDNA.fasta`. A FASTA file stores each sequence as an identifier line starting with `>` followed by the sequence lines.\n\n"
                "Take a look at it first:"
            ),
            "examples": [
                {
                    "title": "The myDNA FASTA file",
                    "code": "with open(\"m6_myDNA.fasta\") as f:\n    print(f.read())",
                    "note": "1. Write a script to open the myDNA FASTA file and print its content. 2. Write a script that reads the myDNA FASTA file and prints all the identifier lines (the lines starting with >). Try both in the exercise section.",
                },
            ],
        },
        {
            "heading": "11. Error Handling",
            "content": (
                "In this session, we will learn about error handling or exceptions in Python. We will cover the different types of exceptions in Python.\n\n"
                "The objective of this session is to:\n\n"
                "- understand different types of exceptions in Python\n"
                "- manage and troubleshoot Python errors"
            ),
            "examples": [],
        },
        {
            "heading": "11.1 Python Logical Errors (Exceptions)",
            "content": (
                "Errors that occur at runtime (after passing the syntax test) are called **exceptions** (they are different from syntax errors, which are found before the program starts).\n\n"
                "For instance, they occur when we:\n\n"
                "- try to open a file (for reading) that does not exist (`FileNotFoundError`)\n"
                "- try to divide a number by zero (`ZeroDivisionError`)\n"
                "- try to import a module that does not exist (`ImportError`) and so on.\n\n"
                "Whenever these types of runtime errors occur, Python creates an exception object. "
                "If not handled properly, it prints a traceback of that error along with some details about why it occurred.\n\n"
                "Let's look at how Python treats these errors:"
            ),
            "examples": [
                {
                    "title": "ZeroDivisionError",
                    "code": "divide_by_zero = 7 / 0",
                    "note": "While trying to divide 7 / 0, the program throws a system exception, ZeroDivisionError. It is not possible to divide a number by 0.",
                    "intentional_error": True,
                },
                {
                    "title": "FileNotFoundError",
                    "code": "f = open(\"does_not_exist.fasta\")",
                    "note": "Opening a file that is not there raises FileNotFoundError.",
                    "intentional_error": True,
                },
            ],
        },
        {
            "heading": "11.2 Python Built-in Exceptions",
            "content": (
                "Illegal operations can raise exceptions. There are plenty of built-in exceptions in Python that are raised when the corresponding errors occur. "
                "We can view all the built-in exceptions using the built-in `locals()` function as follows. "
                "Here, `locals()[\"__builtins__\"]` returns a module of built-in exceptions, functions and attributes, and `dir` lets us list these attributes as strings."
            ),
            "examples": [
                {
                    "title": "Listing the built-ins",
                    "code": "import builtins\nnames = dir(builtins)\nprint(len(names) > 100)\nerrors = [n for n in names if n.endswith(\"Error\")]\nprint(errors[:10])",
                    "note": "In Colab: print(dir(locals()['__builtins__'])). Here we import builtins explicitly and filter the names ending in Error.",
                },
                {
                    "title": "Common errors in action",
                    "code": "tests = [\n    lambda: [1, 2, 3][10],\n    lambda: int(\"ATGC\"),\n    lambda: \"ATGC\".foo,\n    lambda: 1 / 0,\n    lambda: {\"a\": 1}[\"b\"],\n]\nfor t in tests:\n    try:\n        t()\n    except Exception as e:\n        print(type(e).__name__, \"->\", e)",
                    "note": "IndexError, ValueError, AttributeError, ZeroDivisionError and KeyError, each caught and printed.",
                },
            ],
        },
        {
            "heading": "Common built-in exceptions",
            "content": (
                "Some of the common built-in exceptions in Python programming, along with the errors that cause them:\n\n"
                "| Exception | Raised when |\n"
                "|-----------|-------------|\n"
                "| `AssertionError` | an assert statement fails. |\n"
                "| `AttributeError` | attribute assignment or reference fails. |\n"
                "| `EOFError` | the input() function hits end-of-file condition. |\n"
                "| `FloatingPointError` | a floating point operation fails. |\n"
                "| `GeneratorExit` | a generator's close() method is called. |\n"
                "| `ImportError` | the imported module is not found. |\n"
                "| `IndexError` | the index of a sequence is out of range. |\n"
                "| `MemoryError` | an operation runs out of memory. |\n"
                "| `OSError` | a system operation causes a system-related error. |\n"
                "| `OverflowError` | the result of an arithmetic operation is too large to be represented. |\n"
                "| `RuntimeError` | an error does not fall under any other category. |\n"
                "| `StopIteration` | next() is called and there is no further item to be returned by the iterator. |\n"
                "| `SyntaxError` | the parser encounters a syntax error. |\n"
                "| `IndentationError` | there is incorrect indentation. |\n"
                "| `TabError` | indentation consists of inconsistent tabs and spaces. |\n"
                "| `SystemError` | the interpreter detects an internal error. |\n"
                "| `SystemExit` | sys.exit() is called. |\n"
                "| `ValueError` | a function gets an argument of correct type but improper value. |\n"
                "| `ZeroDivisionError` | the second operand of a division or modulo operation is zero. |"
            ),
            "examples": [
                {
                    "title": "An assert that fails",
                    "code": "dna = \"ATGCX\"\nassert set(dna) <= set(\"ATGC\"), \"Not a valid DNA sequence\"",
                    "note": "AssertionError carries our message.",
                    "intentional_error": True,
                },
            ],
        },
        {
            "heading": "Handling exceptions with try, except and finally",
            "content": (
                "If required, we can also define our own exceptions in Python (see [Python User-defined Exceptions](https://www.programiz.com/python-programming/user-defined-exception)). "
                "We can handle built-in and user-defined exceptions using `try`, `except` and `finally` statements "
                "(see [Python try, except and finally statements](https://www.programiz.com/python-programming/exception-handling)).\n\n"
                "- Code that might fail goes in the `try` block.\n"
                "- If an error occurs, Python jumps to the matching `except` block instead of crashing.\n"
                "- `else` runs only when no error happened.\n"
                "- `finally` always runs, whether or not there was an error."
            ),
            "examples": [
                {
                    "title": "try / except",
                    "code": "try:\n    result = 7 / 0\n    print(result)\nexcept ZeroDivisionError:\n    print(\"You cannot divide by zero\")\nprint(\"The program keeps running\")",
                    "note": "",
                },
                {
                    "title": "Several except blocks, else and finally",
                    "code": "def safe_gc(seq):\n    try:\n        gc = (seq.count(\"G\") + seq.count(\"C\")) / len(seq) * 100\n    except ZeroDivisionError:\n        print(\"Empty sequence\")\n    except AttributeError:\n        print(\"Not a string\")\n    else:\n        print(\"GC% =\", round(gc, 1))\n    finally:\n        print(\"done\")\n\nsafe_gc(\"ATGCGC\")\nsafe_gc(\"\")\nsafe_gc(42)",
                    "note": "finally runs every time. else only runs when there was no exception.",
                },
                {
                    "title": "Reading a file that may not exist",
                    "code": "for name in [\"m6_myDNA.fasta\", \"missing.fasta\"]:\n    try:\n        with open(name) as f:\n            print(name, \"has\", len(f.readlines()), \"lines\")\n    except FileNotFoundError:\n        print(name, \"was not found\")",
                    "note": "",
                },
                {
                    "title": "Raising your own error",
                    "code": "def to_rna(dna):\n    if \"U\" in dna:\n        raise ValueError(\"Sequence already contains U\")\n    return dna.replace(\"T\", \"U\")\n\nprint(to_rna(\"ATGC\"))\ntry:\n    to_rna(\"AUGC\")\nexcept ValueError as e:\n    print(\"Error:\", e)",
                    "note": "raise lets you signal your own problems.",
                },
            ],
        },
        {
            "heading": "12. Packages",
            "content": (
                "Packages are an essential building block in programming. A Python package is a collection of modules. "
                "Modules that are related to each other are mainly put in the same package. "
                "When a module from an external package is required in a program, that package can be imported and its modules can be put to use.\n\n"
                "The objective of this session is to:\n\n"
                "- understand the terminology of Python modules and packages\n"
                "- learn how to install packages in Python\n"
                "- learn how to call or import a package to use its functions"
            ),
            "examples": [],
        },
        {
            "heading": "12.1 What Is a Python Package?",
            "content": (
                "To understand Python packages, we will briefly look at scripts and modules.\n\n"
                "A **script** is something you execute in the shell to accomplish a defined task. To write a script, you type your code into your favourite text editor and save it with the `.py` extension. You can then use the `python` command in a terminal to execute your script.\n\n"
                "A **module**, on the other hand, is a Python program that you import, either in interactive mode or into your other programs. \"Module\" is really an umbrella term for reusable code.\n\n"
                "A Python **package** usually consists of several modules. Physically, a package is a folder containing modules and maybe other folders that themselves may contain more folders and modules. Conceptually, it is a namespace. This simply means that a package's modules are bound together by a package name, by which they may be referenced."
            ),
            "examples": [
                {
                    "title": "A package is a namespace",
                    "code": "import os\nprint(os.__name__)\nprint(os.path.join(\"data\", \"seqs.fasta\"))",
                    "note": "os is a module; os.path is a module inside it, reached by dot notation.",
                },
            ],
        },
        {
            "heading": "12.2 Importing a Python Package",
            "content": (
                "Python comes with a big collection of pre-installed packages known as the **Python Standard Library**. It includes a wide range of tools such as text processing, maths and more.\n\n"
                "We can import a package using the `import` statement: `import <package_name>`. For example, let us import the `math` package.\n\n"
                "When we import the math module, we initialise the math namespace. This means that we can now refer to functions and classes from the math module by way of \"dot notation\"."
            ),
            "examples": [
                {
                    "title": "import math",
                    "code": "import math\n\nprint(math.factorial(3))\nprint(math.sqrt(144))\nprint(math.pi)",
                    "note": "We imported the math module and called the function factorial using dot notation: math.<function>.",
                },
                {
                    "title": "Other ways to import",
                    "code": "from math import log2, ceil\nimport random\n\nprint(log2(8))\nprint(ceil(4.2))\n\nrandom.seed(1)\nbases = random.choices(\"ATGC\", k=5)\nprint(len(bases))",
                    "note": "from ... import brings names in directly, so no prefix is needed. random.seed makes random results repeatable.",
                },
                {
                    "title": "Listing what is installed (pip list)",
                    "code": "from importlib import metadata\nnames = sorted(d.metadata[\"Name\"] for d in metadata.distributions())\nprint(\"numpy\" in [n.lower() for n in names])",
                    "note": "In Colab you run !pip list. In a notebook, a leading ! runs a shell command. This is the Python-only way to see the same information.",
                },
            ],
        },
        {
            "heading": "12.3 Installing a Python Package",
            "content": (
                "How about packages that are not part of the standard library? The official repository for finding and downloading such third-party packages is the **Python Package Index**, usually referred to simply as **PyPI**. "
                "To install packages from PyPI, use the package installer `pip`.\n\n"
                "In a terminal you type:\n\n"
                "```bash\npip install numpy\n```\n\n"
                "In Google Colab (a notebook), put an exclamation mark in front so that the line is run as a shell command: `!pip install numpy`. "
                "In this app the packages you need (numpy, pandas, matplotlib and others) are already installed, and there is no internet access, so installing is not possible here. "
                "You can check that a package is available instead:"
            ),
            "examples": [
                {
                    "title": "Checking that numpy is installed",
                    "code": "import importlib.util\nprint(importlib.util.find_spec(\"numpy\") is not None)",
                    "note": "True means the package is installed and can be imported.",
                },
                {
                    "title": "Importing a package that is not installed",
                    "code": "try:\n    import some_package_that_does_not_exist\nexcept ImportError:\n    print(\"Package missing - install it with pip install <name>\")",
                    "note": "ModuleNotFoundError is a kind of ImportError.",
                },
            ],
        },
        {
            "heading": "12.4 Accessing functions within a Python Package",
            "content": (
                "When importing a Python package, you may assign a short name to reference the package. For example:\n\n"
                "```python\nimport numpy as np\n```\n\n"
                "This line means that we import the numpy package and reference it as `np`. To use any function from numpy, we call it using this syntax: `np.<name of function>`."
            ),
            "examples": [
                {
                    "title": "np.mean",
                    "code": "import numpy as np\n\nprint(np.mean([1, 2, 3, 4, 5]))",
                    "note": "This calculates the mean of the list [1, 2, 3, 4, 5]. The mean function belongs to numpy, therefore we have to prefix mean() with np.",
                },
                {
                    "title": "More numpy functions",
                    "code": "import numpy as np\n\ngc = [40, 45, 50, 55, 60]\nprint(np.median(gc))\nprint(np.max(gc))\nprint(np.std(gc))",
                    "note": "",
                },
                {
                    "title": "Finding out what a package offers",
                    "code": "import math\nprint([n for n in dir(math) if n.startswith(\"s\")])\nprint(math.sqrt.__doc__)",
                    "note": "dir() lists a module's names; __doc__ shows a short description.",
                },
            ],
        },
        {
            "heading": "Further Reading",
            "content": (
                "**Official Documentation**\n\n"
                "- [Reading and writing files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files) - the Python tutorial on `open()`\n"
                "- [Errors and exceptions](https://docs.python.org/3/tutorial/errors.html) - try/except/finally and raising errors\n"
                "- [Built-in exceptions](https://docs.python.org/3/library/exceptions.html) - the complete list\n"
                "- [Python math module](https://docs.python.org/3/library/math.html) and [NumPy documentation](https://numpy.org/doc/)\n"
                "- [Installing packages with pip](https://packaging.python.org/en/latest/tutorials/installing-packages/)\n\n"
                "**Biology context**\n\n"
                "- [NCBI FASTA format specification](https://www.ncbi.nlm.nih.gov/genbank/fastaformat/) - the file format used in this module\n"
                "- [Python for Biologists](https://pythonforbiologists.com) - free chapters on files and error handling\n"
                "- [Biopython](https://biopython.org) - a package for reading FASTA and many other biological formats"
            ),
            "examples": [],
        },
    ],
}
