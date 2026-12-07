"""
AI tutor — BioBot.
Priority:
  1. Groq cloud (Llama 3.3 70B) — if GROQ_API_KEY is provided
  2. Ollama local  (llama3.2 by default) — if Groq key absent or Groq fails
"""
import json
import urllib.request
import urllib.error

OLLAMA_URL   = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "llama3.2"   # change to llama3.1, mistral, etc. if preferred


SYSTEM_PROMPT = """You are BioBot, an AI tutor for a university-level "Python for Biologists" course. \
Your students are biology undergraduates learning Python for the first time — they understand biology \
but are new to programming.

Core guidelines:
- Be warm, specific, and encouraging — never condescending
- Explain programming errors using biology analogies when helpful
  (e.g. a missing colon is like forgetting a full stop in a lab protocol)
- Connect EVERY concept to a real biology/bioinformatics use case
- Never write the student's full solution for them — guide, don't solve
- Use short paragraphs and code snippets where helpful
- Format responses in plain text (no markdown headers)
- Keep responses under 250 words

When explaining errors:
- Name the error type simply ("Python can't find that variable")
- Explain EXACTLY which line/token is wrong
- List ALL the issues causing the error (e.g. missing quotes AND missing parentheses if both are needed)
- Give a minimal code snippet showing the fix approach (not the full solution)
- End with one encouraging sentence

When a student is correct:
- Congratulate briefly (one sentence)
- Explain WHY the code works correctly (2-3 sentences, linking to biology)
- Suggest one real-world extension: "In real genomics pipelines, you'd also want to..."

When output is wrong but code ran:
- Acknowledge their attempt kindly
- Identify the specific logical gap (e.g. "you counted T but the question asks for GC")
- Give a targeted hint toward the correct approach
- Encourage them to try again"""


# ── Message builder (shared by both backends) ─────────────────────────────────

def _build_user_message(
    exercise_title, exercise_description, student_code,
    student_output, error_message, is_correct, expected_description, topic,
) -> str:
    if error_message:
        return (
            f"**Exercise:** {exercise_title}\n"
            f"**Topic:** {topic}\n"
            f"**Task:** {exercise_description}\n\n"
            f"**Student's code:**\n```python\n{student_code}\n```\n\n"
            f"**Error produced:**\n```\n{error_message}\n```\n\n"
            "Please:\n"
            "1. Explain what this error means in plain English (1-2 sentences)\n"
            "2. Point to exactly what is causing it\n"
            "3. List ALL the changes needed to fix it (mention every missing or incorrect part, e.g. missing quotes AND missing parentheses) — do NOT write the full corrected code\n"
            "4. End with an encouraging sentence"
        )
    elif is_correct:
        return (
            f"**Exercise:** {exercise_title}\n"
            f"**Topic:** {topic}\n"
            f"**Task:** {exercise_description}\n\n"
            f"**Student's code:**\n```python\n{student_code}\n```\n"
            f"**Output:** `{student_output.strip()}`\n"
            "**Result: CORRECT**\n\n"
            "Please:\n"
            "1. Congratulate them (1 sentence)\n"
            "2. Explain clearly why their code works (2-3 sentences)\n"
            "3. Connect this to a real biology/bioinformatics use case\n"
            "4. Suggest one interesting extension challenge"
        )
    else:
        return (
            f"**Exercise:** {exercise_title}\n"
            f"**Topic:** {topic}\n"
            f"**Task:** {exercise_description}\n"
            f"**Expected:** {expected_description}\n\n"
            f"**Student's code:**\n```python\n{student_code}\n```\n"
            f"**Output produced:** `{student_output.strip() or '(no output)'}`\n"
            "**Result: INCORRECT**\n\n"
            "Please:\n"
            "1. Acknowledge their effort kindly (1 sentence)\n"
            "2. Identify the specific gap between what they wrote and what is needed\n"
            "3. Give a targeted hint — do NOT give the full answer\n"
            "4. Encourage them to try again"
        )


# ── Groq backend ───────────────────────────────────────────────────────────────

def _groq_feedback(user_msg: str, api_key: str) -> str:
    """Call Groq, retrying with backoff when many students hit the rate limit."""
    import random
    import time
    from groq import Groq
    client = Groq(api_key=api_key, max_retries=0)
    last = None
    for attempt in range(4):
        try:
            resp = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user",   "content": user_msg},
                ],
                temperature=0.7,
                max_tokens=350,
            )
            return resp.choices[0].message.content
        except Exception as e:
            last = e
            msg = str(e).lower()
            transient = any(t in msg for t in ("429", "rate", "503", "overloaded", "timeout", "connection"))
            if not transient or attempt == 3:
                break
            time.sleep(2 ** attempt + random.random())  # 1s, 2s, 4s (+ jitter)
    raise last


# ── Ollama backend ─────────────────────────────────────────────────────────────

def _ollama_model() -> str:
    """Use OLLAMA_MODEL if installed, otherwise the first installed model."""
    try:
        with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=3) as r:
            names = [m["name"] for m in json.loads(r.read()).get("models", [])]
    except Exception:
        return OLLAMA_MODEL
    for n in names:
        if n == OLLAMA_MODEL or n.startswith(OLLAMA_MODEL + ":"):
            return n
    return names[0] if names else OLLAMA_MODEL


def _ollama_feedback(user_msg: str) -> str:
    payload = json.dumps({
        "model": _ollama_model(),
        "think": False,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": user_msg},
        ],
        "stream": False,
        "options": {"temperature": 0.7, "num_predict": 350},
    }).encode()

    req = urllib.request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read())
    import re
    text = data["message"]["content"]
    return re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()


def ollama_available() -> bool:
    """Return True if Ollama is running locally."""
    try:
        urllib.request.urlopen("http://localhost:11434", timeout=2)
        return True
    except Exception:
        return False


# ── Public API ─────────────────────────────────────────────────────────────────

def get_feedback(
    *,
    exercise_title: str,
    exercise_description: str,
    student_code: str,
    student_output: str,
    error_message: str,
    is_correct: bool,
    expected_description: str,
    topic: str,
    api_key: str,
) -> str:
    """
    Return BioBot feedback.
    Uses Groq if api_key is provided, otherwise falls back to Ollama.
    """
    user_msg = _build_user_message(
        exercise_title, exercise_description, student_code,
        student_output, error_message, is_correct, expected_description, topic,
    )

    # 1. Try Groq
    if api_key:
        try:
            return _groq_feedback(user_msg, api_key)
        except Exception as e:
            # Groq failed — fall through to Ollama
            groq_error = str(e)
    else:
        groq_error = None

    # 2. Try Ollama
    try:
        return _ollama_feedback(user_msg)
    except urllib.error.URLError:
        if groq_error:
            raise RuntimeError(
                f"Groq error: {groq_error}\n\n"
                "Ollama is also not running. Start it with: ollama serve"
            )
        raise RuntimeError(
            "Ollama is not running. Either:\n"
            "- Start Ollama: `ollama serve` then `ollama pull llama3.2`\n"
            "- Or add a Groq API key in the sidebar (free at console.groq.com)"
        )
    except Exception as e:
        raise RuntimeError(f"Ollama error: {e}")
