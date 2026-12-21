"""Py4Bio exercises: decrypted from data/content/m1.enc ... m10.enc."""
import re
from data.content.loader import load_module

_NUM_MODULES = 10
_OLD_NUMBER = re.compile(r"^\s*\d+(?:\.\d+)+\.?\s+")

MODULES = [load_module(i)[0] for i in range(1, _NUM_MODULES + 1)]
for _m in MODULES:
    for _e in _m["exercises"]:
        _e["title"] = _OLD_NUMBER.sub("", _e["title"])
