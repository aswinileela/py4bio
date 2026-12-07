"""Validate one rebuilt module:  python tools/validate_module.py 3
Checks schema, runs every lesson example and every exercise solution through the
real sandboxed runner, and confirms wrong answers are rejected."""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.code_runner import run_code, check_answer

REQ_EX = {"id","title","question","starter_code","check_type","expected_output","expected_description","hints","solution","topic"}
n = sys.argv[1]
mod = importlib.import_module(f"data.content.m{n}")
M, L = mod.MODULE, mod.LESSON
errs, warns = [], []
for k in ("id","title","icon","summary","exercises"):
    if k not in M: errs.append(f"MODULE missing {k}")
if M.get("id") != f"m{n}": errs.append(f"MODULE id must be m{n}")
if not M.get("title","").startswith(f"Module {n}:"): errs.append(f"title must start 'Module {n}:'")
for k in ("intro","sections"):
    if k not in L: errs.append(f"LESSON missing {k}")
ids=set(); n_ex=0
for si,sec in enumerate(L["sections"]):
    for k in ("heading","content","examples"):
        if k not in sec: errs.append(f"section {si} missing {k}")
    c = sec.get("content","")
    if "|---" in c and "\n\n|" not in c and not c.lstrip().startswith("|"):
        warns.append(f"section {si} table not preceded by blank line")
    if re.search(r'f"[^"\n]*\{[^}\n]*"[^"\n]*"[^}\n]*\}', "".join(e.get("code","") for e in sec.get("examples",[]))):
        warns.append(f"section {si}: possible nested same-quote f-string (breaks on Python<3.12)")
    for ei,ex in enumerate(sec.get("examples",[])):
        for k in ("title","code"):
            if k not in ex: errs.append(f"section {si} example {ei} missing {k}")
        if ex.get("intentional_error"): continue
        r = run_code(ex["code"], timeout=30)
        if r["error"]:
            errs.append(f"EXAMPLE FAIL s{si} ex{ei} '{ex.get('title')}': {r['error'].strip().splitlines()[-1][:160]}")
for ei,e in enumerate(M["exercises"]):
    n_ex+=1
    miss = REQ_EX - set(e)
    if miss: errs.append(f"exercise {ei} missing {sorted(miss)}"); continue
    if e["id"] in ids: errs.append(f"duplicate id {e['id']}")
    ids.add(e["id"])
    if not e["id"].startswith(f"m{n}_e"): errs.append(f"{e['id']}: id must start m{n}_e")
    if e["check_type"] not in ("contains","exact","runs","number"): errs.append(f"{e['id']}: bad check_type")
    if not isinstance(e["hints"], list) or not e["hints"]: errs.append(f"{e['id']}: hints must be a non-empty list")
    r = run_code(e["solution"], timeout=30)
    if r["error"]: errs.append(f"SOLUTION FAIL {e['id']}: {r['error'].strip().splitlines()[-1][:160]}"); continue
    if not check_answer(r["output"], e["expected_output"] or "", e["check_type"]):
        errs.append(f"SOLUTION NOT ACCEPTED {e['id']}: got {r['output'][:120]!r} expected {e['expected_output']!r} ({e['check_type']})")
    if e["check_type"] != "runs":
        w = run_code("print('zzz not the answer')")
        if check_answer(w["output"], e["expected_output"] or "", e["check_type"]):
            errs.append(f"{e['id']}: accepts a wrong answer")
        st = run_code(e["starter_code"])
        if not st["error"] and check_answer(st["output"], e["expected_output"] or "", e["check_type"]):
            warns.append(f"{e['id']}: starter code already passes")
print(f"Module {n}: {len(L['sections'])} sections, {n_ex} exercises")
for w in warns: print("WARN ", w)
for e in errs: print("ERROR", e)
print("RESULT:", "PASS" if not errs else f"FAIL ({len(errs)} errors)")
sys.exit(1 if errs else 0)
