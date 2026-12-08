"""Module 5: Functions & Loops (functions, while loops and for loops)."""


def _ex(n, title, question, starter, check, expected, desc, hints, solution, topic):
    return {"id": "m5_e%d" % n, "title": title, "question": question, "starter_code": starter,
            "check_type": check, "expected_output": expected, "expected_description": desc,
            "hints": hints, "solution": solution, "topic": topic}


MODULE = {
    "id": "m5",
    "title": "Module 5: Functions & Loops",
    "icon": "🔁",
    "summary": "Write reusable functions and repeat work with while and for loops, including GC-content and codon examples.",
    "exercises": [
        _ex(1, "8.4.1 add_and_print",
            "Create a function named **add_and_print** that adds two numbers together and prints out the result. Call it with `5` and `4` (the function itself should do the printing).",
            "# Write your function and call it below\n", "number", "9", "Prints 9",
            ["Use `def add_and_print(a, b):`.", "Inside the function, `print(a + b)`.", "Call `add_and_print(5, 4)`."],
            "def add_and_print(a, b):\n    print(a + b)\n\nadd_and_print(5, 4)\n", "functions"),
        _ex(2, "8.4.2 add_and_return",
            "Create a function named **add_and_return** that adds two numbers and *returns* the result. Call it with `10` and `32` and print what it returns.",
            "# Write your function and print its result below\n", "number", "42", "Prints 42",
            ["Use `return` instead of `print` inside the function.", "Print the call: `print(add_and_return(10, 32))`."],
            "def add_and_return(a, b):\n    return a + b\n\nprint(add_and_return(10, 32))\n", "functions"),
        _ex(3, "8.4.3 Square and cube",
            "Create a function named **square_and_cube** that takes one number and *returns* both its square and its cube. Call it with `3` and print the two values on one line separated by a single space (for `3` the output looks like `9 27`).",
            "# Write your function and print the two values below\n", "exact", "9 27", "Prints 9 27",
            ["A function can return two values separated by a comma.", "`return num ** 2, num ** 3`", "Unpack: `sq, cu = f(3)` then `print(sq, cu)`."],
            "def square_and_cube(num):\n    return num ** 2, num ** 3\n\nsq, cu = square_and_cube(3)\nprint(sq, cu)\n", "functions"),
        _ex(4, "8.4.4 GC-content function",
            "Create a function `gc_content(seq)` that takes a DNA sequence string and returns the GC-content as a **percentage**. Test it on `\"ATGCGC\"` and print the result. Do not round to a whole number: print the percentage as it is, or rounded to 2 decimals.",
            "# Write your function and print the result below\n", "number", "66.67", "Prints about 66.67",
            ["Count the letters: `seq.count('G') + seq.count('C')`.", "Divide by `len(seq)` and multiply by 100.", "Return the value, then `print(gc_content('ATGCGC'))`."],
            "def gc_content(seq):\n    gc = seq.count('G') + seq.count('C')\n    return gc / len(seq) * 100\n\nprint(gc_content('ATGCGC'))\n", "functions"),
        _ex(5, "8.4.5 GC-content of three sequences (AACTCGTCATCTAC)",
            "The `gc_content` function from the previous exercise is already defined in the editor. Use it to calculate the GC-content (%) of `AACTCGTCATCTAC` and print the number (rounding to 2 decimals is fine).",
            "def gc_content(seq):\n    gc = seq.count('G') + seq.count('C')\n    return gc / len(seq) * 100\n\n# Write your code below\n",
            "number", "42.857", "Prints about 42.86",
            ["Call the function with the string.", "`print(gc_content('AACTCGTCATCTAC'))`"],
            "def gc_content(seq):\n    gc = seq.count('G') + seq.count('C')\n    return gc / len(seq) * 100\n\nprint(gc_content('AACTCGTCATCTAC'))\n", "functions"),
        _ex(6, "8.4.5 GC-content of three sequences (CGCACCTCGCCA)",
            "Now use the same function to calculate the GC-content (%) of `CGCACCTCGCCA` and print the number.",
            "def gc_content(seq):\n    gc = seq.count('G') + seq.count('C')\n    return gc / len(seq) * 100\n\n# Write your code below\n",
            "number", "75", "Prints 75.0",
            ["Same function, new sequence."],
            "def gc_content(seq):\n    gc = seq.count('G') + seq.count('C')\n    return gc / len(seq) * 100\n\nprint(gc_content('CGCACCTCGCCA'))\n", "functions"),
        _ex(7, "8.4.5 GC-content of three sequences (ATAGCAAGAATTAC)",
            "Finally use the function to calculate the GC-content (%) of `ATAGCAAGAATTAC` and print the number (rounding to 2 decimals is fine).",
            "def gc_content(seq):\n    gc = seq.count('G') + seq.count('C')\n    return gc / len(seq) * 100\n\n# Write your code below\n",
            "number", "28.571", "Prints about 28.57",
            ["Same function, new sequence."],
            "def gc_content(seq):\n    gc = seq.count('G') + seq.count('C')\n    return gc / len(seq) * 100\n\nprint(gc_content('ATAGCAAGAATTAC'))\n", "functions"),
        _ex(8, "9.4.1 i less than 6",
            "Use a `while` loop to print `i` as long as `i` is less than 6 (start with `i = 1`, already written for you), one number per line. The output should be 1 to 5.",
            "i = 1\n# Write your while loop below\n", "exact", "1\n2\n3\n4\n5", "Prints 1 to 5, one per line",
            ["Use `while i < 6:`.", "Remember to increase `i` inside the loop, or it never ends!"],
            "i = 1\nwhile i < 6:\n    print(i)\n    i += 1\n", "while loops"),
        _ex(9, "9.4.2 First 10 numbers (while)",
            "Print the first 10 numbers (1 to 10) using a while loop, one per line.",
            "# Write your code below\n", "exact", "1\n2\n3\n4\n5\n6\n7\n8\n9\n10", "Prints 1 to 10, one per line",
            ["Start with `n = 1`.", "Loop `while n <= 10:`; print then add 1."],
            "n = 1\nwhile n <= 10:\n    print(n)\n    n += 1\n", "while loops"),
        _ex(10, "9.4.3 Sum of a list",
            "Use a for loop to find the sum of all numbers in `[17, 1, 7, 77, 55, 5]`. Print the sum.",
            "numbers = [17, 1, 7, 77, 55, 5]\n# Write your code below\n", "number", "162", "Prints 162",
            ["Start with `total = 0`.", "In the loop: `total += n`.", "Print `total` after the loop."],
            "numbers = [17, 1, 7, 77, 55, 5]\ntotal = 0\nfor n in numbers:\n    total += n\nprint(total)\n", "for loops"),
        _ex(11, "9.4.4 Multiples of 5",
            "Use a for loop to print, one per line, the numbers in `[2, 5, 6, 10, 15, 20, 25]` that are multiples of 5 (the list is already in the editor).",
            "numbers = [2, 5, 6, 10, 15, 20, 25]\n# Write your code below\n", "exact", "5\n10\n15\n20\n25", "Prints 5, 10, 15, 20, 25",
            ["A number is a multiple of 5 if `n % 5 == 0`.", "Use `if` inside the loop."],
            "numbers = [2, 5, 6, 10, 15, 20, 25]\nfor n in numbers:\n    if n % 5 == 0:\n        print(n)\n", "for loops"),
        _ex(12, "9.4.5 Reverse order",
            "Use a for loop and `range()` to print the numbers from 10 down to 1 (reverse order), one per line.",
            "# Write your code below\n", "exact", "10\n9\n8\n7\n6\n5\n4\n3\n2\n1", "Prints 10 down to 1",
            ["`range(start, stop, step)` accepts a negative step.", "`range(10, 0, -1)`"],
            "for i in range(10, 0, -1):\n    print(i)\n", "for loops"),
        _ex(13, "9.4.6 Count T with while",
            "Use a while loop to count the number of appearances of the nucleotide base T in the DNA string `ATGGTCATTCAGT`. Print the count (a single number).",
            "dna = \"ATGGTCATTCAGT\"\n# Write your code below\n", "number", "5", "Prints 5",
            ["Use an index `i = 0` and loop `while i < len(dna):`.", "Check `dna[i] == 'T'`, increase a counter, and always increase `i`."],
            "dna = \"ATGGTCATTCAGT\"\ni = 0\ncount = 0\nwhile i < len(dna):\n    if dna[i] == 'T':\n        count += 1\n    i += 1\nprint(count)\n", "while loops"),
        _ex(14, "9.4.7 Codons starting with C",
            "Use a for loop to print, one per line and in the original order, all codons that start with a cytosine (C). The list `codons` is already in the editor.",
            "codons = ['ATG', 'CGA', 'TTC', 'CAT', 'GCC', 'CCG', 'TAA']\n# Write your code below\n", "exact", "CGA\nCAT\nCCG", "Prints CGA, CAT, CCG",
            ["Loop over `codons`.", "`codon.startswith('C')` or `codon[0] == 'C'`."],
            "codons = ['ATG', 'CGA', 'TTC', 'CAT', 'GCC', 'CCG', 'TAA']\nfor codon in codons:\n    if codon[0] == 'C':\n        print(codon)\n", "for loops"),
    ],
}

LESSON = {
    "intro": (
        "Welcome to Module 5. A **function** packages a block of code so you can reuse it, and a **loop** repeats "
        "a block of code many times. Together they let you analyse many sequences without copy-pasting code.\n\n"
        "In this module you will be able to:\n\n"
        "- define and call a function in Python\n"
        "- predict the return value of a function given sample parameter values\n"
        "- use functions to perform a specific task (e.g. GC-content)\n"
        "- construct and use `while` and `for` loops in different scenarios"
    ),
    "sections": [
        {
            "heading": "8. Functions",
            "content": (
                "A function is a block of code that performs a specific task. To improve code readability, it is common "
                "to break the code into smaller blocks that each perform a precise action. A function takes some inputs "
                "and processes them to return some outputs."
            ),
            "examples": [],
        },
        {
            "heading": "8.1 Python Function Declaration",
            "content": (
                "The syntax to declare a function is:\n\n"
                "```python\ndef function_name(arguments):\n    # function body\n    return\n```\n\n"
                "Here,\n\n"
                "- **def** - keyword used to declare a function\n"
                "- **function_name** - any name given to the function\n"
                "- **arguments** - the inputs (values) that the function accepts, written in the brackets\n"
                "- **return** - sends a value back from the function (optional)\n\n"
                "Defining a function does not run it. To use it, we need to *call* it."
            ),
            "examples": [
                {"title": "Define and call greet()", "code": "def greet():\n    print('hello world')\n\ngreet()",
                 "note": "The function body only runs when we call `greet()`."},
                {"title": "A function with an input", "code": "def hello(name):\n    print('hello ' + name)\n\nhello('bob')",
                 "note": "The function now takes a name as an input argument, so the same function can greet anyone."},
            ],
        },
        {
            "heading": "8.2 Python Function Arguments",
            "content": "A function can have arguments. An argument is a value that is passed into a function. If we create a function with arguments, we need to pass the corresponding values when calling it.",
            "examples": [
                {"title": "Two arguments", "code": "# function with two arguments\ndef add_numbers(num1, num2):\n    total = num1 + num2\n    print(total)\n\n# function call with two values\nadd_numbers(5, 4)",
                 "note": "Values are matched to arguments by position."},
            ],
        },
        {
            "heading": "8.3 Return Statement in Python",
            "content": (
                "A Python function may or may not return a value. If we want our function to give a value back to the "
                "caller, we use the `return` statement.\n\n"
                "**Note:** `return` also ends the function. Any code after `return` is not executed. Remember that `return` gives a value back but does not show it on screen; use `print()` on the result to see it."
            ),
            "examples": [
                {"title": "find_square()", "code": "def find_square(num):\n    result = num * num\n    return result\n\nsquare = find_square(3)\nprint('Square:', square)",
                 "note": "The function accepts a number and returns its square."},
                {"title": "square and multiply", "code": "def square(x):\n    return x ** 2\n\ndef multiply(a, b):\n    return a * b\n\nprint(square(8))\nprint(multiply(7, 5))",
                 "note": "Remember to `print` a returned value to see it here."},
                {"title": "Functions can be composed", "code": "def square(x):\n    return x ** 2\n\ndef multiply(a, b):\n    return a * b\n\nprint(square(multiply(3, 2)))",
                 "note": "multiply(3, 2) = 6, then square(6) = 36."},
            ],
        },
        {
            "heading": "8.4 Exercises",
            "content": (
                "Try the exercises on functions below the lesson: `add_and_print`, `add_and_return`, square and cube, and a "
                "**GC-content** function that you then apply to three sequences."
            ),
            "examples": [],
        },
        {
            "heading": "9. Loop Statements",
            "content": (
                "Loops are a way to execute a block of code multiple times. You will often need to use a piece of code "
                "over and over, but you don't want to write the same line multiple times. There are two main types of "
                "loops: **while** loops and **for** loops."
            ),
            "examples": [],
        },
        {
            "heading": "9.1 While Loop",
            "content": (
                "A while loop runs a block of code again and again until a certain condition is no longer `True`.\n\n"
                "```python\nwhile condition:\n    # body of while loop\n```\n\n"
                "Here,\n\n"
                "- A while loop evaluates the condition\n"
                "- If the condition evaluates to True, the code inside the loop is executed\n"
                "- The condition is evaluated again\n"
                "- This continues until the condition is False\n"
                "- When the condition evaluates to False, the loop stops\n\n"
                "If the condition never becomes False the loop never ends (an *infinite loop*). If that happens in the editor, the run will time out."
            ),
            "examples": [
                {"title": "Display numbers 1 to 5", "code": "# initialize the variable\ni = 1\nn = 5\n\n# while loop from i = 1 to 5\nwhile i <= n:\n    print(i)\n    i = i + 1",
                 "note": "When i = 6 the condition is False and the loop terminates. Forgetting `i = i + 1` gives an infinite loop!"},
                {"title": "Another while example", "code": "count = 0\nwhile (count < 5):\n    print('The count is:', count)\n    count = count + 1\nprint(\"Good bye!\")",
                 "note": "The block is repeated until count is no longer less than 5."},
                {"title": "while with else", "code": "counter = 0\n\nwhile counter < 3:\n    print('Inside loop')\n    counter = counter + 1\nelse:\n    print('Inside else')",
                 "note": "A while loop can have an optional else block, executed once the condition becomes False."},
            ],
        },
        {
            "heading": "9.2 For Loop",
            "content": (
                "The for loop runs a block of code a certain number of times. It iterates over any sequence such as a "
                "list, tuple or string. Like `if`, the `for` statement ends with a colon and the looped block is defined "
                "by indentation.\n\n"
                "```python\nfor value in sequence:\n    # statement(s)\n```\n\n"
                "`value` takes each item of the sequence in turn until the last item is reached."
            ),
            "examples": [
                {"title": "Loop over a list", "code": "languages = ['Swift', 'Python', 'Go', 'JavaScript']\n\n# access items of a list using for loop\nfor language in languages:\n    print(language)",
                 "note": "`language` is set to each element in turn."},
                {"title": "Indentation marks the loop body", "code": "prime_numbers = [2, 3, 5, 7, 11]\nfor prime in prime_numbers:\n    # This is inside the loop because it is indented\n    print(prime)\n# This is after the loop because it is no longer indented\nprint('Done!')",
                 "note": "The last print runs once, after the loop."},
            ],
        },
        {
            "heading": "9.3 For loops in different scenarios",
            "content": "For loops work over strings, ranges, lists, dictionaries and more, and can be nested.",
            "examples": [
                {"title": "Letters in a word", "code": "for i in \"pythonista\":\n    print(i)", "note": "A string is a sequence of letters, so the loop visits one letter at a time."},
                {"title": "range()", "code": "for j in range(5):\n    print(j)", "note": "range(5) gives 0, 1, 2, 3, 4."},
                {"title": "Two equivalent loops", "code": "# These two loops do exactly the same thing:\nfor i in (1, 2, 3, 4, 5):\n    print(i)\n\nfor i in range(1, 6):\n    print(i)", "note": "range(1, 6) starts at 1 and stops *before* 6."},
                {"title": "Iterate over a list", "code": "AnimalList = ['Cat', 'Dog', 'Tiger', 'Cow']\nfor x in AnimalList:\n    print(x)", "note": "Each animal name is printed on its own line."},
                {"title": "Iterate over a dictionary", "code": "programmingLanguages = {'J': 'Java', 'P': 'Python'}\nfor key in programmingLanguages.keys():\n    print(key, programmingLanguages[key])", "note": "`.keys()` gives the dictionary keys; we use each key to look up its value."},
                {"title": "else in a for loop", "code": "flowers = ['Jasmine', 'Lotus', 'Rose', 'Sunflower']\nfor f in flowers:\n    print(f)\nelse:\n    print('Done')", "note": "The else block runs when the loop finishes."},
                {"title": "Nested for loops", "code": "list1 = [5, 10, 15, 20]\nlist2 = ['Tomatoes', 'Potatoes', 'Carrots', 'Cucumbers']\n\nfor x in list1:\n    for y in list2:\n        print(x, y)", "note": "One loop inside another: 4 x 4 = 16 lines."},
                {"title": "Count elements", "code": "numbers = [12, 3, 56, 67, 89, 90]\ncount = 0\n\nfor n in numbers:\n    count += 1\n\nprint(count)\n# you can use len(numbers) also to get the count\nprint(len(numbers))", "note": "Both ways print 6; `len()` is the shortcut."},
                {"title": "Biology: codons of a sequence", "code": "dna = 'ATGGCCTTTAAA'\nfor i in range(0, len(dna), 3):\n    print(dna[i:i + 3])", "note": "`range` with a step of 3 walks along the sequence codon by codon."},
            ],
        },
        {
            "heading": "9.4 Exercises",
            "content": "Try the loop exercises below the lesson: while loops, summing a list, multiples of 5, reverse range, counting T and codons starting with C.",
            "examples": [],
        },
        {
            "heading": "Further Reading",
            "content": (
                "- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)\n"
                "- [Python tutorial: for and while statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)\n"
                "- [Software Carpentry - Programming with Python](https://swcarpentry.github.io/python-novice-inflammation/) - loops and functions with biological data\n"
                "- [Rosalind bioinformatics challenges](https://rosalind.info/problems/list-view/) - practise loops on real sequence problems\n"
            ),
            "examples": [],
        },
    ],
}
