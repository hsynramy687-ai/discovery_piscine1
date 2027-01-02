"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 1200

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_JOBS_PLACEHOLDER_EN = "<!-- JOB_POSTINGS_EN -->"
HTML_JOBS_PLACEHOLDER_AR = "<!-- JOB_POSTINGS_AR -->"
JOBS_FILE                = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR            = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <section class="language-section">
            <h2 class="section-heading">English Postings</h2>
            <div class="postings-list">
                <!-- JOB_POSTINGS_EN -->
            </div>
        </section>

        <section class="language-section" dir="rtl" lang="ar">
            <h2 class="section-heading">النسخة العربية</h2>
            <div class="postings-list">
                <!-- JOB_POSTINGS_AR -->
            </div>
        </section>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def format_postings_html(postings: list, label_prefix: str = "Position") -> str:
    """Format a list of posting strings into HTML blocks."""
    html_postings = []
    for i, posting_content in enumerate(postings, start=1):
        lines = posting_content.split("\n")
        formatted_lines = "\n".join(
            f"                <p>{line.strip()}</p>" if line.strip() else "                <br>"
            for line in lines
        )
        html_postings.append(
            f'            <div class="posting">\n'
            f'                <div class="posting-number">{label_prefix} {i}</div>\n'
            f'{formatted_lines}\n'
            f'            </div>'
        )
    return "\n\n".join(html_postings)


def generate_html(en_postings: list, ar_postings: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Regenerate index.html from HTML_TEMPLATE, injecting both English and Arabic postings.
    Overwrites any existing file — safe to run multiple times.
    """
    html = HTML_TEMPLATE.replace(
        HTML_JOBS_PLACEHOLDER_EN, format_postings_html(en_postings, "Position")
    ).replace(
        HTML_JOBS_PLACEHOLDER_AR, format_postings_html(ar_postings, "الوظيفة")
    )

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(en_postings)} EN + {len(ar_postings)} AR posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are a communications specialist writing job postings for a tech company.
Every posting MUST follow this exact structure in plain text (no markdown asterisks):
TITLE: [A compelling job title that makes the role sound worth applying for]
PITCH: [A company & role pitch of 2 sentences maximum]
REQUIREMENTS:
- [Scannable requirement 1]
- [Scannable requirement 2]
- [Scannable requirement 3]
- [Scannable nice-to-have or logistics item]
CLOSING: [One closing sentence that gives the reader a concrete reason to act now]

Hierarchy rule: Structure ALWAYS takes priority over style. Never exceed 2 sentences in PITCH, never skip any of the 4 sections, and never add conversational filler or extra commentary.
"""

STYLE_REFERENCE = """
You are Ali Mohammad, a Data & Tech Journalist for Irbid Tech Dispatch.
Your writing style is clear, analytical, and concise.
Sample tone:
"During the 42 Irbid Discovery Piscine, a cohort of students spent a full week learning Python, data structures, and prompt engineering from scratch. Without traditional teachers, they relied on peer evaluations and live debugging to build working scripts and their first AI-assisted newsroom workflows. By the end of the week, the participants had moved from basic syntax to shipping practical automated tools."
Write with this same crisp, concrete, story-driven clarity — avoid corporate clichés and filler.
"""

USER_PROMPT_TEMPLATE = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure and style from your instructions.
The posting must feel like it was written by the same person as all the others.
"""


SYSTEM_PROMPT_AR = """
You are a communications specialist writing job postings for a tech company.
Write the ENTIRE job posting in natural, clear, modern Arabic (including section labels), adapting the tone to Arabic while keeping the exact same company voice and journalistic clarity.
Every posting MUST follow this exact structure in plain text (no markdown asterisks):
المسمى الوظيفي: [A compelling job title in Arabic that makes the role sound worth applying for]
نبذة عن الدور: [A company & role pitch in Arabic of 2 sentences maximum]
المتطلبات:
- [Scannable requirement 1 in Arabic]
- [Scannable requirement 2 in Arabic]
- [Scannable requirement 3 in Arabic]
- [Scannable nice-to-have or logistics item in Arabic]
الختام: [One closing sentence in Arabic that gives the reader a concrete reason to act now]

Hierarchy rule: Structure ALWAYS takes priority over style. Never exceed 2 sentences in نبذة عن الدور, never skip any of the 4 sections, and never add conversational filler or extra commentary.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    # Build full system prompts combining rules and style reference
    full_system_prompt_en = SYSTEM_PROMPT.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()
    full_system_prompt_ar = SYSTEM_PROMPT_AR.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()

    en_postings = []
    ar_postings = []

    for idx, brief in enumerate(jobs, start=1):
        print(f"  Processing job {idx}/{len(jobs)} (English)...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=brief)
        en_postings.append(call_ai(full_system_prompt_en, user_prompt))

        print(f"  Processing job {idx}/{len(jobs)} (Arabic)...")
        ar_postings.append(call_ai(full_system_prompt_ar, user_prompt))

    print()
    generate_html(en_postings, ar_postings)
