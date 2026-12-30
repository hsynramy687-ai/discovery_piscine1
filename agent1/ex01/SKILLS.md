# SKILLS.md — HR Recruiter

## Chosen Approach
Separating the system prompt from the user prompt turns candidate summarization from a one-off chat reply into a repeatable pipeline. In my runs, single-message prompts drifted in section labels and added extra commentary, while the system prompt kept the output in plain text within three sentences. That stability is essential before automating dozens of profiles for ATS parsing.

## System Prompt Observations

**Test A result (everything in one message):**
Produced bulleted summaries across three runs with shifting labels (Core Strengths vs. Key Skills, Profile Assessment vs. Recruiter Assessment, Recommended Next Step vs. Interview Focus) and extra interview advice.

**Test B result (with system prompt):**
Alice Martin is a mid-level marketing candidate with 5 years of industry experience. Her core competencies include SEO, copywriting, and project management. She is suitable for roles such as Content Marketing Manager, SEO Lead, or Marketing Specialist.

**Why the system prompt approach is more reliable:**
The system prompt locks in role boundaries, plain-text formatting, and sentence caps before user input is processed. Without it, the model varies headings and adds commentary that can break automated ATS extraction.

---

## Format Tests

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:
PROFILE: Candidate evaluation template requested without a candidate profile provided.
STRENGTHS: Clear, standardized three-field screening structure ready for immediate ATS intake.
WATCH OUT: Missing candidate name, role history, skills, and education details.

**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:
- Format locked to bullet-list-only output with no introduction or conclusion.
- Every bullet will be kept to one sentence maximum.
- Ready to evaluate the next candidate profile.

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:
PASS: No candidate profile or job requirements were provided to evaluate.

**My recommendation to the hiring committee:**
Format A (labeled fields) is the best choice because explicit labels map cleanly to ATS fields and committee rubrics. Free-form bullets and single-line verdicts are too compressed to preserve structured screening facts consistently.

## Chosen Format
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Labeled fields provide deterministic key-value boundaries that ATS parsers can extract without ambiguity.

---

## First Card
(Pending Exercise 02)

---

## Format Robustness
(Pending Exercise 03)