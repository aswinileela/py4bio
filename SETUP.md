# pyBio — New Workstation Setup Guide

## What is this?

A self-contained interactive Python course for biology students.
Run it locally on any machine — no internet required (except for the optional AI tutor).

---

## Step 1 — Copy the folder to the new machine

Transfer the entire `pyBio/` folder by any method:
- USB drive
- `scp pyBio user@newmachine:~/`
- Google Drive / OneDrive / Dropbox
- GitHub (see "Putting it on GitHub" below)

---

## Step 2 — Install Python

You need **Python 3.10 or newer**.

Check if it is already installed:
```bash
python3 --version
```

If not installed:
- **Ubuntu / Debian:** `sudo apt install python3 python3-pip python3-venv`
- **macOS:** download from [python.org](https://www.python.org/downloads/) or `brew install python`
- **Windows:** download from [python.org](https://www.python.org/downloads/) — tick "Add to PATH" during install

---

## Step 3 — Create a virtual environment (recommended)

A virtual environment keeps these packages separate from your system Python.

```bash
cd pyBio
python3 -m venv venv
```

Activate it:
- **Linux / macOS:** `source venv/bin/activate`
- **Windows:**        `venv\Scripts\activate`

You will see `(venv)` in your terminal prompt.

---

## Step 4 — Install dependencies

```bash
pip install -r requirements.txt
```

This installs everything: streamlit, pandas, numpy, plotly, scipy, groq, etc.
Takes 1–3 minutes on first run.

---

## Step 5 — Add your Groq API key (for BioBot AI tutor)

The AI tutor needs a free Groq key.

1. Go to [console.groq.com](https://console.groq.com) → sign up → **API Keys** → **Create API Key**
2. Copy the key (starts with `gsk_`)
3. Copy the example secrets file:

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

4. Open `.streamlit/secrets.toml` and paste your key:

```toml
GROQ_API_KEY = "gsk_your_key_here"
```

> **Important:** Never share `secrets.toml` or commit it to GitHub.
> The `.gitignore` already excludes it.

---

## Step 6 — Run the app

```bash
streamlit run app.py
```

Open your browser at **http://localhost:8501**

The app opens automatically in most setups.
If port 8501 is in use, run on a different port:
```bash
streamlit run app.py --server.port 8502
```

---

## Optional — Use Ollama (local AI, no API key needed)

If you prefer not to use Groq, you can run the AI tutor locally with Ollama:

```bash
# Install Ollama from https://ollama.com
ollama serve          # start the Ollama server (keep this running)
ollama pull llama3.2  # download the model (~2 GB, one-time)
```

Then launch the app normally. BioBot will use Ollama automatically if no Groq key is entered.

---

## Optional — Shared class leaderboard (Supabase)

Without Supabase, progress is saved to a local `leaderboard.json` file — fine for one machine.
For a shared leaderboard across students:

1. Create a free project at [supabase.com](https://supabase.com)
2. In the SQL Editor, run this once:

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

3. Add your Supabase URL and key to `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY  = "gsk_..."
SUPABASE_URL  = "https://xxxx.supabase.co"
SUPABASE_KEY  = "eyJ..."
```

---

## Putting it on GitHub (recommended for backup and deployment)

```bash
cd pyBio
git init
git add .
git commit -m "Initial commit — Python for Biologists course"
```

Create a new repo on [github.com](https://github.com), then:

```bash
git remote add origin https://github.com/YOUR_USERNAME/pyBio.git
git push -u origin main
```

### Deploy for students (free, no local server needed)

1. Push to GitHub (above)
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app** → select your repo → main file: `app.py`
3. In **Settings → Secrets**, paste the contents of your `secrets.toml`
4. Click **Deploy** → you get a public URL to share with students

---

## Quick reference — daily use

```bash
cd pyBio
source venv/bin/activate     # Linux/macOS (skip if not using venv)
streamlit run app.py
```

Stop with **Ctrl+C**.

---

## Project structure

```
pyBio/
├── app.py                        # Main Streamlit application
├── requirements.txt              # All Python dependencies
├── SETUP.md                      # This file
├── README.md                     # Course overview
├── data/
│   ├── exercises.py              # Assembles exercises from data/content (m1..m10)
│   └── lessons.py                # Tutorial content + further reading
├── utils/
│   ├── ai_tutor.py               # BioBot — Groq + Ollama fallback
│   ├── code_runner.py            # Safe code execution
│   └── leaderboard.py            # Supabase + local JSON progress
└── .streamlit/
    ├── config.toml               # Dark biology theme
    └── secrets.toml.example      # Template — copy to secrets.toml
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| Port 8501 in use | `streamlit run app.py --server.port 8502` |
| BioBot not working | Add Groq key in sidebar or check `.streamlit/secrets.toml` |
| Slow AI responses | Normal — Groq free tier is fast; Ollama depends on your hardware |
| Leaderboard empty | Expected if no Supabase configured; local `leaderboard.json` is used |
