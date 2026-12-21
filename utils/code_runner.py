"""Safe code execution with output capture and timeout."""
import os
import shutil
import subprocess
import sys
import tempfile


_WRAPPER = r"""
import builtins, sys
def _disabled_input(prompt=""):
    raise RuntimeError(
        "input() is disabled in this environment. "
        "Assign values directly to variables instead."
    )
builtins.input = _disabled_input
src = open(sys.argv[1], encoding="utf-8").read()
_g = {"__name__": "__main__"}
try:
    exec(compile(src, "<student_code>", "exec"), _g)
finally:
    # Save any matplotlib/seaborn figures the student drew so the app can show them
    if "matplotlib.pyplot" in sys.modules:
        import os
        _plt = sys.modules["matplotlib.pyplot"]
        _os_dir = os.path.join(os.path.dirname(sys.argv[1]), "_figs")
        os.makedirs(_os_dir, exist_ok=True)
        for _i, _n in enumerate(_plt.get_fignums()[:6]):
            try:
                _plt.figure(_n).savefig(os.path.join(_os_dir, f"fig{_i}.png"), dpi=110, bbox_inches="tight")
            except Exception:
                pass
"""

DATASET_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "datasets")


def _limits():
    """Applied in the child process only (Linux/macOS)."""
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (3 * 1024**3, 3 * 1024**3))
        resource.setrlimit(resource.RLIMIT_CPU, (15, 15))
        resource.setrlimit(resource.RLIMIT_FSIZE, (5 * 1024 * 1024, 5 * 1024 * 1024))
    except Exception:
        pass


def run_code(code: str, timeout: int = 20, extra_context: dict = None) -> dict:
    """
    Execute student Python code in its OWN subprocess so that concurrent
    students never share stdout, globals or CPU-hogging loops.
    Returns a dict with: success, output, error, locals (always empty).
    """
    result = {"success": False, "output": "", "error": "", "locals": {}, "images": []}

    with tempfile.TemporaryDirectory(prefix="py4bio_") as tmp:
        # Make the course datasets (FASTA, CSV, ...) available in the working folder
        if os.path.isdir(DATASET_DIR):
            for name in os.listdir(DATASET_DIR):
                src = os.path.join(DATASET_DIR, name)
                if os.path.isfile(src):
                    shutil.copy(src, os.path.join(tmp, name))
        code_path = os.path.join(tmp, "student.py")
        with open(code_path, "w", encoding="utf-8") as f:
            f.write(code or "")

        env = {k: v for k, v in os.environ.items()
               if not any(x in k.upper() for x in ("KEY", "TOKEN", "SECRET", "PASSWORD"))}
        env["PYTHONIOENCODING"] = "utf-8"
        env["MPLBACKEND"] = "Agg"
        for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
            env[v] = "1"

        try:
            proc = subprocess.run(
                [sys.executable, "-c", _WRAPPER, code_path],
                capture_output=True, text=True, timeout=timeout,
                cwd=tmp, env=env,
                preexec_fn=_limits if os.name == "posix" else None,
            )
        except subprocess.TimeoutExpired as e:
            result["output"] = (e.stdout or "") if isinstance(e.stdout, str) else ""
            result["error"] = (
                f"TimeoutError: Your code took longer than {timeout} seconds. "
                "Check for infinite loops (e.g. a while loop that never stops)."
            )
            return result

        figdir = os.path.join(tmp, "_figs")
        if os.path.isdir(figdir):
            for fn in sorted(os.listdir(figdir)):
                with open(os.path.join(figdir, fn), "rb") as f:
                    result["images"].append(f.read())

    result["output"] = proc.stdout
    if proc.returncode == 0:
        result["success"] = True
        # Warnings on stderr (e.g. matplotlib's plt.show() note) are not student errors
    else:
        err = proc.stderr
        if "MemoryError" in err:
            err += "\nYour code used too much memory."
        result["error"] = err or f"Process exited with code {proc.returncode}"
    return result


def friendly_error(error: str) -> str:
    """Convert a raw Python traceback into a student-friendly explanation."""
    if not error:
        return ""
    if "TimeoutError" in error:
        return (
            "⏱️ **Timeout** — Your code ran for too long.\n\n"
            "This usually means an **infinite loop** — a `while` loop whose condition never becomes False.\n"
            "Check that you are incrementing your counter inside the loop."
        )
    if "IndentationError" in error:
        return (
            "📐 **IndentationError** — Python is strict about spacing.\n\n"
            "Every line inside an `if`, `for`, `while`, `def` or `try` block must be indented by "
            "**exactly 4 spaces**. Make sure you haven't mixed tabs and spaces."
        )
    if "SyntaxError" in error:
        if "unterminated string" in error or "EOL while scanning string" in error:
            return (
                "🔤 **SyntaxError: Unterminated string** — You opened a quote but never closed it.\n\n"
                "Every string needs a matching closing quote:\n"
                "- `\"Hello\"` ✓\n- `'World'` ✓\n- `\"Hello` ✗ (missing closing `\"`)"
            )
        return (
            "🔤 **SyntaxError** — Python cannot understand your code.\n\n"
            "Common causes:\n"
            "- Missing `:` at the end of `if`, `for`, `def`, `while`\n"
            "- Mismatched brackets — every `(` needs a `)`, every `[` needs a `]`\n"
            "- Forgotten quotes around a string\n"
            "- Using `=` instead of `==` inside a condition"
        )
    if "NameError" in error:
        # Extract the variable name
        import re
        m = re.search(r"name '(\w+)' is not defined", error)
        name = f"`{m.group(1)}`" if m else "a variable or function"
        return (
            f"🔍 **NameError** — Python cannot find {name}.\n\n"
            "This means you're using something that hasn't been defined yet. Check:\n"
            "- Did you **spell it correctly**? Python is case-sensitive (`my_dna` ≠ `My_DNA`)\n"
            "- Did you **assign it** before using it?\n"
            "- Did you **import** the module? (e.g. `import math` before `math.sqrt()`)"
        )
    if "TypeError" in error:
        if "can only concatenate str" in error or "must be str, not" in error:
            return (
                "🔢 **TypeError: Cannot mix strings and numbers.**\n\n"
                "You are trying to join a string and a number with `+`. Convert the number first:\n"
                "```python\nprint(\"Length: \" + str(len(seq)))   # ✓\nprint(\"Length:\", len(seq))          # ✓ (easier)\n```"
            )
        return (
            "🔢 **TypeError** — You're using a value in the wrong way.\n\n"
            "Common causes:\n"
            "- Calling a method on the wrong type (e.g. `.upper()` on a number)\n"
            "- Passing the wrong number of arguments to a function\n"
            "- Mixing strings and numbers without converting"
        )
    if "ZeroDivisionError" in error:
        return (
            "➗ **ZeroDivisionError** — You're dividing by zero.\n\n"
            "Check your denominator. If calculating GC content, make sure your sequence isn't empty:\n"
            "```python\nif len(seq) > 0:\n    gc = (seq.count('G') + seq.count('C')) / len(seq) * 100\n```"
        )
    if "IndexError" in error:
        return (
            "📋 **IndexError** — You're trying to access a position that doesn't exist.\n\n"
            "Remember:\n"
            "- Python counts from **0**, so a list with 3 items has indices 0, 1, 2 — not 3\n"
            "- Check that your index is within `range(len(my_list))`"
        )
    if "KeyError" in error:
        import re
        m = re.search(r"KeyError: (.+)", error)
        key = m.group(1) if m else "the key"
        return (
            f"🗝️ **KeyError** — The key {key} doesn't exist in your dictionary.\n\n"
            "Check the spelling and capitalisation of your key, or use `.get()` for a safe lookup:\n"
            "```python\nvalue = my_dict.get('key', 'default')  # returns 'default' if not found\n```"
        )
    if "AttributeError" in error:
        import re
        m = re.search(r"'(\w+)' object has no attribute '(\w+)'", error)
        if m:
            return (
                f"🔧 **AttributeError** — `{m.group(2)}()` is not a method of `{m.group(1)}`.\n\n"
                "Check that you're calling the right method on the right type of data.\n"
                "For example, `.upper()` works on strings but not on integers."
            )
        return "🔧 **AttributeError** — You're calling a method that doesn't exist for this data type."
    if "FileNotFoundError" in error:
        return (
            "📁 **FileNotFoundError** — The file could not be found.\n\n"
            "Check the filename spelling and make sure the file is in the correct folder."
        )
    if "ModuleNotFoundError" in error or "ImportError" in error:
        import re
        m = re.search(r"No module named '([\w.]+)'", error)
        mod = m.group(1) if m else "the module"
        return (
            f"📦 **ModuleNotFoundError** — `{mod}` is not installed.\n\n"
            f"Install it with: `pip install {mod}`\n"
            "Or check that you spelled the import correctly."
        )
    # Generic fallback — just clean up the traceback
    lines = [l for l in error.strip().split("\n") if l.strip()]
    last = lines[-1] if lines else error
    return f"❌ **{last}**\n\nSee the full error above for the line number."


def check_answer(student_output: str, expected: str, check_type: str) -> bool:
    """
    Verify student output against expected.
    check_type: 'contains' | 'exact' | 'runs' | 'number'
    """
    if check_type == "runs":
        return True
    s_out = student_output.strip().lower()
    exp = expected.strip().lower()
    if check_type == "exact":
        return s_out == exp
    if check_type == "contains":
        return exp in s_out
    if check_type == "number":
        # Allow for slight floating point differences in printed numbers
        try:
            expected_num = float(exp)
            for token in s_out.replace(",", " ").split():
                try:
                    if abs(float(token) - expected_num) < 0.01:
                        return True
                except ValueError:
                    continue
        except ValueError:
            pass
        return False
    return False
