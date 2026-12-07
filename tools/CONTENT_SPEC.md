# Py4Bio module content spec

Each module lives in `data/content/m<N>.py` and defines two names:

```python
MODULE = {"id": "m<N>", "title": "Module <N>: <title>", "icon": "<emoji>", "summary": "...",
          "exercises": [ {exercise}, ... ]}
LESSON = {"intro": "markdown", "sections": [ {"heading": "...", "content": "markdown",
          "examples": [ {"title": "...", "code": "...", "note": "..."} ]} ]}
```
Exercise keys (all required): `id` (`m<N>_e<k>`), `title`, `question` (markdown), `starter_code`,
`check_type` (`exact`|`contains`|`number`|`runs`), `expected_output`, `expected_description`,
`hints` (list of 2-3 progressive strings), `solution`, `topic`.
How checking works: the student's code is run, its **printed stdout** is compared (case-insensitive,
stripped) with `expected_output`: `exact` = equal, `contains` = substring, `number` = any printed number within 0.01
of `expected_output`, `runs` = no error (use only for plotting/free-form tasks).
Examples that are meant to fail (e.g. IndentationError demo) get `"intentional_error": True`.

Rules
* Mirror the Colab notebook: same module scope, same section numbering/titles as headings, same teaching order,
  same examples (adapted) and every Colab exercise (adapted so the answer is printed and auto-checkable).
* Keep the explanations in the Colab author's voice, but written as clean markdown. Biology context kept.
* Markdown: blank line before/after lists, tables and ``` code fences. Do not put raw HTML in content.
* Code must run on Python 3.9 AND 3.12: no nested same-type quotes inside f-strings, no `match`, no `|` type unions.
* Deterministic outputs (seed randomness; exercises must never depend on random output).
* No internet, no `input()`. Each run must finish in <15 s and use <1 GB RAM.
* Data files: put small deterministic files in `data/datasets/` (names prefixed `m<N>_`). They are copied into the
  working folder of every run, so code can simply `open("m6_myDNA.fasta")` / `pd.read_csv("m8_cities.csv")`.
  Prefer in-code data (`io.StringIO`, DataFrames built in code) when a file is not essential.
* Plots: matplotlib/seaborn figures are captured automatically and shown under the output; `plt.show()` is fine.
  Plot exercises may use `check_type="runs"` or additionally print a verifiable number.
* A module should end with a `Further Reading` section (reuse the old one in `data/_legacy/lessons_old.py` where relevant).
* The old Py4Bio content is in `data/_legacy/*_old.py`: reuse good exercises/explanations that fit, fix anything wrong.
* Validate with `python tools/validate_module.py <N>` (use the python at /tmp/pt/v/bin/python, which has pandas,
  numpy, seaborn, xarray, scipy, matplotlib). It must print `RESULT: PASS` with no ERROR lines.
