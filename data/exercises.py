"""
All exercises for Python for Biologists (Modules 1–10).

Exercise dict keys:
  id                  : unique string
  title               : short display name
  question            : full question text (markdown)
  starter_code        : pre-filled code in editor
  check_type          : 'contains' | 'exact' | 'runs' | 'number'
  expected_output     : string to match against (None → 'runs')
  expected_description: human-readable for AI context
  hints               : list of progressive hint strings
  solution            : model answer
  topic               : concept label for AI
"""

MODULES = [
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m1",
        "title": "Module 1: Introduction to Python",
        "icon": "🔬",
        "summary": (
            "Welcome! Python is one of the most popular languages in bioinformatics. "
            "In this module you will write your first Python statements — printing output "
            "and storing values in variables."
        ),
        "exercises": [
            {
                "id": "m1_e1",
                "title": "Hello, World!",
                "question": "Write a Python statement that prints **Hello, World!** to the screen.",
                "starter_code": "# Write your code below\n",
                "check_type": "exact",
                "expected_output": "Hello, World!",
                "expected_description": "output must be exactly: Hello, World!",
                "hints": [
                    "Use the `print()` function.",
                    '`print("Hello, World!")`',
                ],
                "solution": 'print("Hello, World!")',
                "topic": "print() function, strings",
            },
            {
                "id": "m1_e2",
                "title": "Print Your Name",
                "question": "Write a Python program that prints **your full name**.",
                "starter_code": "# Write your code below\n",
                "check_type": "runs",
                "expected_output": None,
                "expected_description": "print any full name",
                "hints": ['`print("Firstname Lastname")`'],
                "solution": 'print("Jane Smith")',
                "topic": "print() function",
            },
            {
                "id": "m1_e3",
                "title": "Name with Separator",
                "question": (
                    "Print your first and last name separated by ` / ` — e.g. `Jane / Smith`."
                ),
                "starter_code": 'first = "Jane"\nlast = "Smith"\n# Print them with " / " between\n',
                "check_type": "contains",
                "expected_output": "/",
                "expected_description": "output contains '/' between first and last name",
                "hints": [
                    "Use `print()` with the `sep` argument.",
                    '`print(first, last, sep=" / ")`',
                ],
                "solution": 'first = "Jane"\nlast = "Smith"\nprint(first, last, sep=" / ")',
                "topic": "print() sep argument, variables",
            },
            {
                "id": "m1_e4",
                "title": "DNA Variable",
                "question": "Store `ATTCGAGG` in a variable called `my_dna` and print it.",
                "starter_code": "# Assign the DNA sequence to my_dna\n\n# Print it\n",
                "check_type": "exact",
                "expected_output": "ATTCGAGG",
                "expected_description": "output should be ATTCGAGG",
                "hints": [
                    '`my_dna = "ATTCGAGG"`',
                    "`print(my_dna)`",
                ],
                "solution": 'my_dna = "ATTCGAGG"\nprint(my_dna)',
                "topic": "variables, strings",
            },
            {
                "id": "m1_e5",
                "title": "Type Checking",
                "question": (
                    "Python has different data types: `str` (text), `int` (whole number), `float` (decimal).\n\n"
                    "Use `type()` to check and print the type of each variable:\n\n"
                    "```python\ngene_name = \"BRCA1\"\nchromosome = 17\ngc_fraction = 0.512\n```\n\n"
                    "Expected output:\n"
                    "```\nBRCA1 is a <class 'str'>\n17 is a <class 'int'>\n0.512 is a <class 'float'>\n```"
                ),
                "starter_code": (
                    "gene_name = \"BRCA1\"\n"
                    "chromosome = 17\n"
                    "gc_fraction = 0.512\n"
                    "# Print each variable and its type using type()\n"
                ),
                "check_type": "contains",
                "expected_output": "<class 'str'>",
                "expected_description": "output should include <class 'str'>, <class 'int'>, <class 'float'>",
                "hints": [
                    "`type(gene_name)` returns the data type of the variable.",
                    "print(f\"{gene_name} is a {type(gene_name)}\")",
                ],
                "solution": (
                    "gene_name = \"BRCA1\"\n"
                    "chromosome = 17\n"
                    "gc_fraction = 0.512\n"
                    "print(f\"{gene_name} is a {type(gene_name)}\")\n"
                    "print(f\"{chromosome} is a {type(chromosome)}\")\n"
                    "print(f\"{gc_fraction} is a {type(gc_fraction)}\")"
                ),
                "topic": "type(), data types, str, int, float",
            },
            {
                "id": "m1_e6",
                "title": "Type Conversion",
                "question": (
                    "When Python reads data from a file, numbers come back as strings. "
                    "Type conversion fixes this.\n\n"
                    "Given `gene_count = \"42\"` (a string), convert it to an integer and:\n"
                    "1. Print `int(gene_count) + 8` — should give `50`, not `\"428\"`\n"
                    "2. Convert `gc_percent = 51` to a float and print with 2 decimal places: `51.00`"
                ),
                "starter_code": (
                    "gene_count = \"42\"   # Came from a file — Python sees it as text!\n"
                    "gc_percent = 51      # Integer, but we want a float\n"
                    "# Convert and print\n"
                ),
                "check_type": "exact",
                "expected_output": "50\n51.00",
                "expected_description": "50 on first line, 51.00 on second line",
                "hints": [
                    "`int(gene_count)` converts the string \"42\" to the integer 42.",
                    "Use `f\"{float(gc_percent):.2f}\"` to format with 2 decimal places.",
                ],
                "solution": (
                    "gene_count = \"42\"\n"
                    "gc_percent = 51\n"
                    "print(int(gene_count) + 8)\n"
                    "print(f\"{float(gc_percent):.2f}\")"
                ),
                "topic": "int(), float(), str(), type conversion",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m2",
        "title": "Module 2: String Manipulation",
        "icon": "🧬",
        "summary": (
            "DNA, RNA and protein sequences are all strings. "
            "Master slicing, counting, replacing and searching — the core toolkit of sequence analysis."
        ),
        "exercises": [
            {
                "id": "m2_e1",
                "title": "Length of a String",
                "question": 'Use `len()` to print the length of `"Python for Biologist"`.',
                "starter_code": 'x = "Python for Biologist"\n# Print the length of x\n',
                "check_type": "exact",
                "expected_output": "20",
                "expected_description": "output should be 20",
                "hints": ["`len()` counts characters.", "`print(len(x))`"],
                "solution": 'x = "Python for Biologist"\nprint(len(x))',
                "topic": "len() function",
            },
            {
                "id": "m2_e2",
                "title": "First Character",
                "question": 'Print the **first character** of `txt = "Python for Biologist"`.',
                "starter_code": 'txt = "Python for Biologist"\n# Print the first character\n',
                "check_type": "exact",
                "expected_output": "P",
                "expected_description": "output should be P",
                "hints": ["Python indexing starts at 0.", "`print(txt[0])`"],
                "solution": 'txt = "Python for Biologist"\nprint(txt[0])',
                "topic": "string indexing",
            },
            {
                "id": "m2_e3",
                "title": "String Slicing — Bio",
                "question": 'Get and print characters index **11 to 14** (the word `Bio`) from `"Python for Biologist"`.',
                "starter_code": 'txt = "Python for Biologist"\n# Print characters 11 to 14\n',
                "check_type": "exact",
                "expected_output": "Bio",
                "expected_description": "output should be Bio",
                "hints": ["Slicing: `txt[start:end]` — Python stops *before* `end`.", "`print(txt[11:14])`"],
                "solution": 'txt = "Python for Biologist"\nprint(txt[11:14])',
                "topic": "string slicing",
            },
            {
                "id": "m2_e4",
                "title": "Upper Case",
                "question": 'Convert `"Python for Biologist"` to **upper case** and print.',
                "starter_code": 'txt = "Python for Biologist"\n# Print in upper case\n',
                "check_type": "exact",
                "expected_output": "PYTHON FOR BIOLOGIST",
                "expected_description": "output: PYTHON FOR BIOLOGIST",
                "hints": ["`.upper()` method.", "`print(txt.upper())`"],
                "solution": 'txt = "Python for Biologist"\nprint(txt.upper())',
                "topic": "string methods: upper()",
            },
            {
                "id": "m2_e5",
                "title": "Replace Character",
                "question": 'Replace **P** with **L** in `"Python for Biologist"` and print.',
                "starter_code": 'txt = "Python for Biologist"\n# Replace P with L\n',
                "check_type": "exact",
                "expected_output": "Lython for Biologist",
                "expected_description": "output: Lython for Biologist",
                "hints": ["`.replace(old, new)` method.", '`print(txt.replace("P", "L"))`'],
                "solution": 'txt = "Python for Biologist"\nprint(txt.replace("P", "L"))',
                "topic": "string methods: replace()",
            },
            {
                "id": "m2_e6",
                "title": "AT Content",
                "question": (
                    "Calculate and print the **AT content (%)** of:\n\n"
                    "`DNA = \"ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT\"`\n\n"
                    "*AT% = (A + T) / length × 100*"
                ),
                "starter_code": 'DNA = "ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT"\n# Calculate AT content\n',
                "check_type": "number",
                "expected_output": "68.52",
                "expected_description": "AT content ≈ 68.52% (print the unrounded value or round to 2 decimals)",
                "hints": [
                    'Use `.count("A")` and `.count("T")`.',
                    'at = (DNA.count("A") + DNA.count("T")) / len(DNA) * 100\nprint(at)',
                ],
                "solution": (
                    'DNA = "ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT"\n'
                    'at = (DNA.count("A") + DNA.count("T")) / len(DNA) * 100\nprint(at)'
                ),
                "topic": "string methods: count(), len()",
            },
            {
                "id": "m2_e7",
                "title": "DNA Complement",
                "question": (
                    "Print the **complement** of:\n\n"
                    "`DNA = \"ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT\"`\n\n"
                    "*A↔T, C↔G — use placeholders to avoid double-replacing.*"
                ),
                "starter_code": 'DNA = "ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT"\n# Get complement\n',
                "check_type": "exact",
                "expected_output": "TGACTAGCTAATGCATATCATAAACGATAGTATGTATATATAGCTACGCAAGTA",
                "expected_description": "the complement strand",
                "hints": [
                    "Replace A→x first, then T→A, then x→T. Do the same for C/G.",
                    "comp = DNA.replace('A','x').replace('T','A').replace('x','T')\n"
                    "comp = comp.replace('C','y').replace('G','C').replace('y','G')\nprint(comp)",
                ],
                "solution": (
                    'DNA = "ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT"\n'
                    "comp = DNA.replace('A','x').replace('T','A').replace('x','T')\n"
                    "comp = comp.replace('C','y').replace('G','C').replace('y','G')\nprint(comp)"
                ),
                "topic": "string methods: replace() chaining",
            },
            {
                "id": "m2_e8",
                "title": "EcoRI Restriction Fragments",
                "question": (
                    "The sequence below has an **EcoRI** site (GAATTC). "
                    "EcoRI cuts between G and AATTC.\n\n"
                    "`DNA = \"ACTGATCGATTACGTATAGTAGAATTCTATCATACATATATATCGATGCGTTCAT\"`\n\n"
                    "Print the **length of each fragment**."
                ),
                "starter_code": 'DNA = "ACTGATCGATTACGTATAGTAGAATTCTATCATACATATATATCGATGCGTTCAT"\n# Calculate fragment lengths\n',
                "check_type": "contains",
                "expected_output": "22",
                "expected_description": "first fragment 22 bp, second 33 bp",
                "hints": [
                    '`DNA.find("GAATTC")` gives the position of the cut site.',
                    "cut = DNA.find(\"GAATTC\") + 1\nprint(len(DNA[:cut]))\nprint(len(DNA[cut:]))",
                ],
                "solution": (
                    'DNA = "ACTGATCGATTACGTATAGTAGAATTCTATCATACATATATATCGATGCGTTCAT"\n'
                    'cut = DNA.find("GAATTC") + 1\n'
                    "print(len(DNA[:cut]))\nprint(len(DNA[cut:]))"
                ),
                "topic": "string slicing, find()",
            },
            {
                "id": "m2_e9",
                "title": "FASTA Header Parsing",
                "question": (
                    "UniProt FASTA headers follow this format:\n"
                    "```\n>sp|P04637|P53_HUMAN Cellular tumor antigen p53 OS=Homo sapiens GN=TP53\n```\n\n"
                    "Use `.split()` to extract:\n"
                    "1. The accession number: `P04637` (between the first and second `|`)\n"
                    "2. The gene name: `TP53` (the value after `GN=`)\n\n"
                    "Print each on its own line."
                ),
                "starter_code": (
                    "header = \">sp|P04637|P53_HUMAN Cellular tumor antigen p53 OS=Homo sapiens GN=TP53\"\n"
                    "# Extract accession (between first and second |)\n"
                    "# Extract gene name (after GN=)\n"
                ),
                "check_type": "exact",
                "expected_output": "P04637\nTP53",
                "expected_description": "P04637 on first line, TP53 on second line",
                "hints": [
                    "`header.split(\"|\")` splits on the pipe. The accession is at index [1].",
                    "For GN=: split the header by spaces, find the part that starts with \"GN=\", then split that on \"=\".",
                ],
                "solution": (
                    "header = \">sp|P04637|P53_HUMAN Cellular tumor antigen p53 OS=Homo sapiens GN=TP53\"\n"
                    "accession = header.split(\"|\")[1]\n"
                    "print(accession)\n"
                    "gn_field = [f for f in header.split() if f.startswith(\"GN=\")][0]\n"
                    "print(gn_field.split(\"=\")[1])"
                ),
                "topic": "string split, FASTA parsing, UniProt",
            },
            {
                "id": "m2_e10",
                "title": "Joining Sequence Fragments",
                "question": (
                    "After sequencing, a gene is assembled from fragments. "
                    "`\"\".join(list)` concatenates them with no separator.\n\n"
                    "Given:\n"
                    "```python\nfragments = [\"ATGCGT\", \"CGTAAG\", \"AAGCCC\", \"CCCTTA\"]\n```\n\n"
                    "Assemble the fragments into one string and print:\n"
                    "1. The full assembled sequence\n"
                    "2. Its total length"
                ),
                "starter_code": (
                    "fragments = [\"ATGCGT\", \"CGTAAG\", \"AAGCCC\", \"CCCTTA\"]\n"
                    "# Assemble with join\n"
                    "# Print assembled sequence and its length\n"
                ),
                "check_type": "contains",
                "expected_output": "ATGCGTCGTAAGAAGCCCCCCTTA",
                "expected_description": "assembled sequence ATGCGTCGTAAGAAGCCCCCCTTA",
                "hints": [
                    '`"".join(fragments)` joins all items in the list with no separator.',
                    "assembled = \"\".join(fragments)\nprint(assembled)\nprint(len(assembled))",
                ],
                "solution": (
                    "fragments = [\"ATGCGT\", \"CGTAAG\", \"AAGCCC\", \"CCCTTA\"]\n"
                    "assembled = \"\".join(fragments)\n"
                    "print(assembled)\n"
                    "print(len(assembled))"
                ),
                "topic": "string join, sequence assembly",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m3",
        "title": "Module 3: Numbers & Arithmetic",
        "icon": "🔢",
        "summary": (
            "From GC percentages to p-values, numbers power every biological calculation. "
            "Learn Python's numeric types and arithmetic operators."
        ),
        "exercises": [
            {
                "id": "m3_e1",
                "title": "Addition",
                "question": "Print the result of **1 + 7 + 54**.",
                "starter_code": "# Add 1, 7 and 54\n",
                "check_type": "exact",
                "expected_output": "62",
                "expected_description": "output: 62",
                "hints": ["Use `+`.", "`print(1 + 7 + 54)`"],
                "solution": "print(1 + 7 + 54)",
                "topic": "arithmetic operators",
            },
            {
                "id": "m3_e2",
                "title": "Subtraction",
                "question": "Print the result of **234 − 389**.",
                "starter_code": "# Subtract 389 from 234\n",
                "check_type": "exact",
                "expected_output": "-155",
                "expected_description": "output: -155",
                "hints": ["Use `-`.", "`print(234 - 389)`"],
                "solution": "print(234 - 389)",
                "topic": "arithmetic operators",
            },
            {
                "id": "m3_e3",
                "title": "Multiplication",
                "question": "Print the result of **632 × 78**.",
                "starter_code": "# Multiply 632 by 78\n",
                "check_type": "exact",
                "expected_output": "49296",
                "expected_description": "output: 49296",
                "hints": ["Use `*`.", "`print(632 * 78)`"],
                "solution": "print(632 * 78)",
                "topic": "arithmetic operators",
            },
            {
                "id": "m3_e4",
                "title": "Division",
                "question": "Print **3 ÷ 3**.",
                "starter_code": "# Divide 3 by 3\n",
                "check_type": "exact",
                "expected_output": "1.0",
                "expected_description": "output: 1.0",
                "hints": ["Python 3 `/` always returns float.", "`print(3 / 3)`"],
                "solution": "print(3 / 3)",
                "topic": "float division",
            },
            {
                "id": "m3_e5",
                "title": "Variable Arithmetic",
                "question": "Assign **38** to `my_variable`, then print `my_variable / 2`.",
                "starter_code": "# Assign 38 to my_variable, divide by 2\n",
                "check_type": "exact",
                "expected_output": "19.0",
                "expected_description": "output: 19.0",
                "hints": ["`my_variable = 38`", "`print(my_variable / 2)`"],
                "solution": "my_variable = 38\nprint(my_variable / 2)",
                "topic": "variables, arithmetic",
            },
            {
                "id": "m3_e6",
                "title": "Order of Operations",
                "question": (
                    "Print `1 - 1 - 1`. "
                    "Then use **brackets** to make the result equal `1` and print that too."
                ),
                "starter_code": "# 1-1-1 normally\n\n# Now use brackets to get 1\n",
                "check_type": "contains",
                "expected_output": "1",
                "expected_description": "second print should output 1",
                "hints": ["`1 - 1 - 1` = -1 (left-to-right).", "`print(1 - (1 - 1))`"],
                "solution": "print(1 - 1 - 1)\nprint(1 - (1 - 1))",
                "topic": "operator precedence, brackets",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m4",
        "title": "Module 4: Data Structures",
        "icon": "📦",
        "summary": (
            "Lists of genes, dictionaries of codon tables, tuples of coordinates — "
            "biological data lives in structured collections. Learn Python lists, tuples and dictionaries."
        ),
        "exercises": [
            {
                "id": "m4_e1",
                "title": "Create a Tuple",
                "question": "Create a **tuple** containing `5` and `7`, then print it.",
                "starter_code": "# Create tuple with 5 and 7\n",
                "check_type": "exact",
                "expected_output": "(5, 7)",
                "expected_description": "output: (5, 7)",
                "hints": ["Tuples use `()`.", "`my_tuple = (5, 7)\nprint(my_tuple)`"],
                "solution": "my_tuple = (5, 7)\nprint(my_tuple)",
                "topic": "tuples",
            },
            {
                "id": "m4_e2",
                "title": "Create a List",
                "question": "Create a **list** `[7, 1, 4, 5, 9, 23]` and print it.",
                "starter_code": "# Create the list\n",
                "check_type": "exact",
                "expected_output": "[7, 1, 4, 5, 9, 23]",
                "expected_description": "output: [7, 1, 4, 5, 9, 23]",
                "hints": ["Lists use `[]`.", "`my_list = [7, 1, 4, 5, 9, 23]\nprint(my_list)`"],
                "solution": "my_list = [7, 1, 4, 5, 9, 23]\nprint(my_list)",
                "topic": "lists",
            },
            {
                "id": "m4_e3",
                "title": "Append to a List",
                "question": (
                    'Start with `message = ["hello"]`. '
                    '**Append** `"world"` to it, then print.'
                ),
                "starter_code": 'message = ["hello"]\n# Append "world"\n',
                "check_type": "exact",
                "expected_output": "['hello', 'world']",
                "expected_description": "output: ['hello', 'world']",
                "hints": ["`.append()` adds to the end.", '`message.append("world")`'],
                "solution": 'message = ["hello"]\nmessage.append("world")\nprint(message)',
                "topic": "lists: append()",
            },
            {
                "id": "m4_e4",
                "title": "List Length & Indexing",
                "question": (
                    'Given `message = ["hello", "world"]`:\n'
                    "1. Print its **length**\n"
                    "2. Print the **second element**"
                ),
                "starter_code": 'message = ["hello", "world"]\n',
                "check_type": "contains",
                "expected_output": "world",
                "expected_description": "output contains 2 and 'world'",
                "hints": ["`len(message)` for length.", "`message[1]` for second element (index 1)."],
                "solution": 'message = ["hello", "world"]\nprint(len(message))\nprint(message[1])',
                "topic": "lists: len(), indexing",
            },
            {
                "id": "m4_e5",
                "title": "Codon Dictionary",
                "question": (
                    "Create a dictionary `codon_table` with:\n"
                    "- `'ATG'` → `'Methionine'`\n"
                    "- `'TAA'` → `'Stop'`\n"
                    "- `'GGG'` → `'Glycine'`\n\n"
                    "Print the amino acid for codon `'ATG'`."
                ),
                "starter_code": "# Create codon_table dictionary\n\n# Print amino acid for ATG\n",
                "check_type": "exact",
                "expected_output": "Methionine",
                "expected_description": "output: Methionine",
                "hints": [
                    "Dictionaries: `{key: value}`",
                    '`codon_table = {"ATG": "Methionine", "TAA": "Stop", "GGG": "Glycine"}\nprint(codon_table["ATG"])`',
                ],
                "solution": (
                    'codon_table = {"ATG": "Methionine", "TAA": "Stop", "GGG": "Glycine"}\n'
                    'print(codon_table["ATG"])'
                ),
                "topic": "dictionaries",
            },
            {
                "id": "m4_e6",
                "title": "Gene Sets",
                "question": (
                    "Sets store **unique** items and support fast membership testing and set operations.\n\n"
                    "Two experiments identified differentially expressed genes:\n"
                    "```python\nhypoxia_genes = {\"VEGFA\", \"HIF1A\", \"EGLN1\", \"LDHA\", \"SLC2A1\"}\n"
                    "cancer_genes  = {\"TP53\", \"EGLN1\", \"MYC\", \"VEGFA\", \"KRAS\"}\n```\n\n"
                    "Print (sorted alphabetically):\n"
                    "1. Genes in **both** conditions (intersection `&`)\n"
                    "2. Genes in hypoxia **only** (difference `-`)\n"
                    "3. Total unique genes across **either** condition (union `|`) — print the count"
                ),
                "starter_code": (
                    "hypoxia_genes = {\"VEGFA\", \"HIF1A\", \"EGLN1\", \"LDHA\", \"SLC2A1\"}\n"
                    "cancer_genes  = {\"TP53\", \"EGLN1\", \"MYC\", \"VEGFA\", \"KRAS\"}\n"
                    "# 1. Intersection\n"
                    "# 2. Hypoxia only\n"
                    "# 3. Count of union\n"
                ),
                "check_type": "contains",
                "expected_output": "EGLN1",
                "expected_description": "intersection includes EGLN1 and VEGFA; hypoxia-only includes HIF1A; union count is 8",
                "hints": [
                    "Use `&` for intersection, `-` for difference, `|` for union.",
                    "print(sorted(hypoxia_genes & cancer_genes))",
                ],
                "solution": (
                    "hypoxia_genes = {\"VEGFA\", \"HIF1A\", \"EGLN1\", \"LDHA\", \"SLC2A1\"}\n"
                    "cancer_genes  = {\"TP53\", \"EGLN1\", \"MYC\", \"VEGFA\", \"KRAS\"}\n"
                    "print(sorted(hypoxia_genes & cancer_genes))\n"
                    "print(sorted(hypoxia_genes - cancer_genes))\n"
                    "print(len(hypoxia_genes | cancer_genes))"
                ),
                "topic": "sets, intersection, union, difference, gene lists",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m4b",
        "title": "Module 4b: Conditional Statements",
        "icon": "🔀",
        "summary": (
            "Decision-making is essential in bioinformatics: "
            "Is this sequence long enough? Does it start with ATG? "
            "Learn if, elif and else to make your programs smart."
        ),
        "exercises": [
            {
                "id": "m4b_e1",
                "title": "Simple If",
                "question": "Assign `7` to `x`. If it is greater than 0, print `\"x is a positive number\"`.",
                "starter_code": "# Assign 7 to x, check if positive\n",
                "check_type": "exact",
                "expected_output": "x is a positive number",
                "expected_description": "output: x is a positive number",
                "hints": ["`if x > 0:`", 'x = 7\nif x > 0:\n    print("x is a positive number")'],
                "solution": 'x = 7\nif x > 0:\n    print("x is a positive number")',
                "topic": "if statements",
            },
            {
                "id": "m4b_e2",
                "title": "If / Else",
                "question": "For `y = -170`, print `\"positive\"` if > 0, else `\"negative\"`.",
                "starter_code": "y = -170\n# Check positive or negative\n",
                "check_type": "exact",
                "expected_output": "negative",
                "expected_description": "output: negative",
                "hints": ["Use `if y > 0: ... else: ...`"],
                "solution": 'y = -170\nif y > 0:\n    print("positive")\nelse:\n    print("negative")',
                "topic": "if/else statements",
            },
            {
                "id": "m4b_e3",
                "title": "If / Elif / Else",
                "question": "For `z = 0`: print `\"positive\"` / `\"zero\"` / `\"negative\"` as appropriate.",
                "starter_code": "z = 0\n# Three-way check\n",
                "check_type": "exact",
                "expected_output": "zero",
                "expected_description": "output: zero",
                "hints": [
                    "Use `if ... elif z == 0 ... else`.",
                    'if z > 0:\n    print("positive")\nelif z == 0:\n    print("zero")\nelse:\n    print("negative")',
                ],
                "solution": 'z = 0\nif z > 0:\n    print("positive")\nelif z == 0:\n    print("zero")\nelse:\n    print("negative")',
                "topic": "if/elif/else",
            },
            {
                "id": "m4b_e4",
                "title": "Start Codon Check",
                "question": (
                    "Check if the first codon of `dna = 'ATGACATGA'` is **ATG**.\n"
                    "Print `\"Start codon found!\"` or `\"No start codon.\"`"
                ),
                "starter_code": "dna = 'ATGACATGA'\n# Check first 3 bases\n",
                "check_type": "exact",
                "expected_output": "Start codon found!",
                "expected_description": "output: Start codon found!",
                "hints": [
                    "Slice the first 3 bases: `dna[:3]`",
                    'if dna[:3] == "ATG":\n    print("Start codon found!")\nelse:\n    print("No start codon.")',
                ],
                "solution": (
                    "dna = 'ATGACATGA'\n"
                    'if dna[:3] == "ATG":\n    print("Start codon found!")\n'
                    'else:\n    print("No start codon.")'
                ),
                "topic": "string slicing, conditionals",
            },
            {
                "id": "m4b_e5",
                "title": "Gene Expression Classifier",
                "question": (
                    "For `expression_level = 125`, classify:\n"
                    "- `> 100` → `\"Highly expressed\"`\n"
                    "- `50–100` → `\"Moderately expressed\"`\n"
                    "- `< 50` → `\"Lowly expressed\"`"
                ),
                "starter_code": "expression_level = 125\n# Classify\n",
                "check_type": "exact",
                "expected_output": "Highly expressed",
                "expected_description": "output: Highly expressed",
                "hints": [
                    "Use `if ... elif ... else` with thresholds 100 and 50.",
                    'if expression_level > 100:\n    print("Highly expressed")',
                ],
                "solution": (
                    'expression_level = 125\n'
                    'if expression_level > 100:\n    print("Highly expressed")\n'
                    'elif expression_level >= 50:\n    print("Moderately expressed")\n'
                    'else:\n    print("Lowly expressed")'
                ),
                "topic": "if/elif/else, biology thresholds",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m5",
        "title": "Module 5: Functions & Loops",
        "icon": "🔁",
        "summary": (
            "Functions let you reuse code — write a GC content calculator once, "
            "call it on thousands of sequences. Loops process every gene in a genome file automatically. "
            "Together they are the foundation of bioinformatics scripting."
        ),
        "exercises": [
            {
                "id": "m5_e1",
                "title": "Define a Function",
                "question": "Define `greet(name)` that prints `Hello <name>!`. Call `greet('Biologist')`.",
                "starter_code": "# Define greet and call it\n",
                "check_type": "exact",
                "expected_output": "Hello Biologist!",
                "expected_description": "output: Hello Biologist!",
                "hints": [
                    "Use `def greet(name):`",
                    'def greet(name):\n    print("Hello " + name + "!")\n\ngreet("Biologist")',
                ],
                "solution": 'def greet(name):\n    print("Hello " + name + "!")\n\ngreet("Biologist")',
                "topic": "function definition, arguments",
            },
            {
                "id": "m5_e2",
                "title": "Return Value",
                "question": "Define `add_and_return(a, b)` that **returns** `a + b`. Call with 5 and 7, print result.",
                "starter_code": "# Define function then call it\n",
                "check_type": "exact",
                "expected_output": "12",
                "expected_description": "output: 12",
                "hints": ["Use `return a + b`.", "print(add_and_return(5, 7))"],
                "solution": "def add_and_return(a, b):\n    return a + b\n\nprint(add_and_return(5, 7))",
                "topic": "functions: return statement",
            },
            {
                "id": "m5_e3",
                "title": "GC Content Function",
                "question": (
                    "Write `gc_content(seq)` returning GC% (rounded to 1 decimal).\n\n"
                    "Test with `AACTCGTCATCTAC` → expected ≈ **42.9**"
                ),
                "starter_code": "# Define gc_content\n\n# Test it\n",
                "check_type": "number",
                "expected_output": "42.9",
                "expected_description": "GC content of AACTCGTCATCTAC ≈ 42.9%",
                "hints": [
                    "GC% = (G + C) / len(seq) × 100",
                    "def gc_content(seq):\n    return round((seq.count('G') + seq.count('C')) / len(seq) * 100, 1)",
                ],
                "solution": (
                    "def gc_content(seq):\n"
                    "    return round((seq.count('G') + seq.count('C')) / len(seq) * 100, 1)\n\n"
                    "print(gc_content('AACTCGTCATCTAC'))"
                ),
                "topic": "functions, string methods, bioinformatics",
            },
            {
                "id": "m5_e4",
                "title": "While Loop — 1 to 5",
                "question": "Use a **while loop** to print numbers **1 to 5**, one per line.",
                "starter_code": "# While loop: print 1 to 5\n",
                "check_type": "exact",
                "expected_output": "1\n2\n3\n4\n5",
                "expected_description": "1 2 3 4 5 on separate lines",
                "hints": ["Init `i = 1`, loop `while i <= 5`.", "i = 1\nwhile i <= 5:\n    print(i)\n    i += 1"],
                "solution": "i = 1\nwhile i <= 5:\n    print(i)\n    i += 1",
                "topic": "while loops",
            },
            {
                "id": "m5_e5",
                "title": "For Loop — Sum",
                "question": "Use a **for loop** to print the sum of `[17, 1, 7, 77, 55, 5]`.",
                "starter_code": "numbers = [17, 1, 7, 77, 55, 5]\n# Sum with for loop\n",
                "check_type": "exact",
                "expected_output": "162",
                "expected_description": "output: 162",
                "hints": [
                    "Accumulator: `total = 0`, add each number.",
                    "total = 0\nfor n in numbers:\n    total += n\nprint(total)",
                ],
                "solution": "numbers = [17, 1, 7, 77, 55, 5]\ntotal = 0\nfor n in numbers:\n    total += n\nprint(total)",
                "topic": "for loops, accumulator pattern",
            },
            {
                "id": "m5_e6",
                "title": "Codon Iterator",
                "question": (
                    "Given `dna = \"ATGCATGGCTAA\"`, print every **codon** (triplet), one per line.\n\n"
                    "Expected output: `ATG`, `CAT`, `GGC`, `TAA`"
                ),
                "starter_code": 'dna = "ATGCATGGCTAA"\n# Print each codon\n',
                "check_type": "exact",
                "expected_output": "ATG\nCAT\nGGC\nTAA",
                "expected_description": "ATG CAT GGC TAA on separate lines",
                "hints": [
                    "`range(0, len(dna), 3)` steps every 3rd position.",
                    "for i in range(0, len(dna), 3):\n    print(dna[i:i+3])",
                ],
                "solution": 'dna = "ATGCATGGCTAA"\nfor i in range(0, len(dna), 3):\n    print(dna[i:i+3])',
                "topic": "for loops, range(), codons",
            },
            {
                "id": "m5_e7",
                "title": "enumerate() — Codon Positions",
                "question": (
                    "`enumerate()` gives you both the **index** and **value** in a loop — no manual counter needed.\n\n"
                    "Given `dna = \"ATGAAACCCGGT\"`, use a list comprehension to make a codon list, "
                    "then use `enumerate(codons, start=1)` to print:\n"
                    "```\nCodon 1: ATG\nCodon 2: AAA\nCodon 3: CCC\nCodon 4: GGT\n```"
                ),
                "starter_code": (
                    "dna = \"ATGAAACCCGGT\"\n"
                    "codons = [dna[i:i+3] for i in range(0, len(dna), 3)]\n"
                    "# Use enumerate(codons, start=1) to print position and codon\n"
                ),
                "check_type": "exact",
                "expected_output": "Codon 1: ATG\nCodon 2: AAA\nCodon 3: CCC\nCodon 4: GGT",
                "expected_description": "Codon 1: ATG through Codon 4: GGT",
                "hints": [
                    "`for i, codon in enumerate(codons):` — i starts at 0 by default.",
                    "`for i, codon in enumerate(codons, start=1):` starts numbering from 1.",
                ],
                "solution": (
                    "dna = \"ATGAAACCCGGT\"\n"
                    "codons = [dna[i:i+3] for i in range(0, len(dna), 3)]\n"
                    "for i, codon in enumerate(codons, start=1):\n"
                    "    print(f\"Codon {i}: {codon}\")"
                ),
                "topic": "enumerate(), for loops, codons",
            },
            {
                "id": "m5_e8",
                "title": "zip() — Bases and Quality Scores",
                "question": (
                    "`zip()` pairs elements from two lists — essential for Illumina sequencing data "
                    "where every base has a Phred quality score.\n\n"
                    "Use `zip()` to loop over bases and quality scores together, printing each base, "
                    "its score, and `PASS` (score >= 20) or `FAIL`:\n"
                    "```\nA  38  PASS\nT  15  FAIL\nG  40  PASS\nC  36  PASS\nA  12  FAIL\n```"
                ),
                "starter_code": (
                    "bases   = ['A', 'T', 'G', 'C', 'A']\n"
                    "quality = [38, 15, 40, 36, 12]\n"
                    "# Use zip(bases, quality) and print base, score, PASS/FAIL\n"
                ),
                "check_type": "exact",
                "expected_output": "A  38  PASS\nT  15  FAIL\nG  40  PASS\nC  36  PASS\nA  12  FAIL",
                "expected_description": "each base with quality score and PASS/FAIL label",
                "hints": [
                    "`for base, q in zip(bases, quality):` pairs each base with its quality.",
                    "label = \"PASS\" if q >= 20 else \"FAIL\"",
                ],
                "solution": (
                    "bases   = ['A', 'T', 'G', 'C', 'A']\n"
                    "quality = [38, 15, 40, 36, 12]\n"
                    "for base, q in zip(bases, quality):\n"
                    "    label = \"PASS\" if q >= 20 else \"FAIL\"\n"
                    "    print(f\"{base}  {q}  {label}\")"
                ),
                "topic": "zip(), Phred quality scores, paired iteration",
            },
            {
                "id": "m5_e9",
                "title": "List Comprehension — Filter by GC",
                "question": (
                    "List comprehensions build a new list in one line: `[expr for item in iterable if condition]`\n\n"
                    "Given a list of sequences, use a **list comprehension** to keep only those "
                    "with GC content >= 50%. Print the filtered list.\n\n"
                    "```python\nsequences = [\"ATATATAT\", \"GCGCGCGC\", \"ATGCATGC\", \"AAAACCCC\", \"GCTATAGC\"]\n```"
                ),
                "starter_code": (
                    "sequences = [\"ATATATAT\", \"GCGCGCGC\", \"ATGCATGC\", \"AAAACCCC\", \"GCTATAGC\"]\n"
                    "# Use a list comprehension: [seq for seq in sequences if gc_condition]\n"
                    "# GC fraction = (seq.count('G') + seq.count('C')) / len(seq)\n"
                ),
                "check_type": "contains",
                "expected_output": "GCGCGCGC",
                "expected_description": "filtered list containing GCGCGCGC, ATGCATGC, GCTATAGC",
                "hints": [
                    "[seq for seq in sequences if condition]",
                    "(seq.count('G') + seq.count('C')) / len(seq) >= 0.5",
                ],
                "solution": (
                    "sequences = [\"ATATATAT\", \"GCGCGCGC\", \"ATGCATGC\", \"AAAACCCC\", \"GCTATAGC\"]\n"
                    "high_gc = [seq for seq in sequences\n"
                    "           if (seq.count('G') + seq.count('C')) / len(seq) >= 0.5]\n"
                    "print(high_gc)"
                ),
                "topic": "list comprehension, GC content filtering",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m6",
        "title": "Module 6: Packages & Error Handling",
        "icon": "📚",
        "summary": (
            "Python's ecosystem of packages makes complex tasks simple. "
            "Learn to import modules and handle errors gracefully — "
            "essential when processing noisy real-world biological data."
        ),
        "exercises": [
            {
                "id": "m6_e1",
                "title": "Try / Except",
                "question": "Catch `ZeroDivisionError` when dividing 10 by 0. Print `\"Cannot divide by zero!\"`.",
                "starter_code": "# Try dividing 10 by 0\n",
                "check_type": "exact",
                "expected_output": "Cannot divide by zero!",
                "expected_description": "output: Cannot divide by zero!",
                "hints": ["Use `try: ... except ZeroDivisionError: ...`"],
                "solution": 'try:\n    result = 10 / 0\nexcept ZeroDivisionError:\n    print("Cannot divide by zero!")',
                "topic": "try/except, exceptions",
            },
            {
                "id": "m6_e2",
                "title": "math Module",
                "question": "Import `math`. Print `math.factorial(5)` and `math.sqrt(144)`.",
                "starter_code": "# Import math and use it\n",
                "check_type": "contains",
                "expected_output": "120",
                "expected_description": "output contains 120 (5!) and 12.0 (√144)",
                "hints": ["`import math`", "print(math.factorial(5))\nprint(math.sqrt(144))"],
                "solution": "import math\nprint(math.factorial(5))\nprint(math.sqrt(144))",
                "topic": "importing modules, math",
            },
            {
                "id": "m6_e3",
                "title": "NumPy Mean",
                "question": "Import `numpy as np`. Create array `[1,2,3,4,5]` and print its **mean**.",
                "starter_code": "import numpy as np\n# Create array and print mean\n",
                "check_type": "exact",
                "expected_output": "3.0",
                "expected_description": "output: 3.0",
                "hints": ["`np.array([1,2,3,4,5])`", "print(np.mean(arr))"],
                "solution": "import numpy as np\narr = np.array([1, 2, 3, 4, 5])\nprint(np.mean(arr))",
                "topic": "numpy, arrays",
            },
            {
                "id": "m6_e4",
                "title": "GC Content with NumPy",
                "question": (
                    "Given `seqs = ['ATGCGC', 'AATTCC', 'GCGCGC', 'ATATAT']`, "
                    "compute GC% for each, then print the **mean GC%** (rounded to 1 decimal) using numpy."
                ),
                "starter_code": "import numpy as np\nseqs = ['ATGCGC', 'AATTCC', 'GCGCGC', 'ATATAT']\n# Compute mean GC%\n",
                "check_type": "number",
                "expected_output": "50.0",
                "expected_description": "mean GC% = 50.0",
                "hints": [
                    "List comprehension for GC%: `[(s.count('G') + s.count('C')) / len(s) * 100 for s in seqs]`",
                    "print(round(np.mean(gc_list), 1))",
                ],
                "solution": (
                    "import numpy as np\nseqs = ['ATGCGC', 'AATTCC', 'GCGCGC', 'ATATAT']\n"
                    "gc_list = [(s.count('G') + s.count('C')) / len(s) * 100 for s in seqs]\n"
                    "print(round(np.mean(gc_list), 1))"
                ),
                "topic": "numpy, loops, bioinformatics",
            },
            {
                "id": "m6_e5",
                "title": "Regular Expressions — Restriction Sites",
                "question": (
                    "The `re` module finds patterns in strings — far more powerful than `.find()`.\n\n"
                    "Given `seq = \"ATGAATTCGCGGATCCATGAATTCGGATCC\"`:\n\n"
                    "1. Use `re.findall('GAATTC', seq)` to count EcoRI sites — print the count\n"
                    "2. Use `re.finditer('GGATCC', seq)` to find BamHI sites — print each **position** (`.start()`)"
                ),
                "starter_code": (
                    "import re\n"
                    "seq = \"ATGAATTCGCGGATCCATGAATTCGGATCC\"\n"
                    "# Count EcoRI sites (GAATTC) with re.findall()\n"
                    "# Print positions of BamHI sites (GGATCC) with re.finditer()\n"
                ),
                "check_type": "contains",
                "expected_output": "2",
                "expected_description": "2 EcoRI sites; BamHI at positions 10 and 24",
                "hints": [
                    "`re.findall('GAATTC', seq)` returns a list of all matches; use `len()` to count.",
                    "for m in re.finditer('GGATCC', seq):\n    print(m.start())",
                ],
                "solution": (
                    "import re\n"
                    "seq = \"ATGAATTCGCGGATCCATGAATTCGGATCC\"\n"
                    "ecori = re.findall('GAATTC', seq)\n"
                    "print(len(ecori))\n"
                    "for m in re.finditer('GGATCC', seq):\n"
                    "    print(m.start())"
                ),
                "topic": "re module, regular expressions, restriction sites",
            },
            {
                "id": "m6_e6",
                "title": "Reading FASTA Data Line by Line",
                "question": (
                    "In real bioinformatics you read sequences from files. "
                    "Here we use `io.StringIO` to simulate a file in memory.\n\n"
                    "Complete the loop: skip header lines (starting with `>`), "
                    "accumulate the total number of bases, and print the result.\n\n"
                    "Expected output: `Total bases: 24`"
                ),
                "starter_code": (
                    "import io\n\n"
                    "fasta = io.StringIO(\">Gene1\\nATGCGT\\n>Gene2\\nCCGAAT\\n>Gene3\\nTTAAGGCCGATT\\n\")\n"
                    "total = 0\n"
                    "for line in fasta:\n"
                    "    line = line.strip()\n"
                    "    # Skip blank lines and headers; add base count for sequence lines\n"
                    "print(f\"Total bases: {total}\")\n"
                ),
                "check_type": "exact",
                "expected_output": "Total bases: 24",
                "expected_description": "Total bases: 24",
                "hints": [
                    "Check `if line and not line.startswith('>'):`",
                    "total += len(line)",
                ],
                "solution": (
                    "import io\n\n"
                    "fasta = io.StringIO(\">Gene1\\nATGCGT\\n>Gene2\\nCCGAAT\\n>Gene3\\nTTAAGGCCGATT\\n\")\n"
                    "total = 0\n"
                    "for line in fasta:\n"
                    "    line = line.strip()\n"
                    "    if line and not line.startswith('>'):\n"
                    "        total += len(line)\n"
                    "print(f\"Total bases: {total}\")"
                ),
                "topic": "file reading, io.StringIO, FASTA parsing",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m7",
        "title": "Module 7: NumPy Arrays",
        "icon": "🔭",
        "summary": (
            "NumPy is the backbone of scientific Python. Arrays are faster and more memory-efficient "
            "than Python lists, and support vectorised operations — critical when processing millions "
            "of genomic data points."
        ),
        "exercises": [
            {
                "id": "m7_e1",
                "title": "Create 1D Array",
                "question": (
                    "Create a NumPy array from `[10, 20, 30, 40, 50]`. "
                    "Print its **sum** and **mean** on separate lines."
                ),
                "starter_code": "import numpy as np\n# Create array, print sum and mean\n",
                "check_type": "contains",
                "expected_output": "150",
                "expected_description": "sum=150, mean=30.0",
                "hints": [
                    "`arr = np.array([10, 20, 30, 40, 50])`",
                    "print(arr.sum())\nprint(arr.mean())",
                ],
                "solution": "import numpy as np\narr = np.array([10, 20, 30, 40, 50])\nprint(arr.sum())\nprint(arr.mean())",
                "topic": "numpy arrays, sum, mean",
            },
            {
                "id": "m7_e2",
                "title": "2D Array Indexing",
                "question": (
                    "Create a 2D array:\n```python\na = np.array([[1,2,3],[4,5,6],[7,8,9]])\n```\n"
                    "Print the **element at row 1, column 2** (value: 6)."
                ),
                "starter_code": "import numpy as np\na = np.array([[1,2,3],[4,5,6],[7,8,9]])\n# Print element at row 1, col 2\n",
                "check_type": "exact",
                "expected_output": "6",
                "expected_description": "output: 6",
                "hints": ["2D indexing: `a[row, col]`", "`print(a[1, 2])`"],
                "solution": "import numpy as np\na = np.array([[1,2,3],[4,5,6],[7,8,9]])\nprint(a[1, 2])",
                "topic": "numpy 2D arrays, indexing",
            },
            {
                "id": "m7_e3",
                "title": "Boolean Indexing",
                "question": (
                    "Given `expression_data = np.array([12, 340, 5, 890, 45, 1200, 3])`, "
                    "print all values **> 100** (highly expressed genes)."
                ),
                "starter_code": "import numpy as np\nexpression_data = np.array([12, 340, 5, 890, 45, 1200, 3])\n# Print values > 100\n",
                "check_type": "contains",
                "expected_output": "340",
                "expected_description": "output contains 340, 890, 1200",
                "hints": [
                    "Boolean mask: `expression_data > 100` gives True/False array.",
                    "`print(expression_data[expression_data > 100])`",
                ],
                "solution": "import numpy as np\nexpression_data = np.array([12, 340, 5, 890, 45, 1200, 3])\nprint(expression_data[expression_data > 100])",
                "topic": "numpy boolean indexing",
            },
            {
                "id": "m7_e4",
                "title": "Element-wise Operations",
                "question": (
                    "Given two arrays of gene expression values from two samples, "
                    "compute the **fold change** (sample_b / sample_a) and print it.\n\n"
                    "```python\nsample_a = np.array([100, 200, 150, 80])\nsample_b = np.array([300, 100, 450, 160])\n```"
                ),
                "starter_code": "import numpy as np\nsample_a = np.array([100, 200, 150, 80])\nsample_b = np.array([300, 100, 450, 160])\n# Compute fold change\n",
                "check_type": "contains",
                "expected_output": "3.",
                "expected_description": "output contains fold changes: 3.0, 0.5, 3.0, 2.0",
                "hints": [
                    "Element-wise division: `sample_b / sample_a`",
                    "`print(sample_b / sample_a)`",
                ],
                "solution": "import numpy as np\nsample_a = np.array([100, 200, 150, 80])\nsample_b = np.array([300, 100, 450, 160])\nprint(sample_b / sample_a)",
                "topic": "numpy vectorised operations",
            },
            {
                "id": "m7_e5",
                "title": "Reshape & Shape",
                "question": (
                    "Create `np.arange(12)` (12 elements 0–11). "
                    "**Reshape** it to (3, 4) and print the shape."
                ),
                "starter_code": "import numpy as np\n# Create arange(12), reshape to (3,4), print shape\n",
                "check_type": "exact",
                "expected_output": "(3, 4)",
                "expected_description": "output: (3, 4)",
                "hints": [
                    "`np.arange(12)` → 1D array.",
                    "`arr = np.arange(12).reshape(3, 4)\nprint(arr.shape)`",
                ],
                "solution": "import numpy as np\narr = np.arange(12).reshape(3, 4)\nprint(arr.shape)",
                "topic": "numpy reshape, shape attribute",
            },
            {
                "id": "m7_e6",
                "title": "Iris Dataset — Feature Means",
                "question": (
                    "Load the Iris dataset and print the **mean of each feature** "
                    "(4 values: sepal length, sepal width, petal length, petal width).\n\n"
                    "Use `from sklearn.datasets import load_iris`."
                ),
                "starter_code": "import numpy as np\nfrom sklearn.datasets import load_iris\n# Load iris, compute mean per feature\n",
                "check_type": "contains",
                "expected_output": "5.84",
                "expected_description": "output contains mean sepal length ≈ 5.84",
                "hints": [
                    "`X, y = load_iris(return_X_y=True)`",
                    "`print(np.mean(X, axis=0))`  # axis=0 = mean across rows (per column)",
                ],
                "solution": (
                    "import numpy as np\nfrom sklearn.datasets import load_iris\n"
                    "X, y = load_iris(return_X_y=True)\nprint(np.mean(X, axis=0))"
                ),
                "topic": "numpy axis argument, real datasets",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m8",
        "title": "Module 8: Pandas DataFrames",
        "icon": "🗃️",
        "summary": (
            "Pandas is the go-to tool for tabular biological data — sample sheets, "
            "clinical records, gene expression matrices. "
            "A DataFrame is like an intelligent Excel table you can manipulate with code."
        ),
        "exercises": [
            {
                "id": "m8_e1",
                "title": "Create a Series",
                "question": (
                    "Create a pandas **Series** from `['BRCA1', 'TP53', 'EGFR', 'KRAS']` "
                    "and print it."
                ),
                "starter_code": "import pandas as pd\n# Create Series and print\n",
                "check_type": "contains",
                "expected_output": "BRCA1",
                "expected_description": "output contains gene names BRCA1, TP53, EGFR, KRAS",
                "hints": [
                    "`pd.Series([...])`",
                    "genes = pd.Series(['BRCA1', 'TP53', 'EGFR', 'KRAS'])\nprint(genes)",
                ],
                "solution": "import pandas as pd\ngenes = pd.Series(['BRCA1', 'TP53', 'EGFR', 'KRAS'])\nprint(genes)",
                "topic": "pandas Series",
            },
            {
                "id": "m8_e2",
                "title": "Create a DataFrame",
                "question": (
                    "Create a DataFrame with two columns: `Gene` and `Expression`.\n\n"
                    "| Gene | Expression |\n|---|---|\n| BRCA1 | 120 |\n| TP53 | 340 |\n| EGFR | 85 |\n| KRAS | 210 |\n\n"
                    "Print the DataFrame."
                ),
                "starter_code": "import pandas as pd\n# Create DataFrame\n",
                "check_type": "contains",
                "expected_output": "BRCA1",
                "expected_description": "DataFrame with Gene and Expression columns",
                "hints": [
                    "Use a dict: `{'Gene': [...], 'Expression': [...]}`",
                    "df = pd.DataFrame({'Gene': ['BRCA1','TP53','EGFR','KRAS'], 'Expression': [120,340,85,210]})\nprint(df)",
                ],
                "solution": (
                    "import pandas as pd\n"
                    "df = pd.DataFrame({'Gene': ['BRCA1','TP53','EGFR','KRAS'], 'Expression': [120,340,85,210]})\n"
                    "print(df)"
                ),
                "topic": "pandas DataFrame creation",
            },
            {
                "id": "m8_e3",
                "title": "Filter Rows",
                "question": (
                    "Using the DataFrame below, print only rows where **Expression > 150**.\n\n"
                    "```python\ndf = pd.DataFrame({'Gene':['BRCA1','TP53','EGFR','KRAS'], 'Expression':[120,340,85,210]})\n```"
                ),
                "starter_code": "import pandas as pd\ndf = pd.DataFrame({'Gene':['BRCA1','TP53','EGFR','KRAS'], 'Expression':[120,340,85,210]})\n# Filter rows where Expression > 150\n",
                "check_type": "contains",
                "expected_output": "TP53",
                "expected_description": "output contains TP53 (340) and KRAS (210)",
                "hints": [
                    "Boolean indexing: `df[df['Expression'] > 150]`",
                    "`print(df[df['Expression'] > 150])`",
                ],
                "solution": (
                    "import pandas as pd\n"
                    "df = pd.DataFrame({'Gene':['BRCA1','TP53','EGFR','KRAS'], 'Expression':[120,340,85,210]})\n"
                    "print(df[df['Expression'] > 150])"
                ),
                "topic": "pandas filtering, boolean indexing",
            },
            {
                "id": "m8_e4",
                "title": "Sort & Describe",
                "question": (
                    "Using the same gene DataFrame, print:\n"
                    "1. The DataFrame **sorted by Expression** in descending order\n"
                    "2. The **describe()** summary statistics"
                ),
                "starter_code": "import pandas as pd\ndf = pd.DataFrame({'Gene':['BRCA1','TP53','EGFR','KRAS'], 'Expression':[120,340,85,210]})\n# Sort and describe\n",
                "check_type": "contains",
                "expected_output": "TP53",
                "expected_description": "sorted output with TP53 first, plus describe() stats",
                "hints": [
                    "`df.sort_values('Expression', ascending=False)`",
                    "print(df.sort_values('Expression', ascending=False))\nprint(df.describe())",
                ],
                "solution": (
                    "import pandas as pd\n"
                    "df = pd.DataFrame({'Gene':['BRCA1','TP53','EGFR','KRAS'], 'Expression':[120,340,85,210]})\n"
                    "print(df.sort_values('Expression', ascending=False))\nprint(df.describe())"
                ),
                "topic": "pandas sort_values, describe()",
            },
            {
                "id": "m8_e5",
                "title": "GroupBy",
                "question": (
                    "Using the DataFrame below with samples from two tissues, "
                    "print the **mean expression per tissue**.\n\n"
                    "```python\ndf = pd.DataFrame({\n"
                    "    'Gene': ['BRCA1','TP53','EGFR','KRAS','MYC','RB1'],\n"
                    "    'Tissue': ['Lung','Liver','Lung','Liver','Lung','Liver'],\n"
                    "    'Expression': [120,340,85,210,450,90]\n})\n```"
                ),
                "starter_code": (
                    "import pandas as pd\n"
                    "df = pd.DataFrame({\n"
                    "    'Gene': ['BRCA1','TP53','EGFR','KRAS','MYC','RB1'],\n"
                    "    'Tissue': ['Lung','Liver','Lung','Liver','Lung','Liver'],\n"
                    "    'Expression': [120,340,85,210,450,90]\n})\n# Group by Tissue, compute mean\n"
                ),
                "check_type": "contains",
                "expected_output": "Lung",
                "expected_description": "Lung mean ≈ 218.3, Liver mean = 213.3",
                "hints": [
                    "`df.groupby('Tissue')['Expression'].mean()`",
                    "print(df.groupby('Tissue')['Expression'].mean())",
                ],
                "solution": (
                    "import pandas as pd\n"
                    "df = pd.DataFrame({\n"
                    "    'Gene': ['BRCA1','TP53','EGFR','KRAS','MYC','RB1'],\n"
                    "    'Tissue': ['Lung','Liver','Lung','Liver','Lung','Liver'],\n"
                    "    'Expression': [120,340,85,210,450,90]\n})\n"
                    "print(df.groupby('Tissue')['Expression'].mean())"
                ),
                "topic": "pandas groupby, aggregation",
            },
            {
                "id": "m8_e6",
                "title": "Add Calculated Column",
                "question": (
                    "Add a column `'High_Expression'` (True/False) to the gene DataFrame: "
                    "True if Expression > 150. Print the updated DataFrame."
                ),
                "starter_code": "import pandas as pd\ndf = pd.DataFrame({'Gene':['BRCA1','TP53','EGFR','KRAS'], 'Expression':[120,340,85,210]})\n# Add High_Expression column\n",
                "check_type": "contains",
                "expected_output": "True",
                "expected_description": "DataFrame with High_Expression column (True for TP53 and KRAS)",
                "hints": [
                    "Assign a boolean condition as a new column.",
                    "df['High_Expression'] = df['Expression'] > 150\nprint(df)",
                ],
                "solution": (
                    "import pandas as pd\n"
                    "df = pd.DataFrame({'Gene':['BRCA1','TP53','EGFR','KRAS'], 'Expression':[120,340,85,210]})\n"
                    "df['High_Expression'] = df['Expression'] > 150\nprint(df)"
                ),
                "topic": "pandas computed columns",
            },
            {
                "id": "m8_e7",
                "title": "Reading CSV Data",
                "question": (
                    "In practice, DataFrames are loaded from CSV files with `pd.read_csv()`. "
                    "We simulate a CSV using `io.StringIO`.\n\n"
                    "Load the CSV data, then:\n"
                    "1. Print the DataFrame shape\n"
                    "2. Print all rows where Expression > 200"
                ),
                "starter_code": (
                    "import pandas as pd\n"
                    "import io\n\n"
                    "csv_data = \"\"\"Gene,Expression,Chromosome\n"
                    "BRCA1,120,17\n"
                    "TP53,340,17\n"
                    "EGFR,85,7\n"
                    "KRAS,210,12\"\"\"\n\n"
                    "# df = pd.read_csv(io.StringIO(csv_data))\n"
                    "# Print shape and filtered rows\n"
                ),
                "check_type": "contains",
                "expected_output": "(4, 3)",
                "expected_description": "shape (4, 3) printed; TP53 and KRAS rows shown",
                "hints": [
                    "`df = pd.read_csv(io.StringIO(csv_data))`",
                    "`print(df[df['Expression'] > 200])`",
                ],
                "solution": (
                    "import pandas as pd\n"
                    "import io\n\n"
                    "csv_data = \"\"\"Gene,Expression,Chromosome\n"
                    "BRCA1,120,17\n"
                    "TP53,340,17\n"
                    "EGFR,85,7\n"
                    "KRAS,210,12\"\"\"\n\n"
                    "df = pd.read_csv(io.StringIO(csv_data))\n"
                    "print(df.shape)\n"
                    "print(df[df['Expression'] > 200])"
                ),
                "topic": "pd.read_csv, StringIO, loading DataFrames",
            },
            {
                "id": "m8_e8",
                "title": "Merging DataFrames",
                "question": (
                    "In genomics you often join two tables — e.g. expression data with gene annotations.\n\n"
                    "Use `pd.merge(expression, annotation, on='Gene')` to join the DataFrames below, "
                    "then print genes that are on **chromosome 17** AND have **Expression > 100**."
                ),
                "starter_code": (
                    "import pandas as pd\n\n"
                    "expression = pd.DataFrame({\n"
                    "    'Gene':       ['BRCA1', 'TP53', 'EGFR', 'KRAS', 'MYC'],\n"
                    "    'Expression': [520, 340, 85, 210, 180],\n"
                    "})\n"
                    "annotation = pd.DataFrame({\n"
                    "    'Gene':       ['BRCA1', 'TP53', 'EGFR', 'KRAS', 'PTEN'],\n"
                    "    'Chromosome': [17, 17, 7, 12, 10],\n"
                    "})\n"
                    "# Merge, then filter for Chr 17 AND Expression > 100\n"
                ),
                "check_type": "contains",
                "expected_output": "BRCA1",
                "expected_description": "merged result showing BRCA1 and TP53 (chr17, high expression)",
                "hints": [
                    "`merged = pd.merge(expression, annotation, on='Gene')`",
                    "`merged[(merged['Chromosome'] == 17) & (merged['Expression'] > 100)]`",
                ],
                "solution": (
                    "import pandas as pd\n\n"
                    "expression = pd.DataFrame({\n"
                    "    'Gene':       ['BRCA1', 'TP53', 'EGFR', 'KRAS', 'MYC'],\n"
                    "    'Expression': [520, 340, 85, 210, 180],\n"
                    "})\n"
                    "annotation = pd.DataFrame({\n"
                    "    'Gene':       ['BRCA1', 'TP53', 'EGFR', 'KRAS', 'PTEN'],\n"
                    "    'Chromosome': [17, 17, 7, 12, 10],\n"
                    "})\n"
                    "merged = pd.merge(expression, annotation, on='Gene')\n"
                    "result = merged[(merged['Chromosome'] == 17) & (merged['Expression'] > 100)]\n"
                    "print(result)"
                ),
                "topic": "pd.merge, DataFrame join, genomics annotation",
            },
            {
                "id": "m8_e9",
                "title": "Handling Missing Data",
                "question": (
                    "Real datasets always have missing values (`NaN`). pandas provides tools to detect and clean them.\n\n"
                    "Given the gene expression DataFrame below:\n"
                    "1. Print how many NaN values are in each column (`df.isna().sum()`)\n"
                    "2. Drop all rows with any NaN using `dropna()`\n"
                    "3. Print the shape of the clean DataFrame\n\n"
                    "Expected final shape: `(2, 3)`"
                ),
                "starter_code": (
                    "import pandas as pd\n"
                    "import numpy as np\n\n"
                    "df = pd.DataFrame({\n"
                    "    'Gene':       ['BRCA1', 'TP53', 'EGFR', 'KRAS', 'MYC'],\n"
                    "    'Expression': [120, np.nan, 85, 210, np.nan],\n"
                    "    'Chromosome': [17, 17, np.nan, 12, 8],\n"
                    "})\n"
                    "# 1. Count NaN per column\n"
                    "# 2. Drop rows with NaN\n"
                    "# 3. Print shape\n"
                ),
                "check_type": "contains",
                "expected_output": "(2, 3)",
                "expected_description": "clean DataFrame shape is (2, 3)",
                "hints": [
                    "`df.isna().sum()` counts NaN per column.",
                    "`clean = df.dropna()`",
                ],
                "solution": (
                    "import pandas as pd\n"
                    "import numpy as np\n\n"
                    "df = pd.DataFrame({\n"
                    "    'Gene':       ['BRCA1', 'TP53', 'EGFR', 'KRAS', 'MYC'],\n"
                    "    'Expression': [120, np.nan, 85, 210, np.nan],\n"
                    "    'Chromosome': [17, 17, np.nan, 12, 8],\n"
                    "})\n"
                    "print(df.isna().sum())\n"
                    "clean = df.dropna()\n"
                    "print(clean.shape)"
                ),
                "topic": "NaN, dropna, isna, missing data, data cleaning",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────────────
    {
        "id": "m9",
        "title": "Module 9: Data Analysis & GWAS Concepts",
        "icon": "🧪",
        "summary": (
            "Genome-Wide Association Studies (GWAS) link genetic variants (SNPs) to traits. "
            "Here we combine everything — pandas, numpy, and conditionals — to explore "
            "real-world genomic data concepts like lactose intolerance associations."
        ),
        "exercises": [
            {
                "id": "m9_e1",
                "title": "Lactose Intolerance Threshold",
                "question": (
                    "Hydrogen breath test levels > 20 ppm indicate lactose intolerance. "
                    "Given the test results below, print how many individuals are **lactose intolerant**.\n\n"
                    "```python\nhydrogen_levels = [5, 35, 12, 45, 8, 22, 3, 60, 18, 41]\n```"
                ),
                "starter_code": "hydrogen_levels = [5, 35, 12, 45, 8, 22, 3, 60, 18, 41]\n# Count intolerant individuals (> 20 ppm)\n",
                "check_type": "exact",
                "expected_output": "5",
                "expected_description": "5 individuals have levels > 20",
                "hints": [
                    "Use a for loop or list comprehension to count values > 20.",
                    "count = sum(1 for x in hydrogen_levels if x > 20)\nprint(count)",
                ],
                "solution": "hydrogen_levels = [5, 35, 12, 45, 8, 22, 3, 60, 18, 41]\ncount = sum(1 for x in hydrogen_levels if x > 20)\nprint(count)",
                "topic": "list comprehension, conditionals, GWAS phenotype",
            },
            {
                "id": "m9_e2",
                "title": "Proportion by Continent",
                "question": (
                    "Using the dictionary below (continent → list of hydrogen levels), "
                    "print the **proportion of lactose-intolerant individuals per continent** "
                    "(format: `Continent: X.XX`).\n\n"
                    "```python\ndata = {\n"
                    "    'Africa': [45, 50, 38, 42, 8],\n"
                    "    'Europe': [5, 8, 12, 3, 6],\n"
                    "    'Asia': [30, 35, 45, 28, 4]\n"
                    "}\n```"
                ),
                "starter_code": (
                    "data = {\n"
                    "    'Africa': [45, 50, 38, 42, 8],\n"
                    "    'Europe': [5, 8, 12, 3, 6],\n"
                    "    'Asia': [30, 35, 45, 28, 4]\n"
                    "}\n# Print proportion per continent\n"
                ),
                "check_type": "contains",
                "expected_output": "Africa",
                "expected_description": "Africa: 0.80, Europe: 0.00, Asia: 0.80",
                "hints": [
                    "Iterate over `data.items()`.",
                    "for continent, levels in data.items():\n    prop = sum(1 for x in levels if x > 20) / len(levels)\n    print(f'{continent}: {prop:.2f}')",
                ],
                "solution": (
                    "data = {\n    'Africa': [45, 50, 38, 42, 8],\n    'Europe': [5, 8, 12, 3, 6],\n    'Asia': [30, 35, 45, 28, 4]\n}\n"
                    "for continent, levels in data.items():\n    prop = sum(1 for x in levels if x > 20) / len(levels)\n    print(f'{continent}: {prop:.2f}')"
                ),
                "topic": "dictionaries, loops, f-strings, GWAS phenotype",
            },
            {
                "id": "m9_e3",
                "title": "SNP Allele Frequencies",
                "question": (
                    "A SNP has two alleles: **T** (ancestral) and **C** (derived, linked to lactase persistence). "
                    "Given a list of genotypes, count **T** and **C** allele frequencies and print them.\n\n"
                    "```python\n# Each entry is two alleles per individual\ngenotypes = ['TT','TC','CC','TC','TT','CC','TC','TT','TC','CC']\n```"
                ),
                "starter_code": (
                    "genotypes = ['TT','TC','CC','TC','TT','CC','TC','TT','TC','CC']\n"
                    "# Count T and C alleles, print frequencies\n"
                ),
                "check_type": "contains",
                "expected_output": "T:",
                "expected_description": "print T: 0.45, C: 0.55 (or similar format)",
                "hints": [
                    "Count all T's and C's across all genotypes.",
                    "all_alleles = ''.join(genotypes)\nt_freq = all_alleles.count('T') / len(all_alleles)\nc_freq = all_alleles.count('C') / len(all_alleles)\nprint(f'T: {t_freq:.2f}, C: {c_freq:.2f}')",
                ],
                "solution": (
                    "genotypes = ['TT','TC','CC','TC','TT','CC','TC','TT','TC','CC']\n"
                    "all_alleles = ''.join(genotypes)\n"
                    "t_freq = all_alleles.count('T') / len(all_alleles)\n"
                    "c_freq = all_alleles.count('C') / len(all_alleles)\n"
                    "print(f'T: {t_freq:.2f}, C: {c_freq:.2f}')"
                ),
                "topic": "strings, loops, allele frequency, GWAS",
            },
            {
                "id": "m9_e4",
                "title": "Pandas GWAS Summary",
                "question": (
                    "Create a DataFrame summarising a mini GWAS result. "
                    "Print rows where **p_value < 0.05** (significant associations).\n\n"
                    "```python\nresults = pd.DataFrame({\n"
                    "    'SNP': ['rs1234','rs5678','rs9101','rs1121','rs3141'],\n"
                    "    'chromosome': [1, 2, 2, 5, 13],\n"
                    "    'p_value': [0.001, 0.32, 0.045, 0.87, 0.003]\n})\n```"
                ),
                "starter_code": (
                    "import pandas as pd\n"
                    "results = pd.DataFrame({\n"
                    "    'SNP': ['rs1234','rs5678','rs9101','rs1121','rs3141'],\n"
                    "    'chromosome': [1, 2, 2, 5, 13],\n"
                    "    'p_value': [0.001, 0.32, 0.045, 0.87, 0.003]\n})\n"
                    "# Print significant SNPs\n"
                ),
                "check_type": "contains",
                "expected_output": "rs1234",
                "expected_description": "significant SNPs: rs1234, rs9101, rs3141",
                "hints": [
                    "Filter with `results[results['p_value'] < 0.05]`",
                    "print(results[results['p_value'] < 0.05])",
                ],
                "solution": (
                    "import pandas as pd\n"
                    "results = pd.DataFrame({\n"
                    "    'SNP': ['rs1234','rs5678','rs9101','rs1121','rs3141'],\n"
                    "    'chromosome': [1, 2, 2, 5, 13],\n"
                    "    'p_value': [0.001, 0.32, 0.045, 0.87, 0.003]\n})\n"
                    "print(results[results['p_value'] < 0.05])"
                ),
                "topic": "pandas filtering, GWAS results",
            },
            {
                "id": "m9_e5",
                "title": "Manhattan Plot Data Prep",
                "question": (
                    "Convert p-values to **-log10(p)** (Manhattan plot y-axis) for the GWAS results. "
                    "Add a column `neg_log10_p` and print the top 3 most significant SNPs.\n\n"
                    "```python\nimport numpy as np, pandas as pd\nresults = pd.DataFrame({\n"
                    "    'SNP': ['rs1234','rs5678','rs9101','rs1121','rs3141'],\n"
                    "    'p_value': [0.001, 0.32, 0.045, 0.87, 0.003]\n})\n```"
                ),
                "starter_code": (
                    "import numpy as np\nimport pandas as pd\n"
                    "results = pd.DataFrame({\n"
                    "    'SNP': ['rs1234','rs5678','rs9101','rs1121','rs3141'],\n"
                    "    'p_value': [0.001, 0.32, 0.045, 0.87, 0.003]\n})\n"
                    "# Add neg_log10_p and print top 3\n"
                ),
                "check_type": "contains",
                "expected_output": "rs1234",
                "expected_description": "top 3 sorted by neg_log10_p descending, rs1234 first",
                "hints": [
                    "`-np.log10(results['p_value'])`",
                    "results['neg_log10_p'] = -np.log10(results['p_value'])\nprint(results.sort_values('neg_log10_p', ascending=False).head(3))",
                ],
                "solution": (
                    "import numpy as np\nimport pandas as pd\n"
                    "results = pd.DataFrame({\n"
                    "    'SNP': ['rs1234','rs5678','rs9101','rs1121','rs3141'],\n"
                    "    'p_value': [0.001, 0.32, 0.045, 0.87, 0.003]\n})\n"
                    "results['neg_log10_p'] = -np.log10(results['p_value'])\n"
                    "print(results.sort_values('neg_log10_p', ascending=False).head(3))"
                ),
                "topic": "numpy log, pandas, manhattan plot, GWAS",
            },
            {
                "id": "m9_e6",
                "title": "Chi-Square Test for Association",
                "question": (
                    "A **chi-square test** checks whether genotype and phenotype are statistically associated — "
                    "this is the core test in GWAS.\n\n"
                    "For rs4988235, you observed:\n\n"
                    "| | Tolerant | Intolerant |\n"
                    "|---|---|---|\n"
                    "| CC (persistent allele) | 40 | 5 |\n"
                    "| TT (ancestral) | 12 | 43 |\n\n"
                    "Use `scipy.stats.chi2_contingency()` on this 2×2 table.\n"
                    "Print the chi-square statistic and p-value rounded to 4 decimal places."
                ),
                "starter_code": (
                    "from scipy import stats\n\n"
                    "# Rows: [CC, TT]  Columns: [Tolerant, Intolerant]\n"
                    "observed = [[40, 5],\n"
                    "            [12, 43]]\n"
                    "# chi2, p, dof, expected = stats.chi2_contingency(observed)\n"
                ),
                "check_type": "contains",
                "expected_output": "Chi2:",
                "expected_description": "chi-square statistic (>30) and p-value (<0.0001) printed",
                "hints": [
                    "`chi2, p, dof, expected = stats.chi2_contingency(observed)`",
                    "print(f'Chi2: {chi2:.4f}  p: {p:.4f}')",
                ],
                "solution": (
                    "from scipy import stats\n\n"
                    "observed = [[40, 5],\n"
                    "            [12, 43]]\n"
                    "chi2, p, dof, expected = stats.chi2_contingency(observed)\n"
                    "print(f'Chi2: {chi2:.4f}  p: {p:.4f}')"
                ),
                "topic": "scipy.stats, chi-square test, GWAS statistics",
            },
            {
                "id": "m9_e7",
                "title": "Hardy-Weinberg Equilibrium",
                "question": (
                    "**Hardy-Weinberg Equilibrium (HWE)** predicts genotype frequencies from allele frequencies. "
                    "Deviations from HWE flag genotyping errors — a key GWAS quality control check.\n\n"
                    "For alleles A (freq = p) and a (freq = q = 1−p):\n"
                    "- Expected AA = p² × n\n"
                    "- Expected Aa = 2pq × n\n"
                    "- Expected aa = q² × n\n\n"
                    "Observed: AA=320, Aa=480, aa=200 (n=1000).\n"
                    "Calculate p and q, then print the three **expected** counts (1 decimal place)."
                ),
                "starter_code": (
                    "AA, Aa, aa = 320, 480, 200\n"
                    "n = AA + Aa + aa\n"
                    "# p = frequency of A allele = (2*AA + Aa) / (2*n)\n"
                    "# q = 1 - p\n"
                    "# Print expected AA, Aa, aa counts\n"
                ),
                "check_type": "contains",
                "expected_output": "313.6",
                "expected_description": "expected AA=313.6, Aa=492.8, aa=193.6 (p=0.56, q=0.44)",
                "hints": [
                    "p = (2*AA + Aa) / (2*n)  # count A alleles / total alleles",
                    "print(round(p**2 * n, 1))\nprint(round(2*p*q * n, 1))\nprint(round(q**2 * n, 1))",
                ],
                "solution": (
                    "AA, Aa, aa = 320, 480, 200\n"
                    "n = AA + Aa + aa\n"
                    "p = (2*AA + Aa) / (2*n)\n"
                    "q = 1 - p\n"
                    "print(round(p**2 * n, 1))\n"
                    "print(round(2*p*q * n, 1))\n"
                    "print(round(q**2 * n, 1))"
                ),
                "topic": "Hardy-Weinberg equilibrium, allele frequencies, GWAS QC",
            },
        ],
    },
]
