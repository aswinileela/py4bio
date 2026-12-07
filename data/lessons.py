"""
Lesson content for each module.
Each lesson has sections with:
  - heading : section title
  - content : markdown explanation
  - examples: list of {title, code, note} — runnable in the app
"""

LESSONS = {
    # ══════════════════════════════════════════════════════════════════════
    "m1": {
        "intro": (
            "Welcome to **Python for Biologists**.\n\n"
            "Python is the dominant programming language in modern biology. "
            "It is used to analyse genome sequences, build drug-discovery pipelines, "
            "process millions of sequencing reads, run machine learning on patient data, "
            "and create the publication-quality figures you see in Nature and Science.\n\n"
            "This module covers the absolute basics: running your first statement, "
            "storing values in variables, and writing readable code with comments. "
            "By the end you will have written real Python that processes biological text."
        ),
        "sections": [
            {
                "heading": "1. Why Python for Biologists?",
                "content": (
                    "Modern biology generates **enormous** amounts of data:\n\n"
                    "- A single human genome has **3 billion base pairs** — you cannot inspect it manually\n"
                    "- An RNA-seq experiment produces millions of short reads that must be aligned and counted\n"
                    "- A clinical trial might track thousands of patients across hundreds of variables\n\n"
                    "Python lets you automate all of this. A few lines of code can:\n"
                    "- Read a FASTA file and count every nucleotide in milliseconds\n"
                    "- Find all EcoRI restriction sites across a bacterial genome\n"
                    "- Filter a table of 50,000 SNPs to show only those on chromosome 17\n"
                    "- Train a classifier to distinguish tumour from normal tissue\n\n"
                    "**Why Python specifically?**\n"
                    "- Easy to read — code looks almost like English\n"
                    "- Free and open-source\n"
                    "- Huge biology ecosystem: Biopython, pandas, scikit-learn, PyMOL\n"
                    "- Used by EMBL-EBI, NCBI, the Broad Institute, and most bioinformatics pipelines"
                ),
                "examples": [],
            },
            {
                "heading": "2. Your First Statement — `print()`",
                "content": (
                    "The **`print()`** function displays output on the screen. "
                    "It is the simplest way to see what your program is doing.\n\n"
                    "```python\nprint(\"Hello, World!\")\n```\n\n"
                    "Breaking this down:\n"
                    "- `print` — the **function name** (tells Python *what to do*)\n"
                    "- `()` — parentheses are always required; they hold the inputs\n"
                    "- `\"Hello, World!\"` — a **string** (text wrapped in quotes)\n\n"
                    "You can print **multiple items** by separating them with commas — "
                    "Python automatically adds a space between them.\n\n"
                    "**f-strings** (formatted strings) let you embed variable values directly into text:\n"
                    "```python\ngene = \"BRCA1\"\nlength = 1863\nprint(f\"Gene {gene} has {length} amino acids\")\n```\n"
                    "The `f` before the quote makes it an f-string. "
                    "Anything inside `{}` is evaluated as Python code and inserted into the text."
                ),
                "examples": [
                    {
                        "title": "Basic print",
                        "code": 'print("Hello, World!")',
                        "note": "Try changing the text and clicking Run again.",
                    },
                    {
                        "title": "Print multiple items",
                        "code": 'print("Organism:", "Homo sapiens")\nprint("Chromosome:", 17)\nprint("Gene:", "BRCA1")',
                        "note": "Commas separate items — Python adds a space between each one.",
                    },
                    {
                        "title": "f-strings — embedding variables",
                        "code": (
                            'gene = "BRCA1"\n'
                            'chromosome = 17\n'
                            'length_bp = 81189\n'
                            'print(f"Gene {gene} is on chromosome {chromosome}")\n'
                            'print(f"It spans {length_bp:,} base pairs")'
                        ),
                        "note": "The `:,` inside `{}` adds thousands separators. f-strings are the modern way to format output.",
                    },
                    {
                        "title": "Printing a DNA sequence",
                        "code": (
                            'sequence = "ATGCGATCGATCGATCG"\n'
                            'print(f"Sequence: {sequence}")\n'
                            'print(f"Length: {len(sequence)} bp")'
                        ),
                        "note": "`len()` counts characters — for a DNA string, that is the number of base pairs.",
                    },
                ],
            },
            {
                "heading": "3. Variables — Storing Values",
                "content": (
                    "A **variable** is a named label that points to a stored value. "
                    "You create one with the `=` assignment operator:\n\n"
                    "```python\nvariable_name = value\n```\n\n"
                    "**Rules for variable names:**\n"
                    "- Start with a letter or underscore: `my_gene`, `_count`\n"
                    "- Can contain letters, numbers, underscores — but no spaces or hyphens\n"
                    "- **Case-sensitive** — `gc_content`, `GC_Content`, and `GC_CONTENT` are three different variables\n"
                    "- Cannot be a Python keyword (`if`, `for`, `while`, `print`, etc.)\n\n"
                    "**Best practice:** use short, descriptive lowercase names with underscores: "
                    "`gene_name`, `sequence_length`, `gc_percent`.\n\n"
                    "You can update a variable at any time — the old value is replaced."
                ),
                "examples": [
                    {
                        "title": "Storing biological data in variables",
                        "code": (
                            'organism = "Homo sapiens"\n'
                            'gene_name = "TP53"\n'
                            'sequence = "ATGGAGGAGCCGCAGTCAGATCCTAGCG"\n\n'
                            'print(f"Organism:  {organism}")\n'
                            'print(f"Gene:      {gene_name}")\n'
                            'print(f"Sequence:  {sequence}")\n'
                            'print(f"Length:    {len(sequence)} bp")'
                        ),
                        "note": "Change the values and re-run — the print statements update automatically.",
                    },
                    {
                        "title": "Updating variables",
                        "code": (
                            'count = 0\n'
                            'print(f"Initial count: {count}")\n'
                            'count = count + 1\n'
                            'print(f"After +1: {count}")\n'
                            'count += 5   # shorthand for count = count + 5\n'
                            'print(f"After +=5: {count}")'
                        ),
                        "note": "`+=` is shorthand — you will use it constantly inside loops.",
                    },
                ],
            },
            {
                "heading": "4. Comments — Notes for Humans",
                "content": (
                    "A **comment** starts with `#`. Python ignores everything after `#` on that line.\n\n"
                    "Comments are essential for good scientific code:\n"
                    "- They explain **why** you made a decision (not just what the code does)\n"
                    "- Future-you (six months later) will thank present-you\n"
                    "- Other researchers can understand and reproduce your pipeline\n\n"
                    "```python\n# Threshold from the 2021 Nature paper (doi:10.1038/...)\ngc_threshold = 0.60  # sequences above this are flagged\n```\n\n"
                    "You can also **disable** a line temporarily by commenting it out — useful when debugging."
                ),
                "examples": [
                    {
                        "title": "Commenting your analysis",
                        "code": (
                            "# BRCA1 gene analysis\n"
                            "# Data source: NCBI RefSeq NM_007294.4\n\n"
                            "gene_name = \"BRCA1\"    # tumour suppressor gene\n"
                            "exon_count = 23          # number of coding exons\n"
                            "protein_length = 1863    # amino acids\n\n"
                            "print(f\"{gene_name}: {exon_count} exons, {protein_length} aa\")"
                        ),
                        "note": "Good comments explain context and why, not just what the code does.",
                    },
                ],
            },
            {
                "heading": "5. Indentation — Python's Structure",
                "content": (
                    "Unlike most languages, Python uses **indentation (whitespace)** to define code blocks. "
                    "This is not optional — it is part of the language syntax.\n\n"
                    "The standard is **4 spaces** per level. "
                    "Mixing tabs and spaces causes errors.\n\n"
                    "```python\nif 5 > 2:\n    print(\"Five is greater\")    # 4 spaces\n    print(\"Still inside if\")    # same level\nprint(\"Outside the if\")         # no indent = outside the block\n```\n\n"
                    "Think of indentation like a protocol's numbered sub-steps — "
                    "it shows what belongs inside what."
                ),
                "examples": [
                    {
                        "title": "Correct indentation",
                        "code": (
                            'sequence = "ATGCGATCGAATTC"\n\n'
                            'if len(sequence) > 10:\n'
                            '    print("Long sequence detected")\n'
                            '    print(f"Length: {len(sequence)} bp")\n\n'
                            'print("Analysis complete")'
                        ),
                        "note": "The two indented lines only run when the condition is True.",
                    },
                    {
                        "title": "Missing indent = IndentationError (try it!)",
                        "code": 'if 5 > 2:\nprint("This causes an IndentationError")',
                        "note": "Fix it by adding 4 spaces before `print`. Python will refuse to run un-indented blocks.",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**Official Documentation**\n\n"
                    "- [Python 3 Tutorial](https://docs.python.org/3/tutorial/) — authoritative starting point; work through Chapters 1–4\n"
                    "- [Python built-in functions](https://docs.python.org/3/library/functions.html) — `print()`, `len()`, `type()`, `range()` reference\n\n"
                    "**Free Courses**\n\n"
                    "- [Software Carpentry — Programming with Python](https://swcarpentry.github.io/python-novice-inflammation/) — "
                    "free, biology-focused lesson series used at universities worldwide\n"
                    "- [Rosalind bioinformatics challenges](https://rosalind.info/problems/list-view/) — "
                    "solve real bioinformatics problems in Python starting from the basics\n\n"
                    "**Books**\n\n"
                    "- *Python for Biologists* by Dr Martin Jones — free chapters at "
                    "[pythonforbiologists.com](https://pythonforbiologists.com)\n"
                    "- *Bioinformatics Data Skills* by Vince Buffalo (O'Reilly, 2015) — Chapter 3 covers Python for biology\n\n"
                    "**Key Paper**\n\n"
                    "- Cock PJA *et al.* (2009) Biopython: freely available Python tools for computational molecular biology. "
                    "*Bioinformatics* 25(11):1422–3. "
                    "[doi:10.1093/bioinformatics/btp163](https://doi.org/10.1093/bioinformatics/btp163)"
                ),
                "examples": [],
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════════════
    "m2": {
        "intro": (
            "DNA, RNA and protein sequences are all **strings** — ordered collections of characters. "
            "Virtually everything in bioinformatics involves reading, searching, slicing and modifying strings.\n\n"
            "When you load a FASTA file, each sequence is a string. "
            "Finding a restriction enzyme recognition site is a string search. "
            "Translating DNA to protein means slicing the string into triplets (codons).\n\n"
            "Python's string tools are powerful, concise, and fast — perfect for sequence analysis."
        ),
        "sections": [
            {
                "heading": "1. What is a String?",
                "content": (
                    "A **string** (`str`) is a sequence of characters. "
                    "Create one by wrapping text in single `'` or double `\"` quotes — both work identically.\n\n"
                    "```python\ndna     = \"ATGCGTA\"    # double quotes\nrna     = 'AUGCGUA'    # single quotes\nprotein = \"MACY*\"     # includes stop codon symbol\n```\n\n"
                    "Strings are **immutable** — you cannot change a character in place. "
                    "Instead you create a new string. This is important to understand when debugging.\n\n"
                    "**String concatenation** joins strings with `+`:\n"
                    "```python\nheader = \">NM_007294\"\nseq    = \"ATGCGTA\"\nfasta  = header + \"\\n\" + seq   # \\n is a newline character\n```"
                ),
                "examples": [
                    {
                        "title": "Creating biological strings",
                        "code": (
                            'dna     = "ATGCGATCGATCG"\n'
                            'rna     = "AUGCGAUCGAUCG"\n'
                            'peptide = "MRSSSRGNT"\n\n'
                            'print("DNA:", dna)\n'
                            'print("RNA:", rna)\n'
                            'print("Peptide:", peptide)\n'
                            'print("Type:", type(dna))'
                        ),
                        "note": "`type()` confirms these are `str` objects.",
                    },
                    {
                        "title": "String concatenation — building a FASTA entry",
                        "code": (
                            'header = ">NM_007294.4 BRCA1"\n'
                            'seq    = "ATGCGATCGATCG"\n'
                            'fasta  = header + "\\n" + seq + "\\n"\n'
                            'print(fasta)'
                        ),
                        "note": "`+` joins strings; `\\n` is a newline — the standard FASTA format uses one.",
                    },
                ],
            },
            {
                "heading": "2. String Length — `len()`",
                "content": (
                    "`len()` returns the **number of characters** in a string.\n\n"
                    "```python\nlen(\"ATGCGTA\")  # returns 7\n```\n\n"
                    "For DNA or RNA: length in **nucleotides (base pairs)**.\n"
                    "For protein: length in **amino acids**.\n\n"
                    "You will use `len()` constantly — for loop bounds, GC content denominators, "
                    "filtering sequences by size, and reporting statistics."
                ),
                "examples": [
                    {
                        "title": "Sequence length across a list",
                        "code": (
                            'sequences = [\n'
                            '    "ATGCGATCGATCG",\n'
                            '    "TTGATCGATCGATCGATCG",\n'
                            '    "GCGCGCGC",\n'
                            ']\n\n'
                            'for seq in sequences:\n'
                            '    print(f"{seq}  ->  {len(seq)} bp")'
                        ),
                        "note": "This pattern — looping over sequences and reporting length — appears in every QC pipeline.",
                    },
                ],
            },
            {
                "heading": "3. Indexing and Slicing",
                "content": (
                    "Access individual characters or sub-sequences using **square brackets `[]`**.\n\n"
                    "**Indexing** — one character:\n"
                    "- Python counts from **0** — the first character is index `0`\n"
                    "- Negative indices count from the end: `seq[-1]` = last character\n\n"
                    "**Slicing** — a range:\n"
                    "```python\nseq[start:end]        # includes start, EXCLUDES end\nseq[start:end:step]   # every 'step' characters\n```\n\n"
                    "| Expression | Meaning | Example (`seq = \"ATGCGTA\"`) |\n"
                    "|---|---|---|\n"
                    "| `seq[0]` | First character | `'A'` |\n"
                    "| `seq[-1]` | Last character | `'A'` |\n"
                    "| `seq[0:3]` | First 3 chars | `'ATG'` |\n"
                    "| `seq[-3:]` | Last 3 chars | `'GTA'` |\n"
                    "| `seq[::3]` | Every 3rd char | first base of each codon |"
                ),
                "examples": [
                    {
                        "title": "Extracting codons by slicing",
                        "code": (
                            'seq = "ATGCATGGCTAA"\n'
                            'print("First codon:  ", seq[0:3])    # ATG (start)\n'
                            'print("Second codon: ", seq[3:6])    # CAT\n'
                            'print("Third codon:  ", seq[6:9])    # GGC\n'
                            'print("Stop codon:   ", seq[9:12])   # TAA\n'
                            'print("Last 3 bases: ", seq[-3:])'
                        ),
                        "note": "Every codon is 3 characters — slicing extracts them cleanly.",
                    },
                    {
                        "title": "Iterating over all codons",
                        "code": (
                            'dna = "ATGCATGGCTAAGTC"\n'
                            'print("All codons:")\n'
                            'for i in range(0, len(dna) - 2, 3):\n'
                            '    codon = dna[i:i+3]\n'
                            '    print(f"  Position {i}: {codon}")'
                        ),
                        "note": "`range(0, len, 3)` steps three bases at a time — the foundation of translation algorithms.",
                    },
                ],
            },
            {
                "heading": "4. Useful String Methods",
                "content": (
                    "Methods are functions attached to a string — call them with a **dot**:\n\n"
                    "```python\nstring.method(arguments)\n```\n\n"
                    "| Method | What it does | Biology example |\n"
                    "|---|---|---|\n"
                    "| `.upper()` | All uppercase | Standardise sequence input |\n"
                    "| `.lower()` | All lowercase | — |\n"
                    "| `.replace(old, new)` | Replace all occurrences | T to U for DNA-to-RNA |\n"
                    "| `.count(sub)` | Count occurrences | Count nucleotides |\n"
                    "| `.find(sub)` | Index of first match (-1 if absent) | Locate restriction site |\n"
                    "| `.startswith(s)` | Does it begin with `s`? | Check for start codon |\n"
                    "| `.endswith(s)` | Does it end with `s`? | Check for stop codon |\n"
                    "| `.strip()` | Remove leading/trailing whitespace | Clean raw file input |\n"
                    "| `.split(sep)` | Split into list | Parse gene annotations |"
                ),
                "examples": [
                    {
                        "title": "DNA to RNA transcription (T to U)",
                        "code": (
                            'dna = "ATGCGATCGATCGAATTC"\n'
                            '# Transcription replaces T with U\n'
                            'mrna = dna.replace("T", "U")\n'
                            'print(f"DNA:  {dna}")\n'
                            'print(f"mRNA: {mrna}")'
                        ),
                        "note": "`.replace()` replaces every T, not just the first one.",
                    },
                    {
                        "title": "Counting nucleotides to calculate GC content",
                        "code": (
                            'seq = "ATGCGATCGATCGGCTA"\n'
                            'a = seq.count("A")\n'
                            't = seq.count("T")\n'
                            'g = seq.count("G")\n'
                            'c = seq.count("C")\n'
                            'gc = (g + c) / len(seq) * 100\n\n'
                            'print(f"A={a}  T={t}  G={g}  C={c}")\n'
                            'print(f"GC content: {gc:.1f}%")\n'
                            'print(f"AT content: {100 - gc:.1f}%")'
                        ),
                        "note": "GC content is a key quality metric — sequences with >70% GC are harder to sequence.",
                    },
                    {
                        "title": "Finding all EcoRI restriction sites",
                        "code": (
                            'genome_fragment = "ACTGATCGAATTCGCGATCGGAATTCATCG"\n'
                            'eco_ri = "GAATTC"   # EcoRI recognition sequence\n\n'
                            '# Find all positions\n'
                            'pos = 0\n'
                            'sites = []\n'
                            'while True:\n'
                            '    idx = genome_fragment.find(eco_ri, pos)\n'
                            '    if idx == -1:\n'
                            '        break\n'
                            '    sites.append(idx)\n'
                            '    pos = idx + 1\n\n'
                            'print(f"EcoRI sites at positions: {sites}")\n'
                            'print(f"Number of cut sites: {len(sites)}")'
                        ),
                        "note": "This is the basis of restriction mapping — used to verify plasmid constructs in the lab.",
                    },
                    {
                        "title": "Cleaning raw sequence input",
                        "code": (
                            '# Sequences from files often have whitespace and mixed case\n'
                            'raw = "  atgcGATCGatcg  "\n'
                            'clean = raw.strip().upper()\n'
                            'print(f"Raw:   \'{raw}\'")\n'
                            'print(f"Clean: \'{clean}\'")'
                        ),
                        "note": "`.strip().upper()` is the first thing you do when reading sequence data from any file.",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**Official Documentation**\n\n"
                    "- [Python string methods](https://docs.python.org/3/library/stdtypes.html#string-methods) — "
                    "complete reference for `.upper()`, `.find()`, `.split()`, `.replace()` and all others\n\n"
                    "**Sequence Databases — strings in practice**\n\n"
                    "- [NCBI FASTA format specification](https://www.ncbi.nlm.nih.gov/genbank/fastaformat/) — "
                    "the standard text format for sequences; every FASTA file is a string\n"
                    "- [UniProt](https://www.uniprot.org) — search any protein and download its sequence as a string\n"
                    "- [Ensembl](https://www.ensembl.org) — download gene sequences by chromosome and coordinates\n\n"
                    "**Tools Built on String Operations**\n\n"
                    "- [EMBOSS Needle / Water](https://www.ebi.ac.uk/Tools/psa/) — global/local pairwise alignment: "
                    "sliding a string window, just like your slicing exercises\n"
                    "- [Biopython Seq class](https://biopython.org/wiki/Seq) — "
                    "biology-aware string with `.complement()`, `.transcribe()`, `.translate()` built in\n\n"
                    "**Key Paper**\n\n"
                    "- Cock PJA *et al.* (2009) Biopython. *Bioinformatics* 25(11):1422–3. "
                    "[doi:10.1093/bioinformatics/btp163](https://doi.org/10.1093/bioinformatics/btp163)"
                ),
                "examples": [],
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════════════
    "m3": {
        "intro": (
            "Numbers are everywhere in biology: GC content percentages, p-values, fold changes, "
            "gene lengths, sequencing depths, and statistical thresholds.\n\n"
            "Python has two main numeric types: **integers** (whole numbers) and **floats** (decimals). "
            "Knowing how they behave — especially the difference between `/` and `//`, "
            "and how to format output cleanly — will save you from subtle bugs in your analyses."
        ),
        "sections": [
            {
                "heading": "1. Numeric Types — int and float",
                "content": (
                    "| Type | Example | When to use |\n"
                    "|---|---|---|\n"
                    "| `int` | `42`, `-7`, `0` | Counts, positions, indices |\n"
                    "| `float` | `3.14`, `0.05`, `1e-8` | Percentages, p-values, ratios |\n\n"
                    "Use `type()` to check what you have:\n"
                    "```python\ntype(42)      # <class 'int'>\ntype(3.14)    # <class 'float'>\n```\n\n"
                    "**Division always returns a float**, even when the result is whole:\n"
                    "```python\n10 / 2    # 5.0  (float)\n10 // 2   # 5    (floor division — integer result)\n```\n\n"
                    "**Scientific notation** works directly in Python:\n"
                    "```python\np_threshold = 5e-8    # 0.00000005 — genome-wide significance\n```"
                ),
                "examples": [
                    {
                        "title": "Numeric types in biology",
                        "code": (
                            "gene_count   = 20000        # int: whole number\n"
                            "gc_fraction  = 0.412        # float: proportion\n"
                            "p_value      = 1.3e-9       # float: scientific notation\n"
                            "read_depth   = 30           # int: coverage depth\n\n"
                            "print(type(gene_count))\n"
                            "print(type(gc_fraction))\n"
                            "print(f'p-value: {p_value}')\n"
                            "print(f'p-value (formatted): {p_value:.2e}')"
                        ),
                        "note": "`.2e` format code shows two decimal places in scientific notation.",
                    },
                    {
                        "title": "Type conversion and rounding",
                        "code": (
                            "print(int(4.9))      # 4  -- truncates, does NOT round\n"
                            "print(int(4.1))      # 4\n"
                            "print(round(4.9))    # 5  -- proper rounding\n"
                            "print(round(3.14159, 2))  # 3.14\n"
                            "print(float(7))      # 7.0\n"
                            "print(str(42))       # '42' -- converts to string"
                        ),
                        "note": "`int()` always truncates (rounds toward zero). Use `round()` for proper rounding.",
                    },
                ],
            },
            {
                "heading": "2. Arithmetic Operators",
                "content": (
                    "| Operator | Meaning | Example | Result |\n"
                    "|---|---|---|---|\n"
                    "| `+` | Add | `5 + 3` | `8` |\n"
                    "| `-` | Subtract | `7 - 3` | `4` |\n"
                    "| `*` | Multiply | `5 * 2` | `10` |\n"
                    "| `/` | Divide (float) | `10 / 4` | `2.5` |\n"
                    "| `//` | Floor divide (int) | `10 // 4` | `2` |\n"
                    "| `%` | Modulus (remainder) | `10 % 3` | `1` |\n"
                    "| `**` | Exponent | `2 ** 10` | `1024` |\n\n"
                    "Python follows standard **order of operations** (BODMAS). "
                    "Use **brackets** to make your intent explicit:\n"
                    "```python\n# Wrong -- divides first, then adds C\ngc = g / len(seq) + c   # BUG!\n\n# Correct -- brackets force addition first\ngc = (g + c) / len(seq)\n```"
                ),
                "examples": [
                    {
                        "title": "GC content — brackets matter!",
                        "code": (
                            'seq = "ATGCGATCGATCGGCTA"\n'
                            'g = seq.count("G")\n'
                            'c = seq.count("C")\n\n'
                            '# Correct\n'
                            'gc_correct = (g + c) / len(seq) * 100\n\n'
                            '# Wrong (missing brackets)\n'
                            'gc_wrong = g + c / len(seq) * 100\n\n'
                            'print(f"Correct GC: {gc_correct:.1f}%")\n'
                            'print(f"Wrong GC:   {gc_wrong:.1f}%   <-- different!")'
                        ),
                        "note": "This is a real bug that appears in student code. Always use brackets when mixing + and /.",
                    },
                    {
                        "title": "log2 fold change — standard in RNA-seq",
                        "code": (
                            "import math\n\n"
                            "# log2 FC: >1 = upregulated, <-1 = downregulated\n"
                            "samples = [\n"
                            "    ('BRCA1', 120, 480),\n"
                            "    ('TP53',  340, 85),\n"
                            "    ('EGFR',  50,  200),\n"
                            "]\n\n"
                            "print(f\"{'Gene':<8} {'log2FC':>8} {'Direction':>12}\")\n"
                            "for gene, normal, tumour in samples:\n"
                            "    fc   = tumour / normal\n"
                            "    l2fc = math.log2(fc)\n"
                            "    direction = 'UP' if l2fc > 1 else ('DOWN' if l2fc < -1 else 'unchanged')\n"
                            "    print(f\"{gene:<8} {l2fc:>+8.2f} {direction:>12}\")"
                        ),
                        "note": "log2 FC of +2 means 4x upregulated; -2 means 4x downregulated. Standard in differential expression.",
                    },
                ],
            },
            {
                "heading": "3. Number Formatting",
                "content": (
                    "When printing numbers, formatting makes results readable. "
                    "Use f-string format codes:\n\n"
                    "| Code | Meaning | Example |\n"
                    "|---|---|---|\n"
                    "| `:.2f` | 2 decimal places | `3.14` |\n"
                    "| `:.4f` | 4 decimal places | `0.0512` |\n"
                    "| `:.2e` | Scientific notation | `1.23e-08` |\n"
                    "| `:.1%` | Percentage (x100) | `51.2%` |\n"
                    "| `:,` | Thousands separator | `1,234,567` |\n"
                    "| `:>10.2f` | Right-align in 10 chars | `      3.14` |"
                ),
                "examples": [
                    {
                        "title": "Formatting biological results",
                        "code": (
                            "gc      = 0.5124\n"
                            "p_val   = 0.0000000013\n"
                            "bp_len  = 3234567890\n\n"
                            "print(f'GC content:    {gc:.1%}')       # 51.2%\n"
                            "print(f'p-value:       {p_val:.2e}')    # 1.30e-09\n"
                            "print(f'Genome length: {bp_len:,} bp')  # 3,234,567,890 bp"
                        ),
                        "note": "These formats are standard in bioinformatics reports and publications.",
                    },
                ],
            },
            {
                "heading": "4. The `math` Module",
                "content": (
                    "For advanced calculations, import Python's built-in `math` module:\n\n"
                    "```python\nimport math\n\nmath.sqrt(x)       # square root\nmath.log(x)        # natural log (ln)\nmath.log2(x)       # log base 2 -- for fold changes\nmath.log10(x)      # log base 10 -- for p-values to Manhattan plot\nmath.exp(x)        # e^x\nmath.ceil(x)       # round up\nmath.floor(x)      # round down\nmath.pi            # 3.14159...\n```"
                ),
                "examples": [
                    {
                        "title": "Math functions in bioinformatics",
                        "code": (
                            "import math\n\n"
                            "# -log10(p) converts p-values for Manhattan plot y-axis\n"
                            "p_values = [0.5, 0.05, 0.001, 1e-7, 5e-8]\n"
                            "print('p-value      -log10(p)   Significance')\n"
                            "print('-' * 45)\n"
                            "for p in p_values:\n"
                            "    nlp = -math.log10(p)\n"
                            "    sig = 'genome-wide!' if p < 5e-8 else ('significant' if p < 0.05 else 'not significant')\n"
                            "    print(f'{p:<12.2e} {nlp:<12.2f} {sig}')"
                        ),
                        "note": "-log10 transforms p-values so larger = more significant. This is the y-axis of every Manhattan plot.",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**Official Documentation**\n\n"
                    "- [Python numeric types](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex) — int, float, complex reference\n"
                    "- [Python math module](https://docs.python.org/3/library/math.html) — `log2`, `sqrt`, `ceil`, `floor`, `pi` and more\n"
                    "- [Python statistics module](https://docs.python.org/3/library/statistics.html) — `mean()`, `median()`, `stdev()` without NumPy\n\n"
                    "**Biological Context**\n\n"
                    "- [GC content variation across organisms (review)](https://doi.org/10.1093/gbe/evq066) — "
                    "why GC% differs from 25% (AT-only) to 75% across bacteria\n"
                    "- [Understanding log2 fold change in RNA-seq](https://hbctraining.github.io/DGE_workshop/) — "
                    "Harvard bioinformatics training: why we use log-scale for expression ratios\n\n"
                    "**Key Paper**\n\n"
                    "- Wright F (1990) The 'effective number of codons' used in a gene. *Gene* 87(1):23–29. "
                    "[doi:10.1016/0378-1119(90)90491-9](https://doi.org/10.1016/0378-1119(90)90491-9) — "
                    "uses GC content arithmetic to measure codon usage bias; the classic application of Module 3 concepts"
                ),
                "examples": [],
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════════════
    "m4": {
        "intro": (
            "Real biological analyses never work with just one value. "
            "You need to store a list of genes, map codons to amino acids, "
            "record sample metadata, and process tables of thousands of variants.\n\n"
            "Python's built-in data structures — **lists**, **tuples**, and **dictionaries** — "
            "are the workhorses of bioinformatics scripting. "
            "Master these and you can represent almost any biological dataset."
        ),
        "sections": [
            {
                "heading": "1. Lists — Ordered Collections",
                "content": (
                    "A **list** is an ordered, mutable (changeable) collection. Created with `[]`.\n\n"
                    "```python\ngenes = [\"BRCA1\", \"TP53\", \"EGFR\", \"KRAS\"]\n```\n\n"
                    "Key operations:\n"
                    "| Operation | Syntax | Result |\n"
                    "|---|---|---|\n"
                    "| Index | `genes[0]` | `'BRCA1'` |\n"
                    "| Last item | `genes[-1]` | `'KRAS'` |\n"
                    "| Slice | `genes[1:3]` | `['TP53', 'EGFR']` |\n"
                    "| Length | `len(genes)` | `4` |\n"
                    "| Append | `genes.append('MYC')` | adds to end |\n"
                    "| Remove | `genes.remove('TP53')` | removes by value |\n"
                    "| Sort | `genes.sort()` | sorts in place |\n"
                    "| Contains | `'KRAS' in genes` | `True` |"
                ),
                "examples": [
                    {
                        "title": "Managing a gene list",
                        "code": (
                            'cancer_genes = ["BRCA1", "TP53", "EGFR"]\n'
                            'print("Initial:", cancer_genes)\n\n'
                            'cancer_genes.append("KRAS")\n'
                            'cancer_genes.append("MYC")\n'
                            'print("After appends:", cancer_genes)\n\n'
                            'cancer_genes.sort()\n'
                            'print("Sorted:", cancer_genes)\n\n'
                            'print("Number of genes:", len(cancer_genes))\n'
                            'print("Contains TP53:", "TP53" in cancer_genes)'
                        ),
                        "note": "Lists are the most-used data structure in Python bioinformatics scripts.",
                    },
                    {
                        "title": "List comprehension — Pythonic filtering",
                        "code": (
                            '# Filter sequences longer than 10 bp\n'
                            'sequences = ["ATGC", "ATGCGATCGATCG", "GCGCGCGCGCGC", "ATG"]\n\n'
                            '# Standard loop approach\n'
                            'long_seqs = []\n'
                            'for s in sequences:\n'
                            '    if len(s) > 10:\n'
                            '        long_seqs.append(s)\n\n'
                            '# List comprehension -- same result in one line\n'
                            'long_seqs2 = [s for s in sequences if len(s) > 10]\n\n'
                            'print("Long sequences:", long_seqs)\n'
                            'print("Same result:", long_seqs == long_seqs2)'
                        ),
                        "note": "List comprehensions are a Pythonic shortcut used widely in bioinformatics scripts.",
                    },
                ],
            },
            {
                "heading": "2. Tuples — Immutable Records",
                "content": (
                    "A **tuple** is like a list but **immutable** — it cannot be changed after creation. "
                    "Use round brackets `()`.\n\n"
                    "```python\ngene_loc = (\"chr17\", 43044295, 43125483)  # BRCA1 genomic coordinates\n```\n\n"
                    "Use tuples for data that **should never change** — genomic coordinates, "
                    "chromosome sizes, fixed biological constants.\n\n"
                    "Tuples **unpack** cleanly:\n"
                    "```python\nchrom, start, end = gene_loc   # three variables from one tuple\n```"
                ),
                "examples": [
                    {
                        "title": "Genomic coordinates as tuples",
                        "code": (
                            '# Gene locations -- immutable by design\n'
                            'brca1 = ("chr17", 43044295, 43125483, "+")\n'
                            'tp53  = ("chr17", 7661779,  7687550,  "-")\n\n'
                            '# Unpack into named variables\n'
                            'chrom, start, end, strand = brca1\n'
                            'print(f"BRCA1: {chrom}:{start}-{end} ({strand})")\n\n'
                            '# Calculate gene span\n'
                            'span = brca1[2] - brca1[1]\n'
                            'print(f"BRCA1 spans {span:,} bp")'
                        ),
                        "note": "Tuple unpacking makes code much more readable than using indexes like `brca1[0]`.",
                    },
                ],
            },
            {
                "heading": "3. Dictionaries — Key-Value Mappings",
                "content": (
                    "A **dictionary** (`dict`) stores **key -> value** pairs. Created with `{}`.\n\n"
                    "```python\ncodon_table = {\"ATG\": \"Met\", \"TAA\": \"Stop\", \"GGG\": \"Gly\"}\ncodon_table[\"ATG\"]   # 'Met'\n```\n\n"
                    "- Keys must be **unique** and immutable (strings, numbers, tuples)\n"
                    "- Values can be anything\n"
                    "- Lookup is extremely fast (hash table — same speed for 10 or 10 million entries)\n\n"
                    "Key operations:\n"
                    "| Operation | Syntax |\n"
                    "|---|---|\n"
                    "| Get value | `d[key]` or `d.get(key, default)` |\n"
                    "| Set value | `d[key] = value` |\n"
                    "| All keys | `d.keys()` |\n"
                    "| All values | `d.values()` |\n"
                    "| Key exists? | `key in d` |"
                ),
                "examples": [
                    {
                        "title": "Mini codon table lookup",
                        "code": (
                            'codon_table = {\n'
                            '    "ATG": "Met",   # start codon\n'
                            '    "GGG": "Gly",\n'
                            '    "TAC": "Tyr",\n'
                            '    "GAA": "Glu",\n'
                            '    "TAA": "Stop",\n'
                            '    "TAG": "Stop",\n'
                            '    "TGA": "Stop",\n'
                            '}\n\n'
                            'dna = "ATGGGGTATGAA"\n'
                            'print("Translating:", dna)\n'
                            'for i in range(0, len(dna) - 2, 3):\n'
                            '    codon = dna[i:i+3]\n'
                            '    aa = codon_table.get(codon, "Unknown")\n'
                            '    print(f"  {codon} -> {aa}")'
                        ),
                        "note": "`.get(codon, 'Unknown')` avoids a KeyError if the codon is not in the table.",
                    },
                    {
                        "title": "Counting nucleotides with a dictionary",
                        "code": (
                            'seq = "ATGCGATCGATCGATCGGCTA"\n'
                            'freq = {}\n\n'
                            'for base in seq:\n'
                            '    freq[base] = freq.get(base, 0) + 1\n\n'
                            'print("Nucleotide frequencies:")\n'
                            'for base, count in sorted(freq.items()):\n'
                            '    pct = count / len(seq) * 100\n'
                            '    print(f"  {base}: {count}  ({pct:.1f}%)")'
                        ),
                        "note": "`freq.get(base, 0) + 1` is the standard dictionary counting pattern.",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**Official Documentation**\n\n"
                    "- [Python data structures tutorial](https://docs.python.org/3/tutorial/datastructures.html) — "
                    "lists, tuples, sets, dicts with examples\n"
                    "- [Python set type](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset) — "
                    "intersection `&`, union `|`, difference `-` operations\n\n"
                    "**Biology Applications of Data Structures**\n\n"
                    "- [Gene Ontology (GO)](https://geneontology.org) — "
                    "the world's largest biological dictionary: maps gene IDs to functional terms using dicts\n"
                    "- [Biopython SeqRecord](https://biopython.org/wiki/SeqRecord) — "
                    "uses a dict (`annotations`) to store sequence metadata like organism, taxonomy, accession\n"
                    "- [KEGG pathway database](https://www.genome.jp/kegg/) — "
                    "pathway maps are stored as graphs of dicts; KEGG API returns JSON (nested dicts)\n\n"
                    "**Practice Problems**\n\n"
                    "- [Rosalind — Counting DNA Nucleotides](https://rosalind.info/problems/dna/) — "
                    "uses a dict to count A, T, G, C\n"
                    "- [Rosalind — Translating RNA into Protein](https://rosalind.info/problems/prot/) — "
                    "uses the codon dictionary you built"
                ),
                "examples": [],
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════════════
    "m4b": {
        "intro": (
            "Programs need to make **decisions**. "
            "In bioinformatics: *Is this sequence above the quality threshold?* "
            "*Is this SNP on chromosome 17?* *Does this gene pass the p-value cutoff?*\n\n"
            "Conditional statements (`if`/`elif`/`else`) let your code take different paths "
            "depending on whether a condition is `True` or `False`. "
            "Combined with logical operators (`and`, `or`, `not`), "
            "you can express almost any biological rule in a few lines."
        ),
        "sections": [
            {
                "heading": "1. Boolean Values and Comparison Operators",
                "content": (
                    "Python has two Boolean values: `True` and `False`. "
                    "They result from **comparison operators**:\n\n"
                    "| Operator | Meaning | Example |\n"
                    "|---|---|---|\n"
                    "| `==` | Equal to | `base == 'G'` |\n"
                    "| `!=` | Not equal to | `chrom != 'chrY'` |\n"
                    "| `>` | Greater than | `p_value > 0.05` |\n"
                    "| `<` | Less than | `gc_content < 0.3` |\n"
                    "| `>=` | Greater or equal | `read_depth >= 20` |\n"
                    "| `in` | Is a member of | `'ATG' in sequence` |\n"
                    "| `not in` | Is not a member of | `gene not in blacklist` |\n\n"
                    "**Common mistake:** `=` is **assignment**, `==` is **comparison**:\n"
                    "```python\ngc = 0.55           # assignment -- sets a value\ngc == 0.55          # comparison -- evaluates to True or False\n```"
                ),
                "examples": [
                    {
                        "title": "Testing biological conditions",
                        "code": (
                            'seq = "ATGCGATCGATCGAATTC"\n'
                            'p   = 0.03\n'
                            'gc  = 0.52\n\n'
                            'print(len(seq) > 10)            # True  -- sequence length check\n'
                            'print("GAATTC" in seq)          # True  -- EcoRI site present?\n'
                            'print(seq.startswith("ATG"))    # True  -- has start codon?\n'
                            'print(p < 0.05)                 # True  -- statistically significant?\n'
                            'print(gc > 0.60)                # False -- GC not high'
                        ),
                        "note": "These True/False values are used directly in `if` statements.",
                    },
                ],
            },
            {
                "heading": "2. if / elif / else",
                "content": (
                    "```python\nif condition:\n    # runs when condition is True\nelif another_condition:\n    # runs when first is False, this is True\nelse:\n    # runs when ALL conditions above are False\n```\n\n"
                    "**Rules:**\n"
                    "- Always end `if`, `elif`, `else` lines with a colon `:`\n"
                    "- Indent the body with 4 spaces\n"
                    "- `elif` and `else` are optional\n"
                    "- Once a condition is True, the rest are **skipped**"
                ),
                "examples": [
                    {
                        "title": "Classifying gene expression levels",
                        "code": (
                            "def classify_expression(tpm):\n"
                            "    \"\"\"Classify TPM expression level.\"\"\"\n"
                            "    if tpm > 100:\n"
                            "        return 'Highly expressed'\n"
                            "    elif tpm > 10:\n"
                            "        return 'Moderately expressed'\n"
                            "    elif tpm > 1:\n"
                            "        return 'Lowly expressed'\n"
                            "    else:\n"
                            "        return 'Not detected'\n\n"
                            "genes = [('BRCA1', 245), ('TP53', 18), ('EGFR', 0.3), ('MYC', 890)]\n"
                            "for gene, tpm in genes:\n"
                            "    print(f'{gene:8} ({tpm:>5} TPM): {classify_expression(tpm)}')"
                        ),
                        "note": "TPM (transcripts per million) is the standard RNA-seq normalisation unit.",
                    },
                    {
                        "title": "QC filter for sequencing reads",
                        "code": (
                            "reads = [\n"
                            "    {'id': 'read1', 'length': 150, 'q_score': 35},\n"
                            "    {'id': 'read2', 'length': 50,  'q_score': 28},\n"
                            "    {'id': 'read3', 'length': 150, 'q_score': 15},\n"
                            "    {'id': 'read4', 'length': 140, 'q_score': 30},\n"
                            "]\n\n"
                            "passed = 0\n"
                            "for r in reads:\n"
                            "    if r['length'] >= 100 and r['q_score'] >= 20:\n"
                            "        print(f\"{r['id']}: PASS\")\n"
                            "        passed += 1\n"
                            "    else:\n"
                            "        print(f\"{r['id']}: FAIL (len={r['length']}, Q={r['q_score']})\")\n\n"
                            "print(f'\\nPassed: {passed}/{len(reads)}')"
                        ),
                        "note": "Real QC tools like Trimmomatic apply exactly these kinds of thresholds per read.",
                    },
                ],
            },
            {
                "heading": "3. Logical Operators — and, or, not",
                "content": (
                    "Combine multiple conditions with:\n\n"
                    "| Operator | Meaning | True when |\n"
                    "|---|---|---|\n"
                    "| `and` | Both must be True | `gc > 0.4 and gc < 0.7` |\n"
                    "| `or` | At least one is True | `chrom == 'chr1' or chrom == 'chrX'` |\n"
                    "| `not` | Reverses True/False | `not seq.startswith('ATG')` |\n\n"
                    "Always wrap compound conditions in parentheses for clarity:\n"
                    "```python\nif (p < 0.05) and (abs(log2fc) > 1):\n    print(\"Differentially expressed\")\n```"
                ),
                "examples": [
                    {
                        "title": "Filtering SNPs with multiple criteria",
                        "code": (
                            "# (snp_id, chromosome, p_value, effect_size)\n"
                            "snps = [\n"
                            "    ('rs1234', 'chr17', 1e-9,  0.32),\n"
                            "    ('rs5678', 'chrX',  0.03,  0.11),\n"
                            "    ('rs9101', 'chr17', 0.001, 0.08),\n"
                            "    ('rs2222', 'chr2',  5e-8,  0.45),\n"
                            "    ('rs3333', 'chr17', 4e-8,  0.29),\n"
                            "]\n\n"
                            "print('Significant SNPs on chr17 with effect > 0.2:')\n"
                            "for snp_id, chrom, p, effect in snps:\n"
                            "    if chrom == 'chr17' and p < 5e-8 and effect > 0.2:\n"
                            "        print(f'  {snp_id}: p={p:.2e}, effect={effect}')"
                        ),
                        "note": "5x10^-8 is the standard genome-wide significance threshold (Bonferroni correction for ~1M tests).",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**Official Documentation**\n\n"
                    "- [Python control flow](https://docs.python.org/3/tutorial/controlflow.html) — "
                    "if/elif/else, for, while, break, continue with examples\n"
                    "- [Python boolean operations](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not) — "
                    "truth tables for `and`, `or`, `not`\n\n"
                    "**Bioinformatics Applications**\n\n"
                    "- [Quality filtering in FASTQ (Phred scores)](https://www.drive5.com/usearch/manual/quality_score.html) — "
                    "the conditional logic behind `if quality >= 20` that filters sequencing reads\n"
                    "- [GWAS significance thresholds — GWAS Catalog methods](https://www.ebi.ac.uk/gwas/docs/methods) — "
                    "explains the `p < 5×10⁻⁸` threshold you coded and why Bonferroni correction sets this level\n\n"
                    "**Practice Problems**\n\n"
                    "- [Rosalind — Transcribing DNA into RNA](https://rosalind.info/problems/rna/) — "
                    "replace T with U using a conditional in a loop\n"
                    "- [Rosalind — Complementing a Strand](https://rosalind.info/problems/revc/) — "
                    "uses if/elif to map each base to its complement"
                ),
                "examples": [],
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════════════
    "m5": {
        "intro": (
            "Loops and functions are what make programming genuinely powerful.\n\n"
            "Instead of writing the same GC-content calculation 100 times (once per sequence), "
            "you write it **once** as a function and call it 100 times in a loop. "
            "Instead of manually processing each gene, a loop does it automatically.\n\n"
            "These two tools — functions and loops — are the core of almost every bioinformatics script."
        ),
        "sections": [
            {
                "heading": "1. Defining and Calling Functions",
                "content": (
                    "```python\ndef function_name(parameter1, parameter2):\n    \"\"\"Docstring: what this function does.\"\"\"\n    # body\n    return result\n```\n\n"
                    "- `def` keyword creates the function\n"
                    "- **Parameters** are the inputs (local variables inside the function)\n"
                    "- `return` sends a value back — without it the function returns `None`\n"
                    "- Functions must be **defined before** they are called\n\n"
                    "**Default parameters** make arguments optional:\n"
                    "```python\ndef gc_content(seq, as_percent=True):\n    ...\n\ngc_content('ATGCGC')          # uses default: as_percent=True\ngc_content('ATGCGC', False)   # override default\n```"
                ),
                "examples": [
                    {
                        "title": "GC content function with default parameter",
                        "code": (
                            'def gc_content(seq, as_percent=True):\n'
                            '    """Calculate GC content of a DNA/RNA sequence."""\n'
                            '    if len(seq) == 0:\n'
                            '        return 0\n'
                            '    seq = seq.upper()\n'
                            '    gc = (seq.count("G") + seq.count("C")) / len(seq)\n'
                            '    return round(gc * 100, 2) if as_percent else round(gc, 4)\n\n'
                            'seqs = ["ATGCGCGCTA", "AAAATTTTAA", "GCGCGCGCGC", ""]\n'
                            'for s in seqs:\n'
                            '    label = s if s else "(empty)"\n'
                            '    print(f"{label:<15} -> {gc_content(s):>6}%")'
                        ),
                        "note": "This function handles the edge case of an empty sequence. Always think about edge cases.",
                    },
                    {
                        "title": "Returning multiple values",
                        "code": (
                            'def sequence_stats(seq):\n'
                            '    """Return length, GC%, and AT%."""\n'
                            '    seq = seq.upper()\n'
                            '    length = len(seq)\n'
                            '    gc = (seq.count("G") + seq.count("C")) / length * 100\n'
                            '    return length, round(gc, 1), round(100 - gc, 1)\n\n'
                            'seq = "ATGCGATCGATCGGCTA"\n'
                            'length, gc, at = sequence_stats(seq)\n'
                            'print(f"Length: {length} bp")\n'
                            'print(f"GC:     {gc}%")\n'
                            'print(f"AT:     {at}%")'
                        ),
                        "note": "Python functions can return multiple values as a tuple — very useful in bioinformatics.",
                    },
                ],
            },
            {
                "heading": "2. for Loops",
                "content": (
                    "A **for** loop iterates over every item in a collection — list, string, range, or dictionary.\n\n"
                    "```python\nfor item in collection:\n    # body -- runs once per item\n```\n\n"
                    "`range()` generates sequences of numbers:\n"
                    "```python\nrange(5)          # 0, 1, 2, 3, 4\nrange(2, 10)      # 2, 3, ..., 9\nrange(0, 20, 3)   # 0, 3, 6, 9, 12, 15, 18\n```\n\n"
                    "`enumerate()` gives you both index and value:\n"
                    "```python\nfor i, gene in enumerate(genes):\n    print(i, gene)\n```"
                ),
                "examples": [
                    {
                        "title": "Process a list of sequences",
                        "code": (
                            'def gc_content(seq):\n'
                            '    seq = seq.upper()\n'
                            '    return round((seq.count("G") + seq.count("C")) / len(seq) * 100, 1)\n\n'
                            'sequences = ["ATGCGCGCTA", "AAAATTTTCC", "GCGCGCGCGC", "ATATATCGCG"]\n\n'
                            'header = f"{\'No.\':<4} {\'Sequence\':<15} {\'Length\':>8} {\'GC%\':>6}"\n'
                            'print(header)\n'
                            'print("-" * 36)\n'
                            'for i, seq in enumerate(sequences, start=1):\n'
                            '    print(f"{i:<4} {seq:<15} {len(seq):>8} {gc_content(seq):>5}%")'
                        ),
                        "note": "`enumerate(sequences, start=1)` starts counting from 1 instead of 0.",
                    },
                    {
                        "title": "Iterating over codons and translating",
                        "code": (
                            'CODON_TABLE = {\n'
                            '    "ATG": "Met", "GGG": "Gly", "CAT": "His",\n'
                            '    "GAA": "Glu", "TAC": "Tyr", "TGA": "Stop",\n'
                            '    "TAA": "Stop", "TAG": "Stop",\n'
                            '}\n\n'
                            'def translate(dna):\n'
                            '    protein = []\n'
                            '    for i in range(0, len(dna) - 2, 3):\n'
                            '        codon = dna[i:i+3]\n'
                            '        aa = CODON_TABLE.get(codon, "?")\n'
                            '        if aa == "Stop":\n'
                            '            break\n'
                            '        protein.append(aa)\n'
                            '    return "-".join(protein)\n\n'
                            'print(translate("ATGGGGCATGAATACTGA"))'
                        ),
                        "note": "A simplified translation table. Biopython's `Bio.Data.CodonTable` has the full 64-codon version.",
                    },
                ],
            },
            {
                "heading": "3. while Loops",
                "content": (
                    "A **while** loop repeats as long as a condition is `True`.\n\n"
                    "```python\nwhile condition:\n    # body -- runs until condition becomes False\n```\n\n"
                    "Use `while` when you do not know how many iterations you need in advance — "
                    "e.g. reading until a header is found, or running until convergence.\n\n"
                    "**Always** make the condition eventually `False`, or add a `break` — "
                    "otherwise you get an **infinite loop**."
                ),
                "examples": [
                    {
                        "title": "Sliding window GC content",
                        "code": (
                            '# Sliding window analysis -- common in genome annotation\n'
                            'seq    = "ATATATATATGCGCGCGCGCATATATATGCGCGCGC"\n'
                            'window = 8\n'
                            'step   = 4\n'
                            'pos    = 0\n\n'
                            'print(f"Sliding window GC (window={window}, step={step}):")\n'
                            'while pos + window <= len(seq):\n'
                            '    chunk = seq[pos:pos + window]\n'
                            '    gc = (chunk.count("G") + chunk.count("C")) / window * 100\n'
                            '    bar = "#" * int(gc / 10)\n'
                            '    print(f"  pos {pos:>3}: {chunk}  GC={gc:.0f}% {bar}")\n'
                            '    pos += step'
                        ),
                        "note": "Sliding window GC is used to find AT-rich promoters and GC-rich CpG islands.",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**Official Documentation**\n\n"
                    "- [Defining functions (Python docs)](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)\n"
                    "- [Python built-ins: enumerate, zip, sorted, map, filter](https://docs.python.org/3/library/functions.html) — "
                    "`enumerate()` and `zip()` are the most-used in real bioinformatics scripts\n\n"
                    "**Codon & Genetic Code Resources**\n\n"
                    "- [NCBI Genetic Code Table](https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi) — "
                    "the official codon-to-amino-acid mapping; 25 genetic codes for different organisms\n"
                    "- [Biopython CodonTable](https://biopython.org/DIST/docs/api/Bio.Data.CodonTable-module.html) — "
                    "programmatic access; `CodonTable.standard_dna_table.forward_table`\n\n"
                    "**Algorithms Built on Loops**\n\n"
                    "- [Rosalind — Finding a Motif in DNA](https://rosalind.info/problems/subs/) — "
                    "slide a window across a string using a for loop\n"
                    "- [Rosalind — Translating RNA](https://rosalind.info/problems/prot/) — loop over codons and translate\n\n"
                    "**Key Paper**\n\n"
                    "- Altschul SF *et al.* (1990) Basic local alignment search tool (BLAST). *J Mol Biol* 215(3):403–10. "
                    "[doi:10.1016/S0022-2836(05)80360-2](https://doi.org/10.1016/S0022-2836(05)80360-2) — "
                    "BLAST is fundamentally a loop over seed positions in a sequence"
                ),
                "examples": [],
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════════════
    "m6": {
        "intro": (
            "Python's real power lies in its **ecosystem of packages**. "
            "Instead of writing everything from scratch, you import libraries that specialists have built.\n\n"
            "This module covers three essential skills:\n"
            "1. **Importing modules** — accessing Python's built-in library and third-party packages\n"
            "2. **Error handling** — making scripts robust when data is messy or files are missing\n"
            "3. **NumPy** — the foundation of all numerical biology in Python\n\n"
            "When you process hundreds of sequencing files, one bad file should not crash your pipeline."
        ),
        "sections": [
            {
                "heading": "1. Importing Modules",
                "content": (
                    "```python\nimport module_name                  # import the whole module\nimport module_name as alias         # give it a short name (convention)\nfrom module_name import function    # import just one item\n```\n\n"
                    "**Common imports in bioinformatics:**\n"
                    "| Import | Use for |\n"
                    "|---|---|\n"
                    "| `import math` | Logarithms, square roots, constants |\n"
                    "| `import os` | File paths, directory listing |\n"
                    "| `import re` | Regular expressions (pattern matching) |\n"
                    "| `import random` | Random sampling, shuffling |\n"
                    "| `import numpy as np` | Fast numerical arrays |\n"
                    "| `import pandas as pd` | DataFrames / tables |\n"
                    "| `from collections import Counter` | Frequency counting |"
                ),
                "examples": [
                    {
                        "title": "Counter for nucleotide frequencies",
                        "code": (
                            "from collections import Counter\n"
                            "import math\n\n"
                            'seq = "ATGCGATCGATCGGCTATCG"\n'
                            "freq = Counter(seq)\n"
                            "print('Nucleotide counts:', dict(freq))\n\n"
                            "# Shannon entropy -- measure of sequence complexity\n"
                            "n = len(seq)\n"
                            "entropy = -sum((c/n) * math.log2(c/n) for c in freq.values())\n"
                            "print(f'Shannon entropy: {entropy:.3f} bits')\n"
                            "print('(Max for DNA = 2.0 bits, perfectly random sequence)')"
                        ),
                        "note": "Shannon entropy detects repetitive sequences (low entropy) vs complex ones (high entropy).",
                    },
                    {
                        "title": "Using math and random",
                        "code": (
                            "import math\n"
                            "import random\n\n"
                            "random.seed(42)  # reproducible results\n\n"
                            "# Simulate p-values for 5 SNPs\n"
                            "pvals = [random.uniform(0, 1) for _ in range(5)]\n"
                            "print('Simulated p-values and -log10(p):')\n"
                            "for p in pvals:\n"
                            "    print(f'  p={p:.4f}  -log10(p)={-math.log10(p):.2f}')"
                        ),
                        "note": "`random.seed(42)` makes your simulation reproducible — essential in research.",
                    },
                ],
            },
            {
                "heading": "2. try / except — Error Handling",
                "content": (
                    "When code might fail, wrap it in `try/except`:\n\n"
                    "```python\ntry:\n    risky_code()\nexcept SpecificError as e:\n    handle_the_error(e)\nfinally:\n    always_runs()   # e.g. close a file\n```\n\n"
                    "Catch the most specific error you can:\n"
                    "| Error | Typical cause in biology |\n"
                    "|---|---|\n"
                    "| `ZeroDivisionError` | Empty sequence in GC calculation |\n"
                    "| `FileNotFoundError` | Wrong path or missing data file |\n"
                    "| `KeyError` | Codon not in translation table |\n"
                    "| `IndexError` | Sequence shorter than expected |\n"
                    "| `ValueError` | Non-numeric data in a numeric column |"
                ),
                "examples": [
                    {
                        "title": "Robust GC content with validation",
                        "code": (
                            'def safe_gc(seq):\n'
                            '    """GC content that handles bad input gracefully."""\n'
                            '    try:\n'
                            '        seq = seq.strip().upper()\n'
                            '        if not seq:\n'
                            '            raise ValueError("Sequence is empty")\n'
                            '        invalid = set(seq) - set("ATGCNU")\n'
                            '        if invalid:\n'
                            '            raise ValueError(f"Invalid bases: {invalid}")\n'
                            '        return round((seq.count("G") + seq.count("C")) / len(seq) * 100, 1)\n'
                            '    except ValueError as e:\n'
                            '        return f"Error: {e}"\n\n'
                            'tests = ["ATGCGCGCTA", "", "ATGCXYZ", "  gcgcgc  "]\n'
                            'for seq in tests:\n'
                            '    print(f"{repr(seq):<20} -> {safe_gc(seq)}")'
                        ),
                        "note": "Functions like this are essential in pipelines that process thousands of sequences.",
                    },
                ],
            },
            {
                "heading": "3. NumPy — Fast Numerical Arrays",
                "content": (
                    "**NumPy** (Numerical Python) is the foundation of scientific computing in Python.\n\n"
                    "NumPy arrays are:\n"
                    "- **Much faster** than Python lists for maths (written in C)\n"
                    "- **Vectorised** — operations apply to every element without a loop\n"
                    "- The base format for pandas, scikit-learn, matplotlib, and every other science library\n\n"
                    "```python\nimport numpy as np\n\narr = np.array([12, 45, 67, 23, 89])\narr.mean()     # 47.2\narr.std()      # standard deviation\narr * 2        # double every element -- no loop!\narr[arr > 50]  # filter -- all values above 50\n```"
                ),
                "examples": [
                    {
                        "title": "Gene expression statistics with NumPy",
                        "code": (
                            "import numpy as np\n\n"
                            "# Simulated TPM values for 8 genes\n"
                            "expression = np.array([120.0, 0.5, 3400.0, 45.0, 890.0, 12.0, 234.0, 0.1])\n\n"
                            "print(f'Mean:    {expression.mean():.1f}')\n"
                            "print(f'Median:  {np.median(expression):.1f}')\n"
                            "print(f'Std:     {expression.std():.1f}')\n"
                            "print(f'Min:     {expression.min():.1f}')\n"
                            "print(f'Max:     {expression.max():.1f}')\n\n"
                            "high_idx = expression > 100\n"
                            "print(f'\\nGenes above 100 TPM: {high_idx.sum()}')\n"
                            "print(f'Their values: {expression[high_idx]}')"
                        ),
                        "note": "`expression > 100` returns an array of True/False — no loop needed. This is vectorised Boolean indexing.",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**Official Documentation**\n\n"
                    "- [Python import system](https://docs.python.org/3/reference/import.html)\n"
                    "- [Python re module (regular expressions)](https://docs.python.org/3/library/re.html) — "
                    "`re.findall()`, `re.search()`, `re.sub()` for pattern matching in sequences\n"
                    "- [Python os module](https://docs.python.org/3/library/os.html) — "
                    "file paths, directory listing, environment variables\n\n"
                    "**Biopython — The Most Important Biology Library**\n\n"
                    "- [Biopython official tutorial](https://biopython.org/DIST/docs/tutorial/Tutorial.html) — "
                    "start with Chapter 2 (SeqIO) and Chapter 3 (Seq objects); free PDF\n"
                    "- [SeqIO quickstart](https://biopython.org/wiki/SeqIO) — "
                    "read FASTA, GenBank, FASTQ files in 3 lines of code\n"
                    "- [Biopython cookbook](https://biopython.org/wiki/Category:Cookbook) — "
                    "recipes: BLAST, Entrez, multiple sequence alignment, phylogenetics\n\n"
                    "**Key Papers**\n\n"
                    "- Cock PJA *et al.* (2009) Biopython. *Bioinformatics* 25(11):1422–3. "
                    "[doi:10.1093/bioinformatics/btp163](https://doi.org/10.1093/bioinformatics/btp163)\n"
                    "- Van Rossum G & Drake FL (2009) *Python 3 Reference Manual*. "
                    "[docs.python.org/3/reference](https://docs.python.org/3/reference/)"
                ),
                "examples": [],
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════════════
    "m7": {
        "intro": (
            "NumPy arrays are the backbone of biological data science. "
            "Gene expression matrices (genes x samples), coverage tracks, "
            "pairwise distance matrices, and genomic coordinate arrays — "
            "all are best handled as NumPy arrays.\n\n"
            "This module covers array creation, 2D indexing, boolean filtering, "
            "and statistical operations — everything you need to work with "
            "a real expression matrix or sequencing coverage file."
        ),
        "sections": [
            {
                "heading": "1. Creating Arrays",
                "content": (
                    "```python\nimport numpy as np\n\nnp.array([1, 2, 3])            # from a Python list\nnp.zeros((3, 4))               # 3x4 matrix of zeros\nnp.ones((2, 2))                # 2x2 matrix of ones\nnp.arange(0, 10, 2)           # [0, 2, 4, 6, 8]\nnp.linspace(0, 1, 5)          # 5 evenly-spaced values from 0 to 1\nnp.random.randint(0, 100, 10) # 10 random integers\n```\n\n"
                    "Every array has:\n"
                    "- `.shape` — dimensions as a tuple: `(rows, cols)`\n"
                    "- `.dtype` — data type: `int64`, `float64`\n"
                    "- `.ndim` — number of dimensions"
                ),
                "examples": [
                    {
                        "title": "Creating biological arrays",
                        "code": (
                            "import numpy as np\n\n"
                            "# 1D array -- gene lengths in bp\n"
                            "gene_lengths = np.array([1200, 850, 3400, 670, 2100, 540])\n"
                            "print('Gene lengths:', gene_lengths)\n"
                            "print('Shape:', gene_lengths.shape, ' dtype:', gene_lengths.dtype)\n\n"
                            "# 2D array -- 3 genes x 4 samples expression matrix\n"
                            "np.random.seed(0)\n"
                            "expr_matrix = np.random.randint(10, 500, size=(3, 4))\n"
                            "print('\\nExpression matrix (genes x samples):')\n"
                            "print(expr_matrix)\n"
                            "print('Shape:', expr_matrix.shape)"
                        ),
                        "note": "`np.random.seed(0)` makes results reproducible — always set a seed in research code.",
                    },
                ],
            },
            {
                "heading": "2. Indexing and Slicing 2D Arrays",
                "content": (
                    "A 2D array is like a spreadsheet: `[row, column]`.\n\n"
                    "```python\na = np.array([[1,2,3],[4,5,6],[7,8,9]])\na[1, 2]       # row 1, col 2  -> 6\na[0, :]       # entire first row  -> [1, 2, 3]\na[:, 1]       # entire second column  -> [2, 5, 8]\na[0:2, 0:2]   # 2x2 submatrix (top-left)\n```\n\n"
                    "In a gene expression matrix (rows = genes, columns = samples):\n"
                    "- `matrix[0, :]` = all samples for gene 1\n"
                    "- `matrix[:, 2]` = all genes in sample 3"
                ),
                "examples": [
                    {
                        "title": "Expression matrix indexing",
                        "code": (
                            "import numpy as np\n\n"
                            "# rows = genes, cols = samples (Tumour1, Tumour2, Normal1, Normal2)\n"
                            "genes   = ['BRCA1', 'TP53', 'MYC']\n"
                            "samples = ['Tumour1', 'Tumour2', 'Normal1', 'Normal2']\n"
                            "matrix  = np.array([\n"
                            "    [120, 145, 480, 510],\n"
                            "    [890, 820, 200, 185],\n"
                            "    [45,  60,  42,  38],\n"
                            "])\n\n"
                            "print('BRCA1 across all samples:', matrix[0, :])\n"
                            "print('All genes in Tumour1:    ', matrix[:, 0])\n"
                            "print('\\nTumour samples only (cols 0-1):')\n"
                            "print(matrix[:, 0:2])"
                        ),
                        "note": "This 3x4 structure is exactly how DESeq2 and edgeR receive their input count data.",
                    },
                ],
            },
            {
                "heading": "3. Boolean Indexing and Vectorised Operations",
                "content": (
                    "NumPy's most powerful feature: conditions and maths on **entire arrays at once**.\n\n"
                    "```python\narr = np.array([12, 340, 5, 890, 45])\narr > 100              # [False, True, False, True, False]\narr[arr > 100]         # [340, 890] -- filtered array\narr * 2                # double every element\nnp.log2(arr)           # log2 of every element\n```"
                ),
                "examples": [
                    {
                        "title": "Identify differentially expressed genes",
                        "code": (
                            "import numpy as np\n\n"
                            "genes  = np.array(['BRCA1','TP53','EGFR','KRAS','MYC','RB1','PTEN'])\n"
                            "normal = np.array([  480,   200,  120,   90,   42,  310,  180])\n"
                            "tumour = np.array([  120,   840,  380,  450,  890,   85,   60])\n\n"
                            "log2fc = np.log2(tumour / normal)\n\n"
                            "up   = genes[log2fc >  1]\n"
                            "down = genes[log2fc < -1]\n\n"
                            "print('Up-regulated:  ', up)\n"
                            "print('Down-regulated:', down)\n"
                            "print('\\nAll log2 FCs:')\n"
                            "for g, fc in zip(genes, log2fc):\n"
                            "    arrow = 'UP' if fc > 1 else ('DOWN' if fc < -1 else 'unchanged')\n"
                            "    print(f'  {g:<8} {fc:+.2f}  {arrow}')"
                        ),
                        "note": "This is the core computation in differential expression analysis (DESeq2, edgeR, limma).",
                    },
                ],
            },
            {
                "heading": "4. Statistical Functions",
                "content": (
                    "NumPy has fast built-in statistics:\n\n"
                    "```python\nnp.mean(arr)              # arithmetic mean\nnp.median(arr)            # median\nnp.std(arr)               # standard deviation\nnp.var(arr)               # variance\nnp.percentile(arr, 75)    # 75th percentile\nnp.corrcoef(a, b)         # Pearson correlation matrix\nnp.argsort(arr)           # indices that would sort the array\n```\n\n"
                    "For 2D arrays, the `axis` parameter controls direction:\n"
                    "- `axis=0` — down the rows (one value per **column / per sample**)\n"
                    "- `axis=1` — across the columns (one value per **row / per gene**)"
                ),
                "examples": [
                    {
                        "title": "Per-gene and per-sample statistics",
                        "code": (
                            "import numpy as np\n\n"
                            "genes   = ['BRCA1', 'TP53', 'MYC']\n"
                            "samples = ['S1', 'S2', 'S3', 'S4']\n"
                            "matrix  = np.array([\n"
                            "    [120, 145, 130, 110],\n"
                            "    [890, 820, 950, 810],\n"
                            "    [45,  60,  42,  55],\n"
                            "])\n\n"
                            "print('Per-gene mean expression (axis=1 = across samples):')\n"
                            "gene_means = matrix.mean(axis=1)\n"
                            "for g, m in zip(genes, gene_means):\n"
                            "    print(f'  {g}: {m:.1f}')\n\n"
                            "print('\\nPer-sample total reads (axis=0 = down genes):')\n"
                            "sample_totals = matrix.sum(axis=0)\n"
                            "for s, t in zip(samples, sample_totals):\n"
                            "    print(f'  {s}: {t}')"
                        ),
                        "note": "`axis=1` collapses columns, giving one value per row (per gene). Axis direction is a common source of confusion.",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**Official Documentation**\n\n"
                    "- [NumPy quickstart tutorial](https://numpy.org/doc/stable/user/quickstart.html) — "
                    "official guide with visual examples of shape, indexing, broadcasting\n"
                    "- [NumPy for absolute beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)\n"
                    "- [NumPy statistics routines](https://numpy.org/doc/stable/reference/routines.statistics.html) — "
                    "`mean`, `std`, `percentile`, `corrcoef`, `argsort`\n\n"
                    "**NumPy in Genomics**\n\n"
                    "- [scikit-allel](https://scikit-allel.readthedocs.io/en/stable/) — "
                    "NumPy-based toolkit for genomic variant data (VCF files, allele counts, LD)\n"
                    "- [DESeq2 — Love *et al.* 2014](https://doi.org/10.1186/s13059-014-0550-8) — "
                    "the gold-standard RNA-seq differential expression tool; its normalisation uses the same "
                    "axis=0 operations you practised\n\n"
                    "**Key Paper**\n\n"
                    "- Harris CR *et al.* (2020) Array programming with NumPy. *Nature* 585:357–362. "
                    "[doi:10.1038/s41586-020-2649-2](https://doi.org/10.1038/s41586-020-2649-2) — "
                    "the paper describing NumPy itself; highly cited in biology"
                ),
                "examples": [],
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════════════
    "m8": {
        "intro": (
            "**Pandas** brings the power of a spreadsheet into Python. "
            "A `DataFrame` is a table with named columns and row indices — "
            "perfect for clinical records, gene expression tables, VCF summaries, and sample sheets.\n\n"
            "Pandas is built on NumPy and integrates seamlessly with matplotlib for plotting "
            "and scikit-learn for machine learning."
        ),
        "sections": [
            {
                "heading": "1. Series and DataFrame",
                "content": (
                    "- **Series**: a single named column with an index — like a labelled list\n"
                    "- **DataFrame**: a table with multiple named columns\n\n"
                    "```python\nimport pandas as pd\n\n# Series\ns = pd.Series([120, 340, 85], index=['BRCA1','TP53','EGFR'])\n\n# DataFrame from a dict\ndf = pd.DataFrame({\n    'Gene': ['BRCA1', 'TP53', 'EGFR'],\n    'Expression': [120, 340, 85],\n    'Chromosome': [17, 17, 7],\n})\n```\n\n"
                    "Useful quick-look methods:\n"
                    "- `df.head(n)` — first n rows (default 5)\n"
                    "- `df.shape` — (rows, columns)\n"
                    "- `df.dtypes` — column data types\n"
                    "- `df.describe()` — summary statistics for numeric columns"
                ),
                "examples": [
                    {
                        "title": "Create and explore a gene table",
                        "code": (
                            "import pandas as pd\n\n"
                            "df = pd.DataFrame({\n"
                            "    'Gene':       ['BRCA1', 'TP53', 'EGFR', 'KRAS', 'MYC', 'RB1'],\n"
                            "    'Chromosome': [17, 17, 7, 12, 8, 13],\n"
                            "    'Expression': [120, 340, 85, 210, 890, 45],\n"
                            "    'Tissue':     ['Lung','Liver','Lung','Liver','Lung','Liver'],\n"
                            "})\n\n"
                            "print(df)\n"
                            "print('\\nShape:', df.shape)\n"
                            "print('\\nSummary statistics:')\n"
                            "print(df.describe())"
                        ),
                        "note": "Try `df.head(3)`, `df.tail(2)`, `df.dtypes` — standard first steps in any data analysis.",
                    },
                ],
            },
            {
                "heading": "2. Selecting and Filtering",
                "content": (
                    "```python\n# Select one column (returns Series)\ndf['Gene']\n\n# Select multiple columns (returns DataFrame)\ndf[['Gene', 'Expression']]\n\n# Select row by position\ndf.iloc[0]       # first row\ndf.iloc[0:3]     # first 3 rows\n\n# Filter rows by condition\ndf[df['Expression'] > 150]\ndf[df['Tissue'] == 'Lung']\n\n# Multiple conditions -- use & (AND), | (OR)\ndf[(df['Expression'] > 100) & (df['Chromosome'] == 17)]\n```\n\n"
                    "**Important:** use `&` for AND, `|` for OR (not Python's `and`/`or`), "
                    "and wrap each condition in parentheses."
                ),
                "examples": [
                    {
                        "title": "Filtering and selecting",
                        "code": (
                            "import pandas as pd\n\n"
                            "df = pd.DataFrame({\n"
                            "    'Gene':       ['BRCA1','TP53','EGFR','KRAS','MYC','RB1'],\n"
                            "    'Chromosome': [17, 17, 7, 12, 8, 13],\n"
                            "    'Expression': [120, 340, 85, 210, 890, 45],\n"
                            "    'Tissue':     ['Lung','Liver','Lung','Liver','Lung','Liver'],\n"
                            "})\n\n"
                            "# Highly expressed genes\n"
                            "high = df[df['Expression'] > 200]\n"
                            "print('Highly expressed:')\n"
                            "print(high[['Gene','Expression']])\n\n"
                            "# Chr17 genes in Lung tissue\n"
                            "subset = df[(df['Chromosome'] == 17) & (df['Tissue'] == 'Lung')]\n"
                            "print('\\nChr17 Lung genes:')\n"
                            "print(subset[['Gene','Expression']])"
                        ),
                        "note": "Note `&` (not `and`) and the extra parentheses around each condition — this is pandas syntax.",
                    },
                    {
                        "title": "Adding computed columns",
                        "code": (
                            "import pandas as pd\n"
                            "import numpy as np\n\n"
                            "df = pd.DataFrame({\n"
                            "    'Gene':   ['BRCA1','TP53','EGFR','KRAS','MYC'],\n"
                            "    'Normal': [480, 200, 120, 90, 42],\n"
                            "    'Tumour': [120, 840, 380, 450, 890],\n"
                            "})\n\n"
                            "df['Log2FC'] = np.log2(df['Tumour'] / df['Normal'])\n"
                            "df['Status'] = df['Log2FC'].apply(\n"
                            "    lambda fc: 'UP' if fc > 1 else ('DOWN' if fc < -1 else 'unchanged')\n"
                            ")\n\n"
                            "print(df.to_string(index=False))"
                        ),
                        "note": "`.apply(lambda ...)` applies a function to every value in a column — very powerful for creating new columns.",
                    },
                ],
            },
            {
                "heading": "3. GroupBy and Aggregation",
                "content": (
                    "GroupBy follows the **split-apply-combine** pattern:\n"
                    "1. **Split** data into groups (e.g. by tissue)\n"
                    "2. **Apply** a function (e.g. mean expression)\n"
                    "3. **Combine** results into a new table\n\n"
                    "```python\ndf.groupby('Tissue')['Expression'].mean()\ndf.groupby('Tissue').agg({'Expression': ['mean', 'max', 'count']})\ndf.groupby('Tissue').size()   # rows per group\n```"
                ),
                "examples": [
                    {
                        "title": "Expression summary by tissue",
                        "code": (
                            "import pandas as pd\n\n"
                            "df = pd.DataFrame({\n"
                            "    'Gene':       ['BRCA1','TP53','EGFR','KRAS','MYC','RB1','PTEN','APC'],\n"
                            "    'Tissue':     ['Lung','Liver','Lung','Liver','Brain','Liver','Lung','Brain'],\n"
                            "    'Expression': [120, 340, 85, 210, 890, 45, 320, 150],\n"
                            "})\n\n"
                            "summary = df.groupby('Tissue')['Expression'].agg(['mean','max','count'])\n"
                            "summary.columns = ['Mean Expression', 'Max Expression', 'Gene Count']\n"
                            "summary = summary.sort_values('Mean Expression', ascending=False)\n"
                            "print(summary.round(1))"
                        ),
                        "note": "GroupBy is the pandas equivalent of Excel's PivotTable — used constantly in -omics analysis.",
                    },
                    {
                        "title": "Sorting a DEG results table",
                        "code": (
                            "import pandas as pd\n\n"
                            "df = pd.DataFrame({\n"
                            "    'Gene':   ['BRCA1','TP53','EGFR','KRAS','MYC','RB1'],\n"
                            "    'Log2FC': [-2.1, 2.8, 1.6, 2.3, 4.1, -3.4],\n"
                            "    'Padj':   [0.001, 0.0001, 0.03, 0.002, 1e-6, 0.0005],\n"
                            "})\n\n"
                            "# Sort by adjusted p-value (most significant first)\n"
                            "df_sorted = df.sort_values('Padj')\n"
                            "print('Top differentially expressed genes:')\n"
                            "print(df_sorted.to_string(index=False))\n\n"
                            "sig = df[df['Padj'] < 0.05]\n"
                            "print(f'\\nSignificant DEGs: {len(sig)}')"
                        ),
                        "note": "This is the standard DEG results table workflow used after DESeq2 or edgeR output.",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**Official Documentation**\n\n"
                    "- [Pandas 10-minute guide](https://pandas.pydata.org/docs/user_guide/10min.html) — "
                    "fastest way to learn pandas; the official starting point\n"
                    "- [Pandas User Guide](https://pandas.pydata.org/docs/user_guide/index.html) — "
                    "indexing, merging, groupby, time series, missing data\n"
                    "- [Pandas cheat sheet (PDF)](https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf)\n\n"
                    "**Books**\n\n"
                    "- *Python for Data Analysis* by Wes McKinney (O'Reilly, 3rd ed. 2022) — "
                    "written by the creator of pandas. Free online at [wesmckinney.com/book](https://wesmckinney.com/book/)\n\n"
                    "**Real Biology Datasets to Practice With**\n\n"
                    "- [GDC / TCGA portal](https://portal.gdc.cancer.gov) — "
                    "cancer genomics data downloadable as TSV/CSV; ideal for pandas practice\n"
                    "- [GTEx portal](https://gtexportal.org) — "
                    "gene expression across 54 human tissues as a pandas-ready TSV file\n"
                    "- [Ensembl BioMart](https://www.ensembl.org/biomart) — "
                    "export gene coordinates, descriptions, GO terms directly as CSV\n\n"
                    "**Key Paper**\n\n"
                    "- McKinney W (2010) Data structures for statistical computing in Python. "
                    "*Proc. 9th Python in Science Conf.* "
                    "[doi:10.25080/Majora-92bf1922-00a](https://doi.org/10.25080/Majora-92bf1922-00a)"
                ),
                "examples": [],
            },
        ],
    },

    # ══════════════════════════════════════════════════════════════════════
    "m9": {
        "intro": (
            "**Genome-Wide Association Studies (GWAS)** identify which genetic variants — "
            "Single Nucleotide Polymorphisms (SNPs) — are statistically associated with a trait.\n\n"
            "Our case study: **lactose intolerance**. "
            "The ability to digest milk as an adult (*lactase persistence*) is controlled by "
            "variants near the **LCT gene** on chromosome 2. "
            "This trait varies strongly by ancestry — ~95% of Northern Europeans carry "
            "the persistence allele, compared to ~20% in East Asians.\n\n"
            "In this module we use everything we have learned — pandas, NumPy, loops, conditionals, "
            "functions — to analyse simulated GWAS data."
        ),
        "sections": [
            {
                "heading": "1. What is a SNP and How is GWAS Done?",
                "content": (
                    "A **SNP** (Single Nucleotide Polymorphism) is a position in the genome where "
                    "at least 1% of the population carries a different base than the reference.\n\n"
                    "**GWAS workflow:**\n"
                    "1. Genotype thousands of individuals at ~1 million SNPs (using a SNP array or sequencing)\n"
                    "2. For each SNP, test whether carriers of the minor allele differ in the phenotype\n"
                    "3. Calculate a **p-value** for each association test\n"
                    "4. Plot as a **Manhattan plot** (−log10(p) on y-axis, position on x-axis)\n"
                    "5. SNPs above the **5×10⁻⁸ threshold** are genome-wide significant\n\n"
                    "The threshold is very strict because you test ~1 million SNPs — "
                    "the **Bonferroni correction** divides 0.05 by 1,000,000 = 5×10⁻⁸.\n\n"
                    "**For lactose intolerance**, the lead SNP is **rs4988235** upstream of the LCT gene. "
                    "The C allele at this position maintains high lactase expression into adulthood."
                ),
                "examples": [
                    {
                        "title": "Simulate a mini GWAS dataset",
                        "code": (
                            "import pandas as pd\n"
                            "import numpy as np\n\n"
                            "np.random.seed(42)\n"
                            "n = 200\n\n"
                            "# Simulate genotypes for rs4988235 (C = persistence allele)\n"
                            "genotypes = np.random.choice(['CC','CT','TT'], n, p=[0.16, 0.48, 0.36])\n\n"
                            "# Simulate H2 breath test (ppm) -- lower in CC/CT carriers\n"
                            "h2 = []\n"
                            "for g in genotypes:\n"
                            "    base = 8 if g == 'CC' else (15 if g == 'CT' else 35)\n"
                            "    h2.append(max(0, base + np.random.normal(0, 5)))\n\n"
                            "df = pd.DataFrame({'Genotype': genotypes, 'H2_ppm': h2})\n"
                            "df['Intolerant'] = df['H2_ppm'] > 20\n\n"
                            "print(df.groupby('Genotype')[['H2_ppm','Intolerant']].mean().round(2))"
                        ),
                        "note": "CC = homozygous persistent, CT = heterozygous, TT = homozygous intolerant.",
                    },
                ],
            },
            {
                "heading": "2. Phenotype Distribution and Summary Statistics",
                "content": (
                    "Before running any statistical test, always **explore your phenotype**:\n"
                    "- Is the distribution normal or skewed?\n"
                    "- What proportion of individuals are affected?\n"
                    "- Does it differ by sex, ancestry, or age?\n\n"
                    "For the hydrogen breath test:\n"
                    "- **<= 20 ppm H2**: lactase-persistent (tolerant)\n"
                    "- **> 20 ppm H2**: lactase-non-persistent (intolerant)"
                ),
                "examples": [
                    {
                        "title": "Phenotype summary by continent",
                        "code": (
                            "import pandas as pd\n\n"
                            "data = {\n"
                            "    'ID':        ['S01','S02','S03','S04','S05','S06','S07','S08'],\n"
                            "    'H2_ppm':    [5, 38, 12, 42, 8, 25, 7, 31],\n"
                            "    'Continent': ['Europe','Africa','Europe','Asia',\n"
                            "                  'Europe','Africa','Europe','Asia'],\n"
                            "}\n"
                            "df = pd.DataFrame(data)\n"
                            "df['Intolerant'] = df['H2_ppm'] > 20\n\n"
                            "summary = df.groupby('Continent').agg(\n"
                            "    N=('ID','count'),\n"
                            "    Mean_H2=('H2_ppm','mean'),\n"
                            "    Pct_Intolerant=('Intolerant','mean')\n"
                            ").round(2)\n"
                            "summary['Pct_Intolerant'] *= 100\n"
                            "print(summary)"
                        ),
                        "note": "Real GWAS studies show ~5-15% intolerance in Northern Europe vs 60-90% in East Asia.",
                    },
                ],
            },
            {
                "heading": "3. Allele Frequencies and the Manhattan Plot",
                "content": (
                    "**Allele frequency** is the proportion of chromosomes in a population carrying a given allele. "
                    "Each diploid individual has two copies of every chromosome, so:\n\n"
                    "```\nfreq_C = count_C / (2 * n_individuals)\n```\n\n"
                    "The **Manhattan plot** visualises all GWAS results at once:\n"
                    "- **x-axis**: genomic position (chromosome by chromosome)\n"
                    "- **y-axis**: −log10(p-value) — higher = more significant\n"
                    "- **horizontal red line**: genome-wide significance threshold = −log10(5×10⁻⁸) ≈ 7.3\n"
                    "- Each peak above the line is a candidate causal locus\n\n"
                    "The plot looks like the Manhattan skyline — hence the name."
                ),
                "examples": [
                    {
                        "title": "Calculate allele frequencies",
                        "code": (
                            "# rs4988235 genotypes in 12 individuals\n"
                            "genotypes = ['TT','TC','CC','TC','TT','CC','TC','TT','TC','CC','TT','TC']\n\n"
                            "all_alleles = ''.join(genotypes)\n"
                            "total = len(all_alleles)\n"
                            "t_count = all_alleles.count('T')\n"
                            "c_count = all_alleles.count('C')\n\n"
                            "print(f'Total alleles: {total}')\n"
                            "print(f'T (ancestral):   {t_count}  freq = {t_count/total:.1%}')\n"
                            "print(f'C (persistence): {c_count}  freq = {c_count/total:.1%}')\n\n"
                            "from collections import Counter\n"
                            "geno_counts = Counter(genotypes)\n"
                            "print('\\nGenotype frequencies:')\n"
                            "for g, n in sorted(geno_counts.items()):\n"
                            "    print(f'  {g}: {n}/{len(genotypes)} = {n/len(genotypes):.1%}')"
                        ),
                        "note": "Hardy-Weinberg equilibrium predicts genotype frequencies from allele frequencies — a key GWAS QC check.",
                    },
                    {
                        "title": "Prepare Manhattan plot data",
                        "code": (
                            "import pandas as pd\n"
                            "import math\n\n"
                            "# Simulated GWAS results near the LCT gene\n"
                            "results = pd.DataFrame({\n"
                            "    'SNP':  ['rs100','rs200','rs4988235','rs400','rs500',\n"
                            "             'rs600','rs700','rs800','rs900','rs1000'],\n"
                            "    'Chr':  [2]*10,\n"
                            "    'Pos':  [135000000 + i*50000 for i in range(10)],\n"
                            "    'P':    [0.4, 0.12, 1.2e-9, 3.1e-8, 0.06,\n"
                            "             0.33, 0.89, 0.02, 0.14, 0.55],\n"
                            "})\n\n"
                            "results['neg_log_p'] = results['P'].apply(lambda p: -math.log10(p))\n"
                            "results['Significant'] = results['P'] < 5e-8\n\n"
                            "sig = results[results['Significant']]\n"
                            "print('Genome-wide significant SNPs:')\n"
                            "print(sig[['SNP','P','neg_log_p']].to_string(index=False))"
                        ),
                        "note": "The lead SNP rs4988235 reaches p=1.2e-9 -- well above the genome-wide threshold of 5e-8.",
                    },
                ],
            },
            {
                "heading": "Further Reading",
                "content": (
                    "**GWAS Databases**\n\n"
                    "- [GWAS Catalog (EBI)](https://www.ebi.ac.uk/gwas/) — "
                    "browse all published GWAS associations; search **rs4988235** to see real lactase results\n"
                    "- [dbSNP (NCBI)](https://www.ncbi.nlm.nih.gov/snp/) — "
                    "look up any SNP by rsID; includes allele frequencies, clinical significance, nearby genes\n"
                    "- [OpenGWAS / MR-Base](https://gwas.mrcieu.ac.uk) — "
                    "thousands of GWAS summary statistics for Mendelian randomisation\n\n"
                    "**Visualisation & Annotation Tools**\n\n"
                    "- [LocusZoom](https://locuszoom.org) — "
                    "create publication-quality regional association plots from summary statistics\n"
                    "- [FUMA GWAS](https://fuma.ctglab.nl) — "
                    "functional annotation of GWAS hits: genes, tissues, eQTLs\n\n"
                    "**Key Papers**\n\n"
                    "- Wellcome Trust Case Control Consortium (2007) Genome-wide association study of 14,000 cases. "
                    "*Nature* 447:661–678. "
                    "[doi:10.1038/nature05911](https://doi.org/10.1038/nature05911) — the landmark GWAS paper\n"
                    "- Enattah NS *et al.* (2002) Identification of a variant associated with adult-type hypolactasia. "
                    "*Nat Genet* 30:233–237. "
                    "[doi:10.1038/ng826](https://doi.org/10.1038/ng826) — the rs4988235 / LCT lactase paper\n"
                    "- Purcell S *et al.* (2007) PLINK: a tool set for whole-genome association. "
                    "*Am J Hum Genet* 81:559–575. "
                    "[doi:10.1086/519795](https://doi.org/10.1086/519795) — the standard GWAS analysis software\n\n"
                    "**Statistics Background**\n\n"
                    "- [StatQuest GWAS playlist (YouTube)](https://www.youtube.com/playlist?list=PLblh5JKOoLUJo2Q6xK4tZElbIvAACEykp) — "
                    "clear visual explanations of p-values, chi-square, Manhattan plots\n"
                    "- [SciPy stats module](https://docs.scipy.org/doc/scipy/reference/stats.html) — "
                    "`chi2_contingency`, `ttest_ind`, `mannwhitneyu` for GWAS statistics in Python"
                ),
                "examples": [],
            },
        ],
    },
}
