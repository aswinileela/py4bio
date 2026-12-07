MODULE = {
    "id": "m1",
    "title": "Module 1: Introduction to Python",
    "icon": "🐍",
    "summary": "What programming is, why biologists program, an overview of Python, and your first print() statements, indentation and variables.",
    "exercises": [
        {
            "id": "m1_e1",
            "title": "Print your name",
            "question": "Make a Python program that prints your name.\n\nTo make the answer checkable, print the name `Ada Lovelace` exactly.",
            "starter_code": "# Answer here\n",
            "check_type": "exact",
            "expected_output": "Ada Lovelace",
            "expected_description": "Ada Lovelace",
            "hints": [
                "Use the `print()` function.",
                "Text must be surrounded by quotes: `print(\"...\")`.",
            ],
            "solution": "print(\"Ada Lovelace\")",
            "topic": "print",
        },
        {
            "id": "m1_e2",
            "title": "First and last name with a separator",
            "question": "Write a Python program that prints the first name `Ada` and the last name `Lovelace` with a ` / ` between them (so the output is `Ada / Lovelace`).\n\nStore the names in two variables, `first` and `last`, and print them.",
            "starter_code": "first = \"Ada\"\nlast = \"Lovelace\"\n# Answer here\n",
            "check_type": "exact",
            "expected_output": "Ada / Lovelace",
            "expected_description": "Ada / Lovelace",
            "hints": [
                "`print()` can take several arguments separated by commas.",
                "Use the `sep` argument to change what goes between them.",
                "`sep=\" / \"` puts a space, a slash and a space between the values.",
            ],
            "solution": "first = \"Ada\"\nlast = \"Lovelace\"\nprint(first, last, sep=\" / \")",
            "topic": "print",
        },
        {
            "id": "m1_e3",
            "title": "Store a DNA sequence",
            "question": "Assign the DNA sequence `ATTCGAGG` to a variable called `my_dna` and print it.",
            "starter_code": "# Answer here\n",
            "check_type": "exact",
            "expected_output": "ATTCGAGG",
            "expected_description": "ATTCGAGG",
            "hints": [
                "Assignment uses a single equal sign: `name = value`.",
                "The sequence is text, so put it in quotes. Then call `print(my_dna)`.",
            ],
            "solution": "my_dna = \"ATTCGAGG\"\nprint(my_dna)",
            "topic": "variables",
        },
        {
            "id": "m1_e4",
            "title": "Fix the indentation",
            "question": "The code below raises an `IndentationError`. Fix it so that it prints `Five is greater than two!`.",
            "starter_code": "if 5 > 2:\nprint(\"Five is greater than two!\")\n",
            "check_type": "exact",
            "expected_output": "Five is greater than two!",
            "expected_description": "Five is greater than two!",
            "hints": [
                "The line after `if ...:` must be indented.",
                "Add four spaces before `print`.",
            ],
            "solution": "if 5 > 2:\n    print(\"Five is greater than two!\")",
            "topic": "indentation",
        },
    ],
}

LESSON = {
    "intro": (
        "Welcome to **Python for Biologists**. In this unit we learn the programming language Python, "
        "a fundamental tool for data science and machine learning.\n\n"
        "**Objectives** - by the end of this unit you should be able to:\n\n"
        "- Edit and run Python code\n"
        "- Write file-processing Python programs that produce output to the terminal and/or external files\n"
        "- Create stand-alone Python programs to process biological data\n"
        "- Know how to develop your skills in Python\n\n"
        "**Aims** - during this unit you will learn how to:\n\n"
        "- Create and use variables\n"
        "- List the most common data types in Python\n"
        "- Use different data structures in Python\n"
        "- Use conditions to execute specific code blocks\n"
        "- Employ loops to repeat code blocks\n"
        "- Manipulate strings\n"
        "- Build functions\n"
        "- Read a file and write to a file in Python"
    ),
    "sections": [
        {
            "heading": "1. Introduction to Python",
            "content": (
                "Python is one of the most popular programming languages for machine learning, both in academia and in industry. "
                "It is a high-level, cross-platform, open-source language released under a GPL-compatible license. "
                "The Python Software Foundation (PSF), a non-profit organization, holds the copyright of Python.\n\n"
                "Guido van Rossum conceived Python in the late 1980s. It was released in 1991 at Centrum Wiskunde & Informatica (CWI) "
                "in the Netherlands as a successor to the ABC language. He named it after the comedy show "
                "*Monty Python's Flying Circus* (and not after the snake).\n\n"
                "In this session you get an introduction to Python and see how learning to program can benefit your research."
            ),
            "examples": [],
        },
        {
            "heading": "1.1 What is a Programming Language",
            "content": (
                "A programming language is a computer language programmers use to develop software programs, scripts, "
                "or other sets of instructions for computers to execute. Although many languages share similarities, "
                "each has its own **syntax**. Once a programmer learns the language's rules, syntax and structure, "
                "they write the **source code** in a text editor or IDE. Then the programmer often *compiles* the code into "
                "machine language that the computer can understand.\n\n"
                "Scripting languages, which do not require a compiler, use an **interpreter** to execute the script. "
                "Python is an interpreted language."
            ),
            "examples": [],
        },
        {
            "heading": "1.2 Significance of Programming in Biological Science",
            "content": (
                "To analyze and understand large data sets, programming plays an important role by providing concepts and tools. "
                "Essentially, it is the application of quantitative analytical techniques to model biological systems.\n\n"
                "For example, in genomics, massively parallel sequencing produces huge volumes of data: "
                "a human genome has roughly 20,000-25,000 genes made up of about 3 billion base pairs. "
                "Programming lets us direct a computer to manipulate such large-scale biological datasets, "
                "something that is impossible to do by hand."
            ),
            "examples": [
                {
                    "title": "Counting bases is trivial for a computer",
                    "code": "seq = \"ATGCGTACGTTAGC\"\nprint(\"Length:\", len(seq))\nprint(\"Number of G:\", seq.count(\"G\"))\n",
                    "note": "The same two lines work on a sequence of 3 billion bases, only slower.",
                },
            ],
        },
        {
            "heading": "1.3 Overview of Python as a Programming Language",
            "content": (
                "**Advantages**\n\n"
                "- Python is easy to read, easy to understand and easy to write.\n"
                "- It integrates with other languages such as C, C++ and Java.\n"
                "- Python executes code line by line, so it is easy for the programmer to find where an error occurred.\n"
                "- Python is platform-independent: you can write code once and run it anywhere.\n\n"
                "**Disadvantages**\n\n"
                "- Python is not well suited to developing mobile applications and games.\n"
                "- Python works with an interpreter, which is why it is slower than languages such as C and C++."
            ),
            "examples": [],
        },
        {
            "heading": "2. Getting Started with Python",
            "content": (
                "In this session the objective is to:\n\n"
                "- learn to write very simple programs that produce output to the terminal\n"
                "- become comfortable with editing and running Python code\n"
                "- print/write code in Python\n"
                "- learn the use of quotes in Python\n"
                "- understand the use of indentation in a code block\n\n"
                "This session also introduces many of the technical terms we rely on in later sessions, "
                "using tools for working with text in the context of biological sequence manipulation."
            ),
            "examples": [],
        },
        {
            "heading": "2.1 Installing Python",
            "content": (
                "In this course you do not need to install anything: the original course runs in **Google Colab**, "
                "a web-based interactive computing platform where you write and run Python in a notebook in your browser "
                "(remember to *save a copy in Drive* so your changes are kept). "
                "**Jupyter** notebooks give you the same experience on your own computer. "
                "You can also install Python locally; the process depends on your computer:\n\n"
                "- **Windows:** go to [python.org/downloads/windows](https://www.python.org/downloads/windows/), follow the link to the latest release, then download and run the installer.\n"
                "- **macOS:** go to [python.org/downloads/mac-osx](https://www.python.org/downloads/mac-osx/), follow the link to the latest release, then download and run the installer.\n"
                "- **Linux:** on mainstream distributions such as Ubuntu, Python is probably already installed. "
                "To find out, open a terminal and type `python` (or `python3`). "
                "If it is missing, install it with your package manager, e.g. `sudo apt-get install python3 idle3`.\n\n"
                "This app runs your code for you, so you can just carry on to the next section."
            ),
            "examples": [
                {
                    "title": "Which Python am I running?",
                    "code": "import sys\nprint(sys.version_info.major, \"is the major version\")\n",
                    "note": "Python 3 is the version used throughout this course.",
                },
            ],
        },
        {
            "heading": "2.2 Basic Syntax for the Python Language",
            "content": "Syntax is one of the basic requirements we must know to code in any language. The following subsections cover the essentials.",
            "examples": [],
        },
        {
            "heading": "2.2.1 Printing to the Screen",
            "content": (
                "We can display a value on the screen using the `print()` function.\n\n"
                "Let's look at the parts of this line of code:\n\n"
                "- The whole line is called a **statement**.\n"
                "- `print` is the name of a **function**. It tells Python, in vague terms, what we want to do - here, print some text. "
                "The function name is always followed by parentheses.\n"
                "- The bits inside the parentheses are the **arguments** of the function. Here there is just one argument "
                "(later we meet functions with several arguments, separated by commas)."
            ),
            "examples": [
                {"title": "Hello World", "code": "print(\"Hello World!\")\n", "note": ""},
            ],
        },
        {
            "heading": "2.2.2 Quotes are Important",
            "content": (
                "In Python, strings are always surrounded by quotes. That is how Python tells the difference between "
                "instructions (like the function name) and data (the thing we want to print). "
                "We can use either single or double quotes - Python happily accepts both. The two statements below behave identically.\n\n"
                "A **string** is the word we use for a bit of text in a program (a string of characters).\n\n"
                "The `print` function can also receive several elements, and you can change the separator with `sep`."
            ),
            "examples": [
                {
                    "title": "Single or double quotes",
                    "code": "print(\"Hello World!\")\nprint('Hello World!')\n",
                    "note": "Both lines print the same text.",
                },
                {
                    "title": "Several arguments",
                    "code": "print(\"Hello\", \"World!\")\n",
                    "note": "By default the arguments are separated by a space.",
                },
                {
                    "title": "Change the separator",
                    "code": "print(\"Hello\", \"World!\", sep=\",\")\n",
                    "note": "`sep` replaces the space with a comma.",
                },
            ],
        },
        {
            "heading": "2.2.3 Script Mode Programming",
            "content": (
                "Invoking the interpreter with a script parameter begins execution of the script and continues until the script finishes; "
                "then the interpreter is no longer active. Python script files have the extension `.py`.\n\n"
                "To run a script named `test.py` from the command-line shell, first make the file executable "
                "(Linux/macOS), then run it:\n\n"
                "```bash\nchmod +x test.py\npython test.py\n```\n\n"
                "**Note:** to run a shell command inside Google Colab you prefix it with an exclamation mark, e.g. `!python test.py`. "
                "That is a Colab/Jupyter feature, not Python, so it is not runnable in this app."
            ),
            "examples": [
                {
                    "title": "Contents of a tiny script (test.py)",
                    "code": "# test.py\nprint(\"Running as a script\")\n",
                    "note": "Saved as test.py, this is what `python test.py` would execute.",
                },
            ],
        },
        {
            "heading": "2.2.4 Reserved Words",
            "content": (
                "Just as natural language has words with fixed meaning, a programming language has predefined words called "
                "**reserved words** or **keywords**. Each keyword has a well-defined syntax and is used to build programming logic. "
                "Reserved words cannot be used as constants, variable names or any other identifier.\n\n"
                "Python 3 has about 35 keywords (33 in older versions, the exact number varies slightly by version). "
                "You can list them with `help(\"keywords\")`, or from code with the `keyword` module."
            ),
            "examples": [
                {"title": "List the keywords", "code": "help(\"keywords\")\n", "note": ""},
                {
                    "title": "Keywords from the keyword module",
                    "code": "import keyword\nprint(keyword.kwlist)\nprint(keyword.iskeyword(\"if\"), keyword.iskeyword(\"dna\"))\n",
                    "note": "`if` is reserved, `dna` is not, so `dna` can be a variable name.",
                },
            ],
        },
        {
            "heading": "2.2.5 Indentation in Python",
            "content": (
                "Indentation refers to the spaces at the beginning of a code line. In many languages indentation is only for readability; "
                "in Python it is very important, because Python uses indentation to indicate a **block** of code.\n\n"
                "Python gives an error if you skip the indentation. "
                "The number of spaces is up to you; the most common is four, but it must be at least one, "
                "and you must be consistent within a block."
            ),
            "examples": [
                {
                    "title": "A correctly indented block",
                    "code": "if 5 > 2:\n  print(\"Five is greater than two!\")\n",
                    "note": "",
                },
                {
                    "title": "Skipping the indentation gives an error",
                    "code": "if 5 > 2:\nprint(\"Five is greater than two!\")\n",
                    "note": "IndentationError: expected an indented block.",
                    "intentional_error": True,
                },
                {
                    "title": "One space is enough",
                    "code": "if 5 > 2:\n print(\"Five is greater than two!\")\n",
                    "note": "",
                },
                {
                    "title": "Eight spaces also works",
                    "code": "if 5 > 2:\n        print(\"Five is greater than two!\")\n",
                    "note": "Prefer four spaces in real code.",
                },
            ],
        },
        {
            "heading": "2.2.6 Assigning Values to Variables",
            "content": (
                "Assigning a value to a variable is done with the variable name, an equal sign and the value. "
                "Note that the value `\"1234\"` below is a string (it is in quotes), not a number. "
                "Also, a line must not start with stray spaces: that would be an indentation error."
            ),
            "examples": [
                {
                    "title": "A DNA sequence in a variable",
                    "code": "my_dna = \"ATTCGAGG\"\nprint(my_dna)\n",
                    "note": "",
                },
                {
                    "title": "Digits in quotes are text",
                    "code": "x = \"1234\"\nprint(x)\n",
                    "note": "",
                },
            ],
        },
        {
            "heading": "2.3 Exercises",
            "content": (
                "Practice what you have learned using the exercises for this module. "
                "In the original notebook you were asked to (1) print your name, and (2) print your first and last name with \" / \" between them. "
                "Here they use fixed names so your answer can be checked automatically; two extra exercises cover variables and indentation."
            ),
            "examples": [],
        },
        {
            "heading": "Further Reading",
            "content": (
                "**Official Documentation**\n\n"
                "- [Python 3 Tutorial](https://docs.python.org/3/tutorial/) - authoritative starting point; work through chapters 1-4\n"
                "- [Python built-in functions](https://docs.python.org/3/library/functions.html) - `print()`, `len()`, `type()`, `range()` reference\n\n"
                "**Free Courses**\n\n"
                "- [Software Carpentry - Programming with Python](https://swcarpentry.github.io/python-novice-inflammation/) - free lessons used at universities worldwide\n"
                "- [Rosalind bioinformatics challenges](https://rosalind.info/problems/list-view/) - solve real bioinformatics problems in Python\n\n"
                "**Books**\n\n"
                "- *Python for Biologists* by Dr Martin Jones - free chapters at [pythonforbiologists.com](https://pythonforbiologists.com)"
            ),
            "examples": [],
        },
    ],
}
