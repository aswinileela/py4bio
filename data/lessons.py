"""Py4Bio lessons: assembled from data/content/m1.py ... m10.py (mirrors the Colab course).

The Colab notebooks number sections globally (Module 6 starts at "10."). Here every
module is renumbered from its own number: chapters are N.1, N.2 ..., their sub-sections
N.1.1, N.1.2 ... and so on. Un-numbered headings are numbered too.
"""
import importlib
import re

_NUM_MODULES = 10
_NUM_RE = re.compile(r"^(\d+(?:\.\d+)*)\.?\s+(.*)$")
_SKIP = {"Further Reading", "Exercises"}

# Module 7's NumPy chapter has no chapter heading in the notebook (it lives in the intro).
_SYNTHETIC_CHAPTER = {
    "m7": {
        "heading": "13. NumPy",
        "content": (
            "NumPy is a popular Python package for storing arrays of numbers and performing "
            "computations on them. Not only does this often enable you to write more succinct "
            "code, it also makes the code faster, since most NumPy routines are implemented in "
            "C for speed. The sub-sections below walk through creating, indexing and computing "
            "with arrays."
        ),
        "examples": [],
    }
}


def _parse(heading):
    m = _NUM_RE.match(heading)
    if not m:
        return None, heading
    return m.group(1), m.group(2)


def _is_pointer(sec):
    """Short 'go to the exercise panel' sections left over from the notebooks."""
    return (sec["heading"].rstrip().endswith("Exercises") and not sec.get("examples")
            and len(sec["content"]) < 500 and "```" not in sec["content"])


def _exercise_summary(mod_no, exercises):
    lines = [f"Put what you have learned into practice. This module has **{len(exercises)} exercises**, "
             "each checked automatically:", ""]
    lines += [f"- **Ex {i}:** {e['title']}" for i, e in enumerate(exercises, 1)]
    return {"heading": "Exercises", "content": "\n".join(lines), "examples": []}


def _renumber(mod_no, lesson, exercises=()):
    sections = [s for s in lesson["sections"] if not _is_pointer(s)]
    mid = f"m{mod_no}"
    if mid in _SYNTHETIC_CHAPTER:
        sections.insert(0, dict(_SYNTHETIC_CHAPTER[mid]))

    parsed = [_parse(s["heading"]) if s["heading"] not in _SKIP else (None, s["heading"]) for s in sections]
    depths = [len(n.split(".")) for n, _ in parsed if n]
    dmin = min(depths) if depths else 1

    counters = []          # counters[rel] for each open level
    old_to_new = {}
    prev_rel = 0
    new_sections = []
    for sec, (num, title) in zip(sections, parsed):
        if sec["heading"] in _SKIP:
            new_sections.append(sec)
            continue
        rel = (len(num.split(".")) - dmin) if num else prev_rel
        rel = max(rel, 0)
        rel = min(rel, len(counters))          # cannot skip a level
        counters = counters[:rel + 1]
        if len(counters) <= rel:
            counters.append(0)
        counters[rel] += 1
        new_no = f"{mod_no}." + ".".join(str(c) for c in counters)
        if num:
            old_to_new[num] = new_no
        prev_rel = rel
        sec = dict(sec)
        sec["heading"] = f"{new_no} {title}"
        sec["_old_no"] = num
        new_sections.append(sec)

    # numbered headings inside section text (e.g. "### 13.2.1 Mastering Shape")
    inner = re.compile(r"^(#{2,6}) (\d+(?:\.\d+)+)\.?\s+(.*)$", re.M)
    for sec in new_sections:
        old = sec.pop("_old_no", None)
        if not old:
            continue
        parent_new = sec["heading"].split(" ", 1)[0]

        def fix(m):
            suffix = m.group(2)[len(old):] if m.group(2).startswith(old) else None
            if suffix is None or not suffix.startswith("."):
                return m.group(0)
            return f"{m.group(1)} {parent_new}{suffix} {m.group(3)}"
        sec["content"] = inner.sub(fix, sec["content"])

    intro = lesson["intro"]
    intro = re.sub(r"^# .*\n+", "", intro)                      # stray H1 from the notebook
    intro = intro.replace("**14. Data Visualization using Seaborn**", "**Data Visualization using Seaborn**")
    if exercises:
        new_sections.append(_exercise_summary(mod_no, exercises))   # after Further Reading
    return {"intro": intro, "sections": new_sections}


LESSONS = {}
for _i in range(1, _NUM_MODULES + 1):
    _m = importlib.import_module(f"data.content.m{_i}")
    LESSONS[_m.MODULE["id"]] = _renumber(_i, _m.LESSON, _m.MODULE["exercises"])
