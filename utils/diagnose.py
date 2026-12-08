"""
Rule-based diagnosis for BioBot — no AI involved, so it is always accurate and always available.

It reads the *real* traceback, the student's code and the output and produces plain-English
sections: what happened, did-you-mean suggestions (from difflib), how to fix, and for wrong
answers an exact comparison with what the task needs.

diagnose(...) -> list of (SECTION TITLE, body) ; titles are keys of utils.ai_tutor.SECTIONS.
"""
import ast
import builtins
import difflib
import keyword
import os
import re

_DATASET_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "datasets")

_MEANING = {
    "NameError": "Python met a name it does not know: a variable or function that was never created, or one spelled differently from the one you created.",
    "UnboundLocalError": "A variable inside a function was used before it was given a value.",
    "SyntaxError": "Python could not read this line. Something is missing or in the wrong place, such as a bracket, a quote or a colon.",
    "IndentationError": "Python uses the spaces at the start of a line to decide which lines belong together, and the spacing here is not what it expects.",
    "TabError": "Tabs and spaces are mixed in the indentation. Use 4 spaces everywhere.",
    "TypeError": "A value was used in a way its type does not allow, for example adding text to a number.",
    "ValueError": "The value has the right type but is not acceptable here, for example turning the text 'abc' into a number.",
    "IndexError": "You asked for a position that does not exist in the list or string.",
    "KeyError": "You asked for a key (or column name) that is not there.",
    "AttributeError": "You asked an object for a method or property it does not have.",
    "ZeroDivisionError": "Dividing by zero is impossible, so Python stops.",
    "FileNotFoundError": "Python could not find a file with that name in the working folder.",
    "ModuleNotFoundError": "Python could not find that package.",
    "ImportError": "Python could not import that name from the package.",
    "TimeoutError": "The code ran for too long. This usually means an infinite loop.",
    "AssertionError": "A check written in the code (an assert statement) failed.",
    "RuntimeError": "Something went wrong while the program was running.",
    "RecursionError": "A function kept calling itself without ever stopping.",
    "MemoryError": "The code tried to use more memory than is available.",
    "OverflowError": "A number became too large to handle.",
    "StopIteration": "Python ran out of items while reading from an iterator.",
}


# ── helpers ───────────────────────────────────────────────────────────────────

def _bt(x) -> str:
    return f"`{x}`"


def _facts(code: str, error: str) -> dict:
    lines = [ln for ln in (error or "").strip().splitlines() if ln.strip()]
    last = lines[-1] if lines else ""
    etype, _, emsg = last.partition(":")
    line_no = None
    for m in re.finditer(r'File "<student_code>", line (\d+)', error or ""):
        line_no = int(m.group(1))
    cl = code.splitlines()
    text = cl[line_no - 1].strip() if line_no and 0 < line_no <= len(cl) else ""
    return {"type": etype.strip(), "msg": emsg.strip(), "line": line_no, "text": text}


def _known_names(code: str):
    names = set(dir(builtins)) | {"np", "pd", "plt", "sns", "xr", "math", "random", "os"}
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return names
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            names.add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.add(node.name)
            if isinstance(node, ast.FunctionDef):
                names.update(a.arg for a in node.args.args)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for a in node.names:
                names.add((a.asname or a.name).split(".")[0])
    return names


def _string_literals(code: str):
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return []
    return [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)]


def _close(word, options, cutoff=0.6):
    m = difflib.get_close_matches(word, [o for o in options if o != word], n=1, cutoff=cutoff)
    return m[0] if m else None


def _bracket_problem(code: str):
    """Find an unclosed/unmatched bracket or quote. Returns a plain-English finding or None."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack, i, line = [], 0, 1
    n = len(code)
    while i < n:
        c = code[i]
        if c == "\n":
            line += 1
        elif c == "#":
            while i < n and code[i] != "\n":
                i += 1
            continue
        elif c in "\"'":
            q = code[i:i + 3] if code[i:i + 3] in ('"""', "'''") else c
            start = line
            i += len(q)
            while i < n and not code.startswith(q, i):
                if code[i] == "\\":
                    i += 1
                if i < n and code[i] == "\n":
                    line += 1
                    if len(q) == 1:                 # single-quoted strings cannot span lines
                        return f"The quote {_bt(q)} opened on line {start} is never closed."
                i += 1
            if i >= n:
                return f"The quote {_bt(q)} opened on line {start} is never closed."
            i += len(q)
            continue
        elif c in "([{":
            stack.append((c, line))
        elif c in ")]}":
            if not stack or stack[-1][0] != pairs[c]:
                return f"There is a closing {_bt(c)} on line {line} with no matching opening bracket."
            stack.pop()
        i += 1
    if stack:
        c, ln = stack[-1]
        close = {"(": ")", "[": "]", "{": "}"}[c]
        return f"The {_bt(c)} opened on line {ln} is never closed. Add the missing {_bt(close)}."
    return None


_BLOCK_START = re.compile(r"^\s*(if|elif|else|for|while|def|class|try|except|finally|with)\b")


def _colon_problem(code: str, line_no):
    cl = code.splitlines()
    targets = [line_no] if line_no else range(1, len(cl) + 1)
    for ln in targets:
        if not ln or ln > len(cl):
            continue
        t = cl[ln - 1].split("#")[0].rstrip()
        if _BLOCK_START.match(t) and not t.endswith((":", ",", "(", "[", "{", "\\")):
            kw = _BLOCK_START.match(t).group(1)
            return f"Line {ln} starts with {_bt(kw)} but does not end with a colon {_bt(':')}."
    return None


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9.\-]", "", s.lower())


# ── error diagnosis ───────────────────────────────────────────────────────────

def _diagnose_error(code, error):
    f = _facts(code, error)
    et, msg, ln, text = f["type"], f["msg"], f["line"], f["text"]
    secs = []
    where = f" on **line {ln}**: {_bt(text)}" if ln and text else (f" on line {ln}" if ln else "")
    meaning = _MEANING.get(et, "Python stopped because something in the code could not be carried out.")
    secs.append(("WHAT HAPPENED", f"Python stopped{where}.\n"
                 f"The error type is **{et or 'Error'}**" + (f": {_bt(msg)}" if msg else "") + f"\n{meaning}"))

    fix, dym = [], None

    if et in ("NameError", "UnboundLocalError"):
        m = re.search(r"name '([^']+)'", msg) or re.search(r"variable '([^']+)'", msg)
        name = m.group(1) if m else ""
        if name:
            guess = _close(name, _known_names(code), 0.7)
            if guess:
                dym = f"{_bt(name)} is not defined, but {_bt(guess)} is. Did you mean {_bt(guess)}?"
            if guess:
                fix.insert(0, f"Replace {_bt(name)} with {_bt(guess)} (a spelling slip).")
            if name[:1].isupper() or name.lower() in ("hello", "world", "atg", "dna"):
                fix.append(f"If {_bt(name)} is meant to be text, put it in quotes: {_bt(chr(34) + name + chr(34))}.")
            fix.append(f"If {_bt(name)} is a variable, give it a value on an earlier line before you use it.")
        fix.append("Check the spelling and the capital letters. Python treats `dna` and `DNA` as different names.")
        fix.append("For a package such as `np`, make sure you have `import numpy as np` at the top.")

    elif et in ("SyntaxError", "IndentationError", "TabError"):
        low = msg.lower()
        found = _bracket_problem(code)
        if "indent" in low or et in ("IndentationError", "TabError"):
            if "expected an indented block" in low:
                fix.append(f"The line after a colon must be indented. Add 4 spaces at the start of line {ln}." if ln
                           else "The line after a colon must be indented by 4 spaces.")
            elif "unexpected indent" in low:
                fix.append(f"Line {ln} is indented but nothing above it opens a block. Remove the extra spaces." if ln
                           else "Remove the extra spaces at the start of the line.")
            elif "unindent" in low:
                fix.append("The spacing of this line does not match the lines above it. Use exactly 4 spaces per level.")
            else:
                fix.append("Use exactly 4 spaces for every indented line, and do not mix tabs and spaces.")
        else:
            colon = _colon_problem(code, ln) if ("expected ':'" in low or "invalid syntax" in low) else None
            if found:
                fix.append(found)
            if colon:
                fix.append(colon)
            if "unterminated string" in low or "eol while scanning" in low:
                fix.append(f"A string on line {ln or '?'} is missing its closing quote. Every opening quote needs a matching closing quote of the same kind.")
            if "forgot a comma" in low:
                fix.append("Two items next to each other need a comma between them.")
            if "was never closed" in low and not found:
                fix.append("A bracket is opened but never closed. Count your opening and closing brackets.")
            if "unmatched" in low and not found:
                fix.append("There is one closing bracket too many. Remove it or add the matching opening bracket.")
            if "cannot assign to" in low:
                fix.append("The left side of `=` must be a variable name, such as `my_dna = \"ATG\"`.")
            if text and re.fullmatch(r"[A-Za-z' ,?!.]+", text) and " " in text and not keyword.iskeyword(text.split()[0]):
                fix.append("This line looks like ordinary words. Python only understands code, such as `print(\"some text\")`.")
                fix.append("BioBot reviews code you write: type your attempt in the editor, then click **Run** or **Submit**.")
            if not fix:
                fix.append("Read the line shown above slowly. Check every bracket, quote and colon, and that it is written as valid Python, such as `name = value` or `print(...)`.")
                fix.append("Text must be inside quotes, and each line should be one complete instruction.")

    elif et == "TypeError":
        low = msg.lower()
        if "can only concatenate str" in low or "must be str" in low or ("unsupported operand" in low and "str" in low):
            fix.append("You are mixing text and numbers with `+`. Convert the number first with `str(...)`, or use a comma inside `print(...)`, or use an f-string.")
        elif "not callable" in low:
            fix.append("You put `( )` after something that is not a function. A variable may have the same name as a function: rename the variable.")
        elif "positional argument" in low:
            fix.append("The function was called with a different number of arguments from the number in its `def` line. Count them.")
        elif "not subscriptable" in low:
            fix.append("You used `[ ]` on something that cannot be indexed. Check which kind of value the variable holds.")
        elif "not iterable" in low:
            fix.append("A loop or function needs a list, string or range, but got a single value (for example a number).")
        elif "unsupported operand" in low:
            fix.append("The two values have types that cannot be combined with this operator. Check each value's type with `type(...)`.")
        else:
            fix.append("A value is being used in a way its type does not allow. Check the types with `type(...)`.")

    elif et == "ValueError":
        if "invalid literal" in msg:
            fix.append("The text is not a whole number (or a decimal number), so `int()`/`float()` cannot convert it. Check the characters in it.")
        elif "not enough values" in msg or "too many values" in msg:
            fix.append("The number of variables on the left does not equal the number of values on the right.")
        elif "cannot reshape" in msg:
            fix.append("`reshape` needs rows x columns to equal the total number of items. Print `arr.size` and check that your new shape multiplies to that number (use -1 for one dimension to let NumPy work it out).")
        elif "could not be broadcast" in msg or "operands could not" in msg:
            fix.append("The two arrays have shapes that do not line up. Print `a.shape` and `b.shape`: for element-wise maths the shapes must match, or one of them must be 1 along a dimension.")
        elif any(k in msg.lower() for k in ("same length", "does not match length", "different lengths", "conflicting sizes")):
            fix.append("The columns or arrays you combine have different lengths. Print `len(...)` of each one: they must all be equal.")
        elif "truth value of an array" in msg or "truth value of a series" in msg.lower() or "truth value of a dataframe" in msg.lower():
            fix.append("An array or column holds many True/False values, but `if`/`and`/`or` needs one. Use `&` and `|` (with each condition in brackets), or `.any()` / `.all()`.")
        elif "could not convert string to float" in msg:
            fix.append("A text value that is not a number is being used in maths. Check the column or list for words such as 'NA' or empty entries.")
        elif "not in list" in msg or "not found in axis" in msg:
            fix.append("The name does not exist in the data. Print `df.columns` (or the list) and copy the spelling and capital letters exactly.")
        elif "not a valid dimension" in msg or "dimensions" in msg and "not found" in msg or "does not have dimension" in msg:
            fix.append("That dimension name does not exist. Print `ds.dims` (or `da.dims`) and use one of the names it lists, spelled exactly.")
        else:
            fix.append("The function received a value of the right kind but a wrong content. Check the value you pass in.")

    elif et == "IndexError" and ("too many indices" in msg or "out of bounds for axis" in msg):
        fix.append("You used an index that is outside the array. Print `arr.shape`: a 2-D array needs two indices `arr[row, col]`, and each index must be smaller than that dimension's size (counting from 0).")

    elif et == "IndexError":
        fix.append("Python counts from 0, so a list with 3 items has positions 0, 1 and 2. The last position is `len(x) - 1`.")
        fix.append("Print `len(...)` of the list or string to see how many items it really has.")

    elif et == "KeyError":
        m = re.search(r"KeyError: (.+)", error or "")
        key = (m.group(1).strip().strip("'\"") if m else msg.strip("'\""))
        lits = [x for x in _string_literals(code) if x != key and len(x) < 40]
        guess = _close(key, lits, 0.5)
        if guess:
            dym = f"There is no key or column {_bt(key)}. Did you mean {_bt(guess)}, which appears in your code?"
        if "not all values found in index" in (error or ""):
            fix.append("That label does not exist in the coordinate. Print `da.x.values` (use your coordinate name) to see the labels that exist, and pick one of them.")
        fix.append(f"Check the spelling and capital letters of {_bt(key)}. Keys and column names must match exactly.")
        fix.append("For a dictionary, `my_dict.keys()` lists the keys; for a DataFrame, `df.columns` lists the columns.")
        fix.append("For xarray, `ds.data_vars` lists the variables and `ds.coords` the coordinates. With `.sel(...)`, the label must exist in that coordinate.")

    elif et == "AttributeError":
        m = re.search(r"'(\w+)' object has no attribute '(\w+)'", msg)
        if m:
            typ, attr = m.group(1), m.group(2)
            tp = getattr(builtins, typ, None)
            guess = _close(attr, [a for a in dir(tp) if not a.startswith("_")], 0.6) if isinstance(tp, type) else None
            if guess:
                dym = f"A {typ} has no {_bt(attr)}. Did you mean {_bt(guess)}?"
            fix.append(f"A {_bt(typ)} value does not have {_bt(attr)}. Check the spelling and that the variable holds the kind of value you expect.")
        else:
            fix.append("Check the spelling of the method or property, and what kind of value the variable holds.")

    elif et == "ZeroDivisionError":
        fix.append("Find the number you divide by and check why it is 0 (an empty sequence or an unset counter is common).")
        fix.append("Guard the division, for example `if length > 0:` before dividing by `length`.")

    elif et == "FileNotFoundError":
        m = re.search(r"No such file or directory: ['\"](.+?)['\"]", msg)
        name = m.group(1) if m else ""
        files = sorted(os.listdir(_DATASET_DIR)) if os.path.isdir(_DATASET_DIR) else []
        guess = _close(name, files, 0.6) if name else None
        if guess:
            dym = f"There is no file {_bt(name)}. Did you mean {_bt(guess)}?"
        fix.append("Check the file name: spelling, capital letters and the extension (such as `.fasta`) must match exactly.")
        fix.append("Files you create with `open(..., 'w')` only exist after that line has run.")

    elif et in ("ModuleNotFoundError", "ImportError"):
        m = re.search(r"No module named '([\w.]+)'", msg)
        name = m.group(1).split(".")[0] if m else ""
        guess = _close(name, ["numpy", "pandas", "math", "random", "os", "seaborn", "matplotlib", "xarray", "scipy", "sklearn", "io", "re", "collections"], 0.6) if name else None
        if guess:
            dym = f"There is no package {_bt(name)}. Did you mean {_bt(guess)}?"
        fix.append("Check the spelling of the package name. Only packages used in this course are available here.")

    elif et == "TimeoutError" or "took longer" in (error or ""):
        fix.append("Look at your `while` loop: something inside it must change so the condition eventually becomes False (for example `i = i + 1`).")

    elif et == "RuntimeError" and "input()" in msg:
        fix.append("`input()` is switched off here. Put the value in a variable instead, such as `age = 16`.")

    elif et == "AssertionError":
        fix.append("An `assert` line in the code failed, so its condition was not true. Check the values it tests.")

    if not fix:
        fix.append("Read the error message and the line it points to, then check spelling, capital letters, brackets and quotes.")

    if dym:
        secs.append(("DID YOU MEAN", dym))
    secs.append(("HOW TO FIX", "\n".join(f"- {x}" for x in fix)))
    secs.append(("TRY THIS", "Make one change, click **Run**, and read the new message. Each message tells you something new." if ln is None
                 else f"Look at line {ln} first, make one change, click **Run**, and read the new message."))
    return secs


# ── wrong output diagnosis ────────────────────────────────────────────────────

def _numbers(s: str):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s or "")]


def _diagnose_wrong(code, output, expected_output, check_type, expected_description, hints):
    out = (output or "").strip()
    secs = []
    shown = [ln for ln in out.splitlines() if ln.strip()][:6]
    if shown:
        secs.append(("WHAT YOUR CODE PRINTED", "\n".join(f"- {_bt(ln[:160])}" for ln in shown)))
    else:
        code_has_print = bool(re.search(r"\bprint\s*\(", code))
        only_comments = all((not ln.strip()) or ln.strip().startswith("#") for ln in code.splitlines())
        if only_comments:
            msg = "Your code has only comments so far. Comments are ignored by Python, so nothing ran."
        elif not code_has_print:
            msg = "Your code ran without errors but printed nothing. Use `print(...)` to show the result."
        else:
            msg = "Your code ran but printed nothing. Check that the `print(...)` line is actually reached."
        secs.append(("WHAT YOUR CODE PRINTED", msg))

    need = []
    if expected_description:
        need.append(expected_description[0].upper() + expected_description[1:])
    eo = (expected_output or "").strip()
    if eo and check_type == "exact":
        need.append(f"The output must be exactly {_bt(eo)}.")
    elif eo and check_type == "contains":
        need.append(f"The output must contain {_bt(eo)}.")
    elif eo and check_type == "number":
        need.append(f"The output must include the number {_bt(eo)} (a tiny rounding difference is fine).")
    if need:
        secs.append(("WHAT THE TASK NEEDS", "\n".join(f"- {x}" for x in need)))

    gap = []
    if eo and out:
        if check_type in ("exact", "contains") and _norm(eo) and _norm(eo) in _norm(out):
            gap.append("The right characters are there, but the capital letters, spaces or punctuation differ. Compare your output with the expected text character by character.")
        elif check_type == "number":
            nums, target = _numbers(out), _numbers(eo)
            if target and nums:
                best = min(nums, key=lambda v: abs(v - target[0]))
                if abs(best - target[0]) <= max(1.0, abs(target[0]) * 0.05):
                    gap.append(f"Your closest number is {_bt(best)}, which is near {_bt(eo)} but not equal. Check the formula, the rounding and the units.")
                else:
                    gap.append(f"The numbers in your output ({', '.join(_bt(n) for n in nums[:4])}) are not {_bt(eo)}. Re-check the calculation step by step.")
            elif not nums:
                gap.append("Your output contains no number. Print the calculated value.")
        else:
            close = difflib.SequenceMatcher(None, _norm(out), _norm(eo)).ratio()
            if close >= 0.6:
                gap.append("You are close. Compare your output with the expected text and find the small difference.")
    if gap:
        secs.append(("WHAT IS DIFFERENT", "\n".join(f"- {x}" for x in gap)))
    if hints:
        secs.append(("HINT", hints[0]))
    return secs


# ── public ────────────────────────────────────────────────────────────────────

def diagnose(*, code, output, error, is_correct, expected_output="", check_type="contains",
             expected_description="", hints=None):
    """Return [(SECTION TITLE, body)] describing the attempt. Always accurate (rule-based)."""
    if error:
        return _diagnose_error(code, error)
    if is_correct:
        return [("RESULT", "Correct! Your output matches what the task asks for.")]
    return _diagnose_wrong(code, output, expected_output, check_type, expected_description, hints or [])
