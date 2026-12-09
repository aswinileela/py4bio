"""Module 3: Numbers & Arithmetic."""

MODULE = {
    "id": "m3",
    "title": "Module 3: Numbers & Arithmetic",
    "icon": "🔢",
    "summary": "From GC percentages to p-values, numbers power every biological calculation. "
               "Learn Python's numeric types, type conversion, random numbers and arithmetic.",
    "exercises": [
        {
            "id": "m3_e1", "title": "Addition",
            "question": "Add 1, 7 and 54 together and print the result (a single number).",
            "starter_code": "# Answer here\n",
            "check_type": "exact", "expected_output": "62", "expected_description": "output: 62",
            "hints": ["Use the `+` operator.", "Put the three numbers inside `print( )`, joined by `+`."],
            "solution": "print(1 + 7 + 54)", "topic": "arithmetic operators",
        },
        {
            "id": "m3_e2", "title": "Subtraction",
            "question": "Subtract 389 from 234 and print the result.",
            "starter_code": "# Answer here\n",
            "check_type": "exact", "expected_output": "-155", "expected_description": "output: -155",
            "hints": ["Use the `-` operator.", "The order matters: `234 - 389`."],
            "solution": "print(234 - 389)", "topic": "arithmetic operators",
        },
        {
            "id": "m3_e3", "title": "Multiplication",
            "question": "Multiply the values 632 and 78 and print the result.",
            "starter_code": "# Answer here\n",
            "check_type": "exact", "expected_output": "49296", "expected_description": "output: 49296",
            "hints": ["Use the `*` operator.", "Put `632 * 78` inside `print( )`."],
            "solution": "print(632 * 78)", "topic": "arithmetic operators",
        },
        {
            "id": "m3_e4", "title": "Division",
            "question": "Divide 3 by 3 and print the result. (Notice that Python gives a float, not an int.)",
            "starter_code": "# Answer here\n",
            "check_type": "exact", "expected_output": "1.0", "expected_description": "output: 1.0",
            "hints": ["`/` always returns a float in Python 3.", "Put `3 / 3` inside `print( )`; the result prints as `1.0`."],
            "solution": "print(3 / 3)", "topic": "float division",
        },
        {
            "id": "m3_e5", "title": "Variable arithmetic",
            "question": "Assign the value 38 to a variable named `my_variable`, then print `my_variable` divided by 2.",
            "starter_code": "# Answer here\n",
            "check_type": "exact", "expected_output": "19.0", "expected_description": "output: 19.0",
            "hints": ["`my_variable = 38`", "Divide inside print: `print(my_variable ...)` with `/ 2`."],
            "solution": "my_variable = 38\nprint(my_variable / 2)", "topic": "variables, arithmetic",
        },
        {
            "id": "m3_e6", "title": "Order of operations",
            "question": "Print the result of `1 - 1 - 1` on the first line. "
                        "Then, on a second line, print an expression that uses the same numbers and operators but with brackets added so that the result is `1`.",
            "starter_code": "# Answer here\n",
            "check_type": "exact", "expected_output": "-1\n1", "expected_description": "two lines: -1 then 1",
            "hints": ["Python evaluates `-` from left to right: `(1 - 1) - 1`.",
                      "To get 1 you need `1 - (1 - 1)`.", "Use two `print` lines; the second one has brackets around the last `1 - 1`."],
            "solution": "print(1 - 1 - 1)\nprint(1 - (1 - 1))", "topic": "operator precedence",
        },
        {
            "id": "m3_e7", "title": "Type conversion",
            "question": "Convert the float `7.9` to an integer and print it. (Notice what happens to the decimals: is 7.9 rounded to 8 or cut to 7?)",
            "starter_code": "x = 7.9\n# Answer here\n",
            "check_type": "exact", "expected_output": "7", "expected_description": "output: 7",
            "hints": ["Use `int()`.", "Put `x` inside `int( )` and print the result; `int()` drops the decimals."],
            "solution": "x = 7.9\nprint(int(x))", "topic": "type conversion",
        },
        {
            "id": "m3_e8", "title": "Scientific notation",
            "question": "A bacterial culture has `2.5e6` cells (2.5 × 10⁶). Convert `cells` to an integer and print it.",
            "starter_code": "cells = 2.5e6\n# Answer here\n",
            "check_type": "exact", "expected_output": "2500000", "expected_description": "output: 2500000",
            "hints": ["`e6` means times 10 to the power 6.", "Wrap `cells` in `int( )` inside `print( )`."],
            "solution": "cells = 2.5e6\nprint(int(cells))", "topic": "floats, scientific notation",
        },
        {
            "id": "m3_e9", "title": "Modulus and floor division",
            "question": "A sequence has `length = 100` bases and codons are 3 bases long. Using `//` and `%`, print the number of complete codons "
                        "on the first line and the number of leftover bases on the second line (two numbers, no extra text).",
            "starter_code": "length = 100\n# Answer here\n",
            "check_type": "exact", "expected_output": "33\n1", "expected_description": "two lines: 33 then 1",
            "hints": ["`//` is floor division, `%` is the remainder.", "Use one `print` with `length // 3` and another with `length % 3`."],
            "solution": "length = 100\nprint(length // 3)\nprint(length % 3)", "topic": "// and %",
        },
        {
            "id": "m3_e10", "title": "GC content",
            "question": "A DNA fragment has 18 G, 22 C, 30 A and 30 T bases. Calculate and print its GC content as a "
                        "percentage (a number between 0 and 100, for example 25.0 rather than 0.25).",
            "starter_code": "g = 18\nc = 22\na = 30\nt = 30\n# Answer here\n",
            "check_type": "number", "expected_output": "40", "expected_description": "40 (percent)",
            "hints": ["GC% = (G + C) / total * 100.", "Divide (g + c) by the total of all four bases, multiply by 100, and print it."],
            "solution": "g = 18\nc = 22\na = 30\nt = 30\nprint((g + c) / (g + c + a + t) * 100)",
            "topic": "arithmetic, GC content",
        },
        {
            "id": "m3_e11", "title": "Melting temperature",
            "question": "The Wallace rule estimates the melting temperature of a short primer: "
                        "Tm = 2 × (A + T) + 4 × (G + C). Print Tm (in °C) for a primer with 5 A, 4 T, 6 G and 5 C. The variables are given in the starter code.",
            "starter_code": "a, t, g, c = 5, 4, 6, 5\n# Answer here\n",
            "check_type": "number", "expected_output": "62", "expected_description": "62 (Tm = 2*9 + 4*11)",
            "hints": ["Use brackets to group A+T and G+C.", "Tm is `2 *` the A+T group plus `4 *` the G+C group; print that."],
            "solution": "a, t, g, c = 5, 4, 6, 5\nprint(2 * (a + t) + 4 * (g + c))", "topic": "operator precedence",
        },
        {
            "id": "m3_e12", "title": "Math functions",
            "question": "Print the largest of 5, 10 and 25 on the first line and the square root of 64 on the second line "
                        "(use `max()` and `math.sqrt()`).",
            "starter_code": "import math\n# Answer here\n",
            "check_type": "exact", "expected_output": "25\n8.0", "expected_description": "two lines: 25 then 8.0",
            "hints": ["`max()` finds the largest value.", "Use `print(max(...))` and `print(math.sqrt(...))` on separate lines."],
            "solution": "import math\nprint(max(5, 10, 25))\nprint(math.sqrt(64))", "topic": "math functions",
        },
        {
            "id": "m3_e13", "title": "Reproducible random numbers",
            "question": "Seed the random generator with `42` using `random.seed(42)`. Then print the result of the comparison `random.randrange(1, 10) == 2`. "
                        "With `seed(42)` the first random number is always the same, so the output is reproducible.",
            "starter_code": "import random\n# Answer here\n",
            "check_type": "exact", "expected_output": "True", "expected_description": "output: True",
            "hints": ["`random.seed(42)` fixes the sequence so the same number comes out every time.",
                      "First line: `random.seed(42)`. Second line: put the comparison inside `print( )`."],
            "solution": "import random\nrandom.seed(42)\nprint(random.randrange(1, 10) == 2)", "topic": "random",
        },
    ],
}

LESSON = {
    "intro": (
        "Welcome to Module 3. Numbers are everywhere in biology: GC percentages, read counts, "
        "concentrations, p-values. In this module you will learn Python's numeric types, how to "
        "convert between them, how to generate random numbers and how to do arithmetic."
    ),
    "sections": [
        {
            "heading": "4. Numbers in Python",
            "content": (
                "Numbers in Python refer to the numeric data types built into the language. "
                "By the end of this section you will be familiar with what these types look like and how to represent them.\n\n"
                "The objectives of this section are to:\n\n"
                "- understand different numeric types in Python\n"
                "- be able to convert a given number type\n"
                "- understand the use of the `random` module in Python\n"
            ),
            "examples": [],
        },
        {
            "heading": "4.1 Types of Numeric in Python",
            "content": (
                "There are two numeric types you will use most in Python:\n\n"
                "- Integer\n"
                "- Float\n\n"
                "Integers (`int`) are whole numbers, positive or negative, without decimals and without length limitation. "
                "Floats (`float`) are numbers containing one or more decimals, and can be positive or negative. "
                "We create a numerical variable by assigning a numeric value to it, and we can use `type()` to verify the type.\n\n"
                "Floats can also be written in scientific notation, with an `e` to indicate the power of 10 (`6E4` means 6 × 10⁴)"
            ),
            "examples": [
                {"title": "Integers and floats",
                 "code": "a = 9\nb = 6.3\nprint(type(a))\nprint(type(b))",
                 "note": "`<class 'int'>` and `<class 'float'>`."},
                {"title": "Scientific notation",
                 "code": "x = 6E4\ny = -63e7\nprint(x)\nprint(int(x))\nprint(int(y))",
                 "note": "`6E4` means 6 × 10⁴. It is still a float until we convert it."},
            ],
        },
        {
            "heading": "4.2 Type Conversion",
            "content": (
                "We can convert from one type to another using the `int()` and `float()` functions. "
                "Note that `int()` truncates (drops the decimals), it does not round. "
                "We can also convert integers and floats to a string using `str()`."
            ),
            "examples": [
                {"title": "int to float", "code": "print(float(8))", "note": ""},
                {"title": "float to int", "code": "print(int(4.5))", "note": "Truncated to 4, not rounded."},
                {"title": "number to string", "code": "print(str(2))\nprint(str(3.2))\nprint(type(str(2)))",
                 "note": "Useful for building messages: `\"GC = \" + str(52.5)`."},
            ],
        },
        {
            "heading": "4.3 Random numbers",
            "content": (
                "Python has a built-in module called `random` that can be used to make random numbers. "
                "A module is a collection of ready-made tools; you load it with `import random` and then use it as `random.something()`. "
                "Random numbers are used in biology for sampling, bootstrapping and simulations. "
                "Call `random.seed(n)` first to make the sequence reproducible. "
                "You can also list all of Python's built-in modules with `help('modules')` "
                "(the full list is very long)."
            ),
            "examples": [
                {"title": "A random integer",
                 "code": "import random\n\nrandom.seed(1)  # reproducible\nprint(random.randrange(1, 10))",
                 "note": "`randrange(1, 10)` returns an integer from 1 up to 9 (10 is excluded)."},
                {"title": "Random float and sample",
                 "code": "import random\n\nrandom.seed(7)\nx = random.random()\nprint(0 <= x < 1)\nprint(len(random.sample(range(100), 5)))",
                 "note": "`random()` gives a float in [0, 1)."},
            ],
        },
        {
            "heading": "5. Arithmetic operations",
            "content": (
                "In this section we will learn how to perform arithmetic in Python. "
                "Arithmetic operators perform mathematical operations such as addition, subtraction, multiplication and division.\n\n"
                "The objectives of this section are to:\n\n"
                "- determine the order of operations\n"
                "- use arithmetic operators in Python\n"
                "- be able to use variables in various arithmetic operations\n"
                "- understand and know how to use math functions\n"
            ),
            "examples": [],
        },
        {
            "heading": "5.1 Operators",
            "content": (
                "There are 7 arithmetic operators in Python:\n\n"
                "| Operator | Name | Example | Result |\n"
                "|---|---|---|---|\n"
                "| `+` | Addition | `5 + 3` | `8` |\n"
                "| `-` | Subtraction | `7 - 3` | `4` |\n"
                "| `*` | Multiplication | `5 * 2` | `10` |\n"
                "| `/` | Division | `21 / 7` | `3.0` |\n"
                "| `%` | Modulus (remainder) | `9 % 4` | `1` |\n"
                "| `**` | Exponentiation | `2 ** 3` | `8` |\n"
                "| `//` | Floor division | `17 // 5` | `3` |\n\n"
                "Python follows the usual order of operations: brackets, then `**`, then `*` `/` `//` `%`, "
                "then `+` `-`. Operators of equal rank are evaluated left to right. Use brackets when in doubt.\n\n"
                "Let's see some examples."
            ),
            "examples": [
                {"title": "(+) Addition", "code": "print(5 + 3)", "note": ""},
                {"title": "(-) Subtraction", "code": "print(7 - 3)", "note": ""},
                {"title": "(*) Multiplication", "code": "print(5 * 2)", "note": ""},
                {"title": "(/) Division", "code": "print(21 / 7)", "note": "Always returns a float."},
                {"title": "(**) Exponentiation", "code": "print(2 ** 3)", "note": "2 to the power 3."},
                {"title": "(%) Modulus (remainder)", "code": "print(9 % 4)", "note": "Remainder after dividing 9 by 4."},
                {"title": "(//) Floor division", "code": "print(17 // 5)", "note": "Division rounded down."},
                {"title": "Order of operations",
                 "code": "print(2 + 3 * 4)\nprint((2 + 3) * 4)\nprint(2 ** 3 ** 2)",
                 "note": "Brackets change the order. `**` is evaluated right to left."},
                {"title": "Biology: GC content",
                 "code": "g, c, a, t = 21, 19, 30, 30\ngc = (g + c) / (g + c + a + t) * 100\nprint(gc)\nprint(round(gc, 1))",
                 "note": "Variables make arithmetic readable."},
            ],
        },
        {
            "heading": "5.2 Math Function",
            "content": (
                "The `min()` and `max()` functions find the lowest or highest value. "
                "The `pow(x, y)` function returns x to the power of y. "
                "The `math` module offers many more, for example `math.sqrt()`, which returns the square root of a number. "
                "You can list all functions of the math module with `help(math)` or `dir(math)`."
            ),
            "examples": [
                {"title": "min and max", "code": "x = min(5, 10, 25)\ny = max(5, 10, 25)\n\nprint(x)\nprint(y)", "note": ""},
                {"title": "pow", "code": "x = pow(4, 3)\n\nprint(x)", "note": "Same as `4 ** 3`."},
                {"title": "math.sqrt", "code": "import math\n\nx = math.sqrt(64)\n\nprint(x)", "note": ""},
                {"title": "More math functions",
                 "code": "import math\n\nprint(math.log10(1000))\nprint(math.ceil(4.2))\nprint(math.floor(4.8))\nprint(round(math.pi, 4))\nprint(abs(-7))",
                 "note": "`log10` is handy for dilution series and pH."},
                {"title": "Melting temperature (Wallace rule)",
                 "code": "primer = \"ATGCGTACGTTAGC\"\nat = primer.count(\"A\") + primer.count(\"T\")\ngc = primer.count(\"G\") + primer.count(\"C\")\nprint(2 * at + 4 * gc)",
                 "note": "Tm ≈ 2(A+T) + 4(G+C) °C for short oligos. `.count()` counts how many times a letter appears in a string; this primer has 7 A/T and 7 G/C, so Tm = 14 + 28 = 42 °C."},
            ],
        },
        {
            "heading": "5.3 Exercises",
            "content": "Try the exercises in the exercise panel: add, subtract, multiply and divide numbers, "
                       "use variables, explore the order of operations and apply arithmetic to GC content and melting temperature.",
            "examples": [],
        },
        {
            "heading": "Further Reading",
            "content": (
                "- [Python docs: Numeric types](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex)\n"
                "- [Python docs: math module](https://docs.python.org/3/library/math.html)\n"
                "- [Python docs: random module](https://docs.python.org/3/library/random.html)\n"
                "- [Python tutorial: numbers](https://docs.python.org/3/tutorial/introduction.html#numbers)\n"
            ),
            "examples": [],
        },
    ],
}
