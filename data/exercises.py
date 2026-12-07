"""Py4Bio exercises: assembled from data/content/m1.py ... m10.py (mirrors the Colab course)."""
import importlib

_NUM_MODULES = 10
MODULES = [importlib.import_module(f"data.content.m{i}").MODULE for i in range(1, _NUM_MODULES + 1)]
