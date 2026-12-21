"""
Leaderboard persistence.
Priority:  1. Supabase (cloud, multi-student)
           2. Local JSON file (single-machine / dev)
Both modes degrade gracefully — the app works even if neither is configured.

Supabase setup (one-time):
  1. Create free project at supabase.com
  2. Run the SQL below in the SQL Editor:

  create table public.student_progress (
    id             uuid primary key default gen_random_uuid(),
    student_name   text not null,
    exercise_id    text not null,
    module_id      text not null,
    module_title   text not null,
    exercise_title text not null,
    attempts       integer not null default 1,
    completed_at   timestamptz default now(),
    constraint uq_student_exercise unique (student_name, exercise_id)
  );
  alter table public.student_progress enable row level security;
  create policy "public access" on public.student_progress
    for all to anon using (true) with check (true);

  3. Add to .streamlit/secrets.toml:
     SUPABASE_URL = "https://xxxx.supabase.co"
     SUPABASE_KEY = "your-anon-key"
"""

import json
import os
import threading
import tempfile
from datetime import datetime, timezone
from typing import Optional

LEADERBOARD_FILE = os.path.join(os.path.dirname(__file__), "..", "leaderboard.json")


# ─── Supabase helpers ──────────────────────────────────────────────────────────

def _get_supabase_client():
    """Return Supabase client or None if not configured."""
    try:
        import streamlit as st
        from supabase import create_client
        url = st.secrets.get("SUPABASE_URL", "")
        key = st.secrets.get("SUPABASE_KEY", "")
        if url and key:
            return create_client(url, key)
    except Exception:
        pass
    return None


# ─── Local JSON helpers ────────────────────────────────────────────────────────

def _load_local() -> list[dict]:
    try:
        with open(LEADERBOARD_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


_LOCAL_LOCK = threading.Lock()


def _save_local(records: list[dict]):
    """Atomic write so a reader never sees a half-written file."""
    d = os.path.dirname(os.path.abspath(LEADERBOARD_FILE))
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        json.dump(records, f, indent=2, default=str)
    os.replace(tmp, LEADERBOARD_FILE)


# ─── Public API ───────────────────────────────────────────────────────────────

def record_completion(
    student_name: str,
    exercise_id: str,
    module_id: str,
    module_title: str,
    exercise_title: str,
    attempts: int,
) -> bool:
    """
    Record that a student completed an exercise.
    Returns True on success, False on failure.
    """
    record = {
        "student_name": student_name,
        "exercise_id": exercise_id,
        "module_id": module_id,
        "module_title": module_title,
        "exercise_title": exercise_title,
        "attempts": attempts,
        "completed_at": datetime.now(timezone.utc).isoformat(),
    }

    # Try Supabase first
    client = _get_supabase_client()
    if client:
        try:
            client.table("student_progress").upsert(
                record,
                on_conflict="student_name,exercise_id",
            ).execute()
            return True
        except Exception as e:
            pass  # fall through to local

    # Fallback: local JSON
    try:
      with _LOCAL_LOCK:  # serialise read-modify-write across student sessions
        records = _load_local()
        # Upsert (update if exists, insert if not)
        existing = next(
            (i for i, r in enumerate(records)
             if r["student_name"] == student_name and r["exercise_id"] == exercise_id),
            None,
        )
        if existing is not None:
            records[existing] = record
        else:
            records.append(record)
        _save_local(records)
      return True
    except Exception:
        return False


def get_leaderboard() -> list[dict]:
    """
    Return list of dicts, one per student, sorted by completion % desc.
    Keys: student_name, completed, total_attempted, last_active
    """
    from data.exercises import MODULES
    total_exercises = sum(len(m["exercises"]) for m in MODULES)

    raw: list[dict] = []

    client = _get_supabase_client()
    if client:
        try:
            resp = client.table("student_progress").select("*").execute()
            raw = resp.data or []
        except Exception:
            raw = _load_local()
    else:
        raw = _load_local()

    if not raw:
        return []

    # Aggregate per student
    students: dict[str, dict] = {}
    for r in raw:
        name = r.get("student_name", "Unknown")
        if name not in students:
            students[name] = {
                "student_name": name,
                "completed": 0,
                "total": total_exercises,
                "last_active": r.get("completed_at", ""),
                "modules_done": set(),
            }
        students[name]["completed"] += 1
        students[name]["modules_done"].add(r.get("module_id", ""))
        # keep latest timestamp
        ts = r.get("completed_at", "")
        if ts > students[name]["last_active"]:
            students[name]["last_active"] = ts

    result = []
    for s in students.values():
        pct = round(s["completed"] / s["total"] * 100, 1)
        result.append({
            "student_name": s["student_name"],
            "completed": s["completed"],
            "total": s["total"],
            "pct": pct,
            "modules_done": len(s["modules_done"]),
            "last_active": s["last_active"][:10] if s["last_active"] else "—",
        })

    return sorted(result, key=lambda x: x["pct"], reverse=True)


def get_student_detail(student_name: str) -> list[dict]:
    """Return all completed exercises for a given student."""
    raw: list[dict] = []
    client = _get_supabase_client()
    if client:
        try:
            resp = (
                client.table("student_progress")
                .select("*")
                .eq("student_name", student_name)
                .order("completed_at")
                .execute()
            )
            raw = resp.data or []
        except Exception:
            raw = _load_local()
    else:
        raw = _load_local()

    return [r for r in raw if r.get("student_name") == student_name]
