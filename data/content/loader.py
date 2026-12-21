"""Decrypt and load encrypted module content at runtime."""
import os
import pathlib
from cryptography.fernet import Fernet

_CONTENT_DIR = pathlib.Path(__file__).parent
_KEY = None
_CACHE = {}


def _get_key():
    global _KEY
    if _KEY is None:
        try:
            import streamlit as st
            raw = st.secrets["FERNET_KEY"]
        except Exception:
            raw = os.environ.get("FERNET_KEY", "")
        if not raw:
            raise RuntimeError("FERNET_KEY not found in secrets or environment.")
        _KEY = Fernet(raw.encode() if isinstance(raw, str) else raw)
    return _KEY


def load_module(n):
    """Return (MODULE, LESSON) for module number *n* (1-10)."""
    if n in _CACHE:
        return _CACHE[n]
    enc_path = _CONTENT_DIR / f"m{n}.enc"
    if not enc_path.exists():
        raise FileNotFoundError(f"Encrypted module not found: {enc_path}")
    source = _get_key().decrypt(enc_path.read_bytes()).decode("utf-8")
    ns = {}
    exec(compile(source, f"m{n}.py", "exec"), ns)
    result = (ns["MODULE"], ns["LESSON"])
    _CACHE[n] = result
    return result
