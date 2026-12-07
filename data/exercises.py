"""Py4Bio exercises: assembled from data/content/m1.py ... m10.py (mirrors the Colab course)."""
import importlib
import re

_NUM_MODULES = 10
# The notebooks number exercises globally (e.g. "6.4.1 Create a tuple"); the app already
# shows "Ex 1, Ex 2 ...", so the stale Colab number is dropped from the title.
_OLD_NUMBER = re.compile(r"^\s*\d+(?:\.\d+)+\.?\s+")

MODULES = [importlib.import_module(f"data.content.m{i}").MODULE for i in range(1, _NUM_MODULES + 1)]
for _m in MODULES:
    for _e in _m["exercises"]:
        _e["title"] = _OLD_NUMBER.sub("", _e["title"])
