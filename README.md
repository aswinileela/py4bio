# Python for Biologists — AI-Powered Course

An interactive, web-based Python course for biology students with AI feedback (BioBot), runnable code examples, biology visualisations, and a class leaderboard.

## Features

- 10 modules mirroring the original Colab course: Python basics, data structures, functions and loops, files and errors, NumPy and Seaborn, pandas, Xarray, and a GWAS on lactose intolerance
- 121 exercises with automatic answer checking
- BioBot AI tutor (Groq/Llama) explains errors and correct answers in biology context
- Runnable code editor in every lesson and exercise
- Class leaderboard showing each student's progress
- Instructor view with per-module and per-exercise analytics

## Quick Start (local)

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/bio_python_tutor.git
cd bio_python_tutor

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add secrets
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# Edit secrets.toml — add your Groq API key (required for AI feedback)
# Add Supabase keys if you want a shared class leaderboard

# 4. Run
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Deploying for a class (Streamlit Community Cloud — free)

1. Push this repo to GitHub (make sure `.gitignore` is committed — it excludes `secrets.toml`)
2. Go to https://share.streamlit.io → New app → select your repo → main file: `app.py`
3. In **Settings → Secrets**, paste the contents of your filled-in `secrets.toml`
4. Click **Deploy** — you get a public URL to share with students

## Secrets / API Keys

| Key | Where to get it | Required? |
|---|---|---|
| `GROQ_API_KEY` | https://console.groq.com (free) | For BioBot AI feedback |
| `SUPABASE_URL` | https://supabase.com (free) | For shared leaderboard |
| `SUPABASE_KEY` | Supabase project settings | For shared leaderboard |

Without Supabase, progress is saved to a local `leaderboard.json` file — fine for a single machine but not shared across students.

## Supabase setup (one-time)

In your Supabase project's SQL Editor, run:

```sql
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
```

## Project structure

```
bio_python_tutor/
├── app.py                      # Main Streamlit application
├── requirements.txt
├── data/
│   ├── exercises.py            # Assembles exercises from data/content/m1..m10.py
│   └── lessons.py              # Tutorial content for each module
├── utils/
│   ├── ai_tutor.py             # BioBot — Groq/Llama feedback
│   ├── code_runner.py          # Safe code execution + friendly errors
│   └── leaderboard.py          # Supabase + local JSON persistence
└── .streamlit/
    ├── config.toml             # Theme settings
    └── secrets.toml.example    # Template — copy to secrets.toml
```

## Adding or editing content

- **Exercises**: edit `data/exercises.py` — each exercise is a dict with `id`, `title`, `question`, `starter_code`, `check_type`, `expected_output`, `hints`, `solution`
- **Lesson content**: edit `data/lessons.py` — each module has `intro`, `sections` (with `heading`, `content`, `examples`)
- **New module**: add to `MODULES` list in `data/exercises.py` and add a matching key to `LESSONS` in `data/lessons.py`
