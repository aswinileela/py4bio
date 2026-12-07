"""Py4Bio lessons: assembled from data/content/m1.py ... m10.py (mirrors the Colab course)."""
import importlib

_NUM_MODULES = 10
LESSONS = {}
for _i in range(1, _NUM_MODULES + 1):
    _m = importlib.import_module(f"data.content.m{_i}")
    LESSONS[_m.MODULE["id"]] = _m.LESSON
