TXT = 'txt = "Python for Biologist"'
DNA1 = "ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT"
DNA2 = "ACTGATCGATTACGTATAGTAGAATTCTATCATACATATATATCGATGCGTTCAT"
DNA3 = ("ATCGATCGATCGATCGACTGACTAGTCATAGCTATGCATGTAGCTACTCGATCGATCGA"
        "TCGATCGATCGATCGATCGATCGATCATGCTATCATCGATCGATATCGATGCATCGACT"
        "ACTAT")

MODULE = {
    "id": "m2",
    "title": "Module 2: Python Basics & Strings",
    "icon": "🔤",
    "summary": "Data types, variables, comments and manipulating strings (DNA sequences) in Python.",
    "exercises": [
        {"id": "m2_e1", "title": "String length",
         "question": "Use the `len()` function to print the length of the string `x`.",
         "starter_code": 'x = "Python for Biologist"\n# Answer here\n',
         "check_type": "number", "expected_output": "20",
         "expected_description": "The number 20",
         "hints": ["`len(...)` returns the number of characters.", "Wrap it in `print()`: `print(len(x))`."],
         "solution": 'x = "Python for Biologist"\nprint(len(x))\n', "topic": "strings"},
        {"id": "m2_e2", "title": "First character",
         "question": "Get the first character of the string `txt` and print it. (Your output should be a single letter.)",
         "starter_code": TXT + "\n# Answer here\n",
         "check_type": "exact", "expected_output": "P",
         "expected_description": "The letter P",
         "hints": ["Python counts from zero.", "Use square brackets: `txt[0]`."],
         "solution": TXT + "\nprint(txt[0])\n", "topic": "strings"},
        {"id": "m2_e3", "title": "Slicing out 'Bio'",
         "question": "Get the characters from index 11 up to, but not including, index 14 (the word `Bio`) and print them.",
         "starter_code": TXT + "\n# Answer here\n",
         "check_type": "exact", "expected_output": "Bio",
         "expected_description": "Bio",
         "hints": ["Slicing is `txt[start:end]`, and `end` is not included.", "Index 11 is `B`, so you need `txt[11:14]`."],
         "solution": TXT + "\nprint(txt[11:14])\n", "topic": "strings"},
        {"id": "m2_e4", "title": "Upper case",
         "question": "Convert the string `txt` to upper case and print the result.",
         "starter_code": TXT + "\n# Answer here\n",
         "check_type": "exact", "expected_output": "PYTHON FOR BIOLOGIST",
         "expected_description": "PYTHON FOR BIOLOGIST",
         "hints": ["Strings have an `upper()` method.", "String methods like `.upper()` are called on the variable with a dot. Remember to wrap the result in `print()`."],
         "solution": TXT + "\nprint(txt.upper())\n", "topic": "strings"},
        {"id": "m2_e5", "title": "Replace a character",
         "question": "Replace the character `P` with an `L` in `txt` and print the result.",
         "starter_code": TXT + "\n# Answer here\n",
         "check_type": "exact", "expected_output": "Lython for Biologist",
         "expected_description": "Lython for Biologist",
         "hints": ["Use the `replace()` method with two arguments (old, new).", '`txt.replace("P", "L")`'],
         "solution": TXT + '\nprint(txt.replace("P", "L"))\n', "topic": "strings"},
        {"id": "m2_e6", "title": "Calculating AT content",
         "question": ("Calculate the AT content (the fraction of bases that are A or T) of this DNA sequence, using the variable `DNA` in the editor. Print it as a fraction between 0 and 1, not as a percentage:\n\n"
                      "`" + DNA1 + "`\n\n"
                      "You can use the usual maths symbols `+`, `-`, `*`, `/` and parentheses."),
         "starter_code": 'DNA = "' + DNA1 + '"\n# Answer here\n',
         "check_type": "number", "expected_output": "0.685185",
         "expected_description": "About 0.685 (68.5 %)",
         "hints": ["Count the A's and T's with `count()`.", "AT content = (A + T) / `len(DNA)`.",
                   'Add the two counts inside parentheses first, then divide: `(... + ...) / len(DNA)`, and print the result.'],
         "solution": 'DNA = "' + DNA1 + '"\nprint((DNA.count("A") + DNA.count("T")) / len(DNA))\n', "topic": "strings"},
        {"id": "m2_e7", "title": "Complementing DNA",
         "question": ("Get the complement of the sequence in `DNA` (A pairs with T, C pairs with G) and print it, in upper case:\n\n`" + DNA1 + "`\n\n"
                      "You will need four separate `replace` calls: A with T, T with A, C with G, and G with C. "
                      "Beware: if you replace A with T and then T with A, you undo your work! "
                      "Replace into lower case first, then convert to upper case at the end."),
         "starter_code": 'DNA = "' + DNA1 + '"\n# Answer here\n',
         "check_type": "exact", "expected_output": "TGACTAGCTAATGCATATCATAAACGATAGTATGTATATATAGCTACGCAAGTA",
         "expected_description": "The complementary strand",
         "hints": ['Do `DNA.replace("A", "t")` first (lower case marks the already-changed bases).',
                   "Chain four replaces, then call `.upper()`.",
                   'The order is: A to t, T to a, C to g, G to c, then `.upper()` on the end. Wrap everything in `print()`.'],
         "solution": 'DNA = "' + DNA1 + '"\nprint(DNA.replace("A", "t").replace("T", "a").replace("C", "g").replace("G", "c").upper())\n',
         "topic": "strings"},
        {"id": "m2_e8", "title": "Restriction fragment lengths",
         "question": ("The DNA sequence below contains a recognition site for the EcoRI restriction enzyme, which cuts at the motif "
                      "`G*AATTC` (the cut is after the G).\n\n`" + DNA2 + "`\n\n"
                      "Calculate the sizes of the two fragments produced. Print the **first** fragment length, then the second, each on its own line."),
         "starter_code": 'DNA = "' + DNA2 + '"\n# Answer here\n',
         "check_type": "exact", "expected_output": "22\n33",
         "expected_description": "22 and then 33 (one per line)",
         "hints": ['`DNA.find("GAATTC")` gives the position where the site starts.',
                   "The cut is after the G, so the cut position is `find(...) + 1`.",
                   "Fragment 1 = `len(DNA[:cut])`, fragment 2 = `len(DNA[cut:])`."],
         "solution": 'DNA = "' + DNA2 + '"\ncut = DNA.find("GAATTC") + 1\nprint(len(DNA[:cut]))\nprint(len(DNA[cut:]))\n',
         "topic": "strings"},
        {"id": "m2_e9", "title": "Splicing out introns",
         "question": ("The DNA below is made of two exons and an intron. The first exon runs from the 1st to the 63rd character (counting from 1), "
                      "and the second exon from the 91st character to the end; the intron is in between.\n\n`" + DNA3 + "`\n\n"
                      "Use the variable `DNA` to print the coding region: exon 1 joined directly to exon 2, with the intron removed."),
         "starter_code": 'DNA = (\n    "' + DNA3[:61] + '"\n    "' + DNA3[61:118] + '"\n    "' + DNA3[118:] + '"\n)\n# Answer here\n',
         "check_type": "exact", "expected_output": DNA3[:63] + DNA3[90:],
         "expected_description": "Exon 1 + exon 2 concatenated",
         "hints": ["Characters 1-63 are indexes 0 to 62, so the slice is `DNA[:63]`.",
                   "Character 91 is index 90, so exon 2 is `DNA[90:]`.", "Concatenate with `+`."],
         "solution": 'DNA = (\n    "' + DNA3[:61] + '"\n    "' + DNA3[61:118] + '"\n    "' + DNA3[118:] + '"\n)\nprint(DNA[:63] + DNA[90:])\n',
         "topic": "strings"},
    ],
}

LESSON = {
    "intro": (
        "# Python Basics\n\n"
        "In this module, core Python concepts are introduced. By the end of it you will be able to:\n\n"
        "* identify the different data types in Python\n"
        "* understand variables and assign values to them\n"
        "* understand strings and manipulate them\n"
    ),
    "sections": [
        {"heading": "3.1 Data Types in Python",
         "content": (
             "In programming, data type is an important concept. Variables can store data of different types, "
             "and different types can do different things. Python has several built-in data types. The most important types include:\n\n"
             "* **Integers** (`int`): whole numbers, positive or negative, without decimals and without length limitation.\n"
             "* **Floats** (`float`): numbers containing one or more decimals, positive or negative.\n"
             "* **Strings** (`str`): text, surrounded by single or double quotation marks.\n\n"
             "You can use the `type()` function to get the type of any object:"),
         "examples": [
             {"title": "type() of an integer", "code": "x = 7\nprint(type(x))", "note": "`print` makes the result show up in every case."},
             {"title": "All three types", "code": 'print(type(7))\nprint(type(3.14))\nprint(type("ATGC"))', "note": ""}]},
        {"heading": "3.2 Variable Names",
         "content": (
             "A variable is a means of storing a piece of information using a descriptive name. "
             "The use of variables is encouraged as it allows us to avoid having to repeat ourselves.\n\n"
             "A variable can have a short name (like `x` and `y`) or a more descriptive name (`age`, `carname`, `total_volume`). "
             "Rules for Python variables:\n\n"
             "* A variable name must start with a letter or the underscore character\n"
             "* A variable name cannot start with a number\n"
             "* A variable name can only contain alpha-numeric characters and underscores (`A-Z`, `a-z`, `0-9` and `_`)\n"
             "* Variable names are case-sensitive (`age`, `Age` and `AGE` are three different variables)\n\n"
             "Legal variable names examples:"),
         "examples": [
             {"title": "Legal variable names",
              "code": 'myvar = "John"\nmy_var = "John"\n_my_var = "John"\nmyVar = "John"\nMYVAR = "John"\nmyvar2 = "John"\nprint("All legal!")',
              "note": ""},
             {"title": "Illegal: starts with a number", "code": '2myvar = "John"', "note": "SyntaxError: a name cannot start with a digit (the exact message depends on your Python version).", "intentional_error": True},
             {"title": "Illegal: contains a hyphen", "code": 'my-var = "John"', "note": "SyntaxError: Python reads the hyphen as minus.", "intentional_error": True},
             {"title": "Illegal: contains a space", "code": 'my var = "John"', "note": "SyntaxError: Python sees `my` and `var` as two separate things, so names cannot contain spaces. Use an underscore instead.", "intentional_error": True}]},
        {"heading": "3.3 Assigning Values to Variables",
         "content": (
             "Assigning a value to a variable is done with the variable name followed by an equal sign and the value:"),
         "examples": [
             {"title": "Assigning a value", "code": 'x = "1234"\nprint(x)', "note": ""},
             {"title": "A DNA variable", "code": 'my_dna = "ATTCGAGG"\nprint(my_dna)', "note": ""},
             {"title": "Case-sensitive names",
              "code": 'my_dna = "ATGC"\nMY_DNA = "GGGG"\nprint(my_dna)\nprint(MY_DNA)',
              "note": "`my_dna` and `MY_DNA` are separate variables. Technically you could use `my_dna`, `MY_DNA`, `My_DNA` and `My_Dna` for four different values, but please don't: it is very easy to get confused."},
             {"title": "Assigning multiple values", "code": 'x, y, z = "Orange", "Banana", "Cherry"\nprint(x)\nprint(y)\nprint(z)', "note": ""},
             {"title": "One value to multiple variables", "code": 'x = y = z = "Orange"\nprint(x)\nprint(y)\nprint(z)', "note": ""},
             {"title": "Unpack a collection",
              "code": 'fruits = ["apple", "banana", "cherry"]\nx, y, z = fruits\nprint(x)\nprint(y)\nprint(z)',
              "note": "A list (we meet lists properly later) is a collection of values in square brackets. If you have a collection of values in a list, tuple etc., Python allows you to extract the values into variables. This is called *unpacking*."}]},
        {"heading": "3.4 Use of Comments",
         "content": (
             "Occasionally, we want to write some text in a program that is for humans to read, rather than for the computer to execute. "
             "We call this type of line a comment. To include a comment in your source code, start the line with a hash symbol (`#`):"),
         "examples": [
             {"title": "A comment", "code": '# this is a comment, it will be ignored by the computer\nprint("Comments are very useful!")', "note": ""}]},
        {"heading": "3.5 Manipulating Strings",
         "content": (
             "In Python a string is a single character or a longer piece of text. Strings can be delimited using either single quotes or double quotes. "
             "Python's string object has many useful built-in methods. In this section you will examine a subset of these."),
         "examples": []},
        {"heading": "3.5.1 Creating Strings",
         "content": "Strings can use double quotes, or single quotes. Use double quotes when the text itself contains an apostrophe:",
         "examples": [{"title": "Creating strings", "code": 'print("It\'s a beautiful day")\nprint(\'ATGC\')', "note": ""}]},
        {"heading": "3.5.2 Storing Strings in Variables",
         "content": "We can take a string and assign a name to it using an equals sign. We call this a variable:",
         "examples": [{"title": "Store a DNA sequence", "code": '# store a short DNA sequence in the variable my_dna\nmy_dna = "ATGCGTA"\nprint(my_dna)', "note": ""}]},
        {"heading": "3.5.3 String Length",
         "content": "To get the length of a string, we use the `len()` function:",
         "examples": [{"title": "len()", "code": 'my_dna = "ATTCGAGG"\nprint(len(my_dna))', "note": ""}]},
        {"heading": "3.5.4 Concatenate",
         "content": "To concatenate (combine) two or more strings we can use the `+` operator:",
         "examples": [
             {"title": "Joining two strings", "code": 'a = "Hello" + "world"\nprint(a)', "note": ""},
             {"title": "Joining DNA", "code": 'my_dna = "AATT" + "GGCC"\nprint(my_dna)', "note": ""},
             {"title": "Concatenation inside print",
              "code": 'print("Hello" + " " + "world")',
              "note": "The result of concatenating two strings is itself a string, so it is fine to use a concatenation inside a `print` statement."},
             {"title": "Joining many strings",
              "code": 'upstream = "aaaa"\ndownstream = "atgc"\nmy_dna = upstream + "ATCTGA" + downstream\nprint(my_dna)',
              "note": "We can also join multiple strings together in one go."}]},
        {"heading": "3.5.5 Upper Case",
         "content": (
             "We can convert a string to upper case using a method called `upper()`. A method is like a function, but belongs to a type of data. "
             "That is, we cannot use a method that belongs to one type of data (for example string) on another type (for example integer). "
             "Here is how we use the `upper()` method:"),
         "examples": [{"title": "upper()", "code": 'my_dna = "atcg"\nprint(my_dna.upper())',
                       "note": "When we use a function like `print`, we write the function name first and the arguments in parentheses. When we use a method, we write the name of the variable first, then a full stop, then the method name, then the method arguments in parentheses."}]},
        {"heading": "3.5.6 Lower Case",
         "content": "We can convert a string to lower case using the `lower()` method:",
         "examples": [{"title": "lower()", "code": 'my_dna = "ATGC"\nprint(my_dna.lower())', "note": ""}]},
        {"heading": "3.5.7 Replacement",
         "content": "We can replace a string with another string using the `replace()` method:",
         "examples": [
             {"title": "replace()", "code": 'my_text = "HelloJohn!"\nprint(my_text.replace("John", "Tim"))',
              "note": "Unlike the methods so far, `replace()` takes two arguments: the first is the string we want to replace and the second is the new string."},
             {"title": "DNA to mRNA", "code": 'DNAseq = "TTGCTAG"\nmRNAseq = DNAseq.replace("T", "U")\nprint(mRNAseq)', "note": "Replacing T with U is how transcription looks on a string."},
             {"title": "GC content", "code": 'DNAseq = "TTGCTAG"\nc = DNAseq.count("C")\ng = DNAseq.count("G")\nprint((c + g) / len(DNAseq) * 100)',
              "note": "Counts C and G with `count()` (next section) to calculate the GC content of a sequence, as a percentage."}]},
        {"heading": "3.5.8 Counting Substring",
         "content": (
             "A very common task in biology is to find out how many times a pattern is repeated within a DNA or protein sequence. "
             "We can do this using the `count()` method:"),
         "examples": [{"title": "count()", "code": 'my_dna = "CATGCATTGCCGCATA"\nprint(my_dna.count("CAT"))', "note": ""}]},
        {"heading": "Extracting part of a string (indexing and slicing)",
         "content": (
             "If we are interested in one part of a longer string (sub-stringing), we can use the name of the variable followed by square brackets "
             "which enclose the start and end point of the substring, separated by a colon. To get the 3rd to 5th bases of `my_dna`:"),
         "examples": [
             {"title": "Slicing", "code": 'my_dna = "AATCGATTA"\nprint(my_dna[2:5])',
              "note": "In Python we start counting from zero rather than one, so position 0 is the first character, position 4 is the fifth character, etc. The end position is not included."},
             {"title": "Single character and open-ended slices",
              "code": 'my_dna = "AATCGATTA"\nprint(my_dna[0])\nprint(my_dna[-1])\nprint(my_dna[:3])\nprint(my_dna[3:])', "note": "Negative indexes count from the end."}]},
        {"heading": "3.5.9 Splitting a String",
         "content": (
             "We can use the `split()` method to split a string. This method recognizes a separator (comma, tab, space etc.) to split a string into substrings and returns a list (a collection of values written in square brackets, covered in a later module). "
             "The separator is passed to `split()` as an argument. Below we split different genes which are separated by commas:"),
         "examples": [{"title": "split()", "code": 'my_gene = "BRCA2,HBB,TNF,CCR5"\nprint(my_gene.split(","))', "note": ""}]},
        {"heading": "3.6 Exercises",
         "content": (
             "Time to practise! This module has nine exercises: string basics, calculating AT content, complementing DNA, "
             "restriction fragment lengths and splicing out introns. Open the exercise section to try them."),
         "examples": []},
        {"heading": "Further Reading",
         "content": (
             "* [Python tutorial: strings](https://docs.python.org/3/tutorial/introduction.html#strings)\n"
             "* [Python string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)\n"
             "* [PEP 8: naming conventions](https://peps.python.org/pep-0008/#naming-conventions)\n"),
         "examples": []},
    ],
}
