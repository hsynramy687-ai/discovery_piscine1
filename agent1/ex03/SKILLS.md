\# SKILLS.md — HR Recruiter



\## Chosen Approach

Separating the system prompt from the user prompt turns candidate summarization from a one-off chat reply into a repeatable pipeline. In my runs, single-message prompts drifted in section labels and added extra commentary, while the system prompt kept the output in plain text within three sentences. That stability is essential before automating dozens of profiles for ATS parsing.



\## System Prompt Observations



\*\*Test A result (everything in one message):\*\*

Produced bulleted summaries across three runs with shifting labels (Core Strengths vs. Key Skills, Profile Assessment vs. Recruiter Assessment, Recommended Next Step vs. Interview Focus) and extra interview advice.



\*\*Test B result (with system prompt):\*\*

Alice Martin is a mid-level marketing candidate with 5 years of industry experience. Her core competencies include SEO, copywriting, and project management. She is suitable for roles such as Content Marketing Manager, SEO Lead, or Marketing Specialist.



\*\*Why the system prompt approach is more reliable:\*\*

The system prompt locks in role boundaries, plain-text formatting, and sentence caps before user input is processed. Without it, the model varies headings and adds commentary that can break automated ATS extraction.



\---



\## Format Tests



\*\*Format A — Labeled fields:\*\*

System prompt used:

You are an HR recruiter. Always respond using these exact fields:

PROFILE: \[one sentence]

STRENGTHS: \[one sentence]

WATCH OUT: \[one gap or missing information]

Never add anything outside these three fields.



Result:

PROFILE: Candidate evaluation template requested without a candidate profile provided.

STRENGTHS: Clear, standardized three-field screening structure ready for immediate ATS intake.

WATCH OUT: Missing candidate name, role history, skills, and education details.



\*\*Format B — Bullet list:\*\*

System prompt used:

You are an HR recruiter. Always respond with a bullet list only.

No introduction, no conclusion.

Each bullet is one sentence maximum.



Result:

\- Format locked to bullet-list-only output with no introduction or conclusion.

\- Every bullet will be kept to one sentence maximum.

\- Ready to evaluate the next candidate profile.



\*\*Format C — One-line verdict:\*\*

System prompt used:

You are an HR recruiter. Respond with exactly one sentence.

Start with SHORTLIST or PASS followed by a colon and your reason.



Result:

PASS: No candidate profile or job requirements were provided to evaluate.



\*\*My recommendation to the hiring committee:\*\*

Format A (labeled fields) is the best choice because explicit labels map cleanly to ATS fields and committee rubrics. Free-form bullets and single-line verdicts are too compressed to preserve structured screening facts consistently.



\## Chosen Format

You are an HR recruiter. Always respond using these exact fields:

PROFILE: \[one sentence]

STRENGTHS: \[one sentence]

WATCH OUT: \[one gap or missing information]

Never add anything outside these three fields.



Labeled fields provide deterministic key-value boundaries that ATS parsers can extract without ambiguity.



\---



\## First Card Prompts



\*\*System prompt (`SYSTEM\_PROMPT`):\*\*

```text

You are an HR recruiter at a tech company. Always respond using this exact structure:

NAME \& ROLE: \[Candidate name and current or last role]

SKILLS:

\- \[Skill 1]

\- \[Skill 2]

\- \[Skill 3]

VERDICT: \[One-sentence recruiter verdict]

Keep the SKILLS list to 3 bullet points maximum. Never add greetings, extra commentary, or text outside these fields.

```



\*\*User prompt template (`USER\_PROMPT\_TEMPLATE`):\*\*

```text

Here is the candidate profile to summarize:



{candidate\_profile}



Write a structured summary following the format defined in your instructions.

```



\*\*Model note:\*\* Executed with `openai/gpt-oss-120b` after confirming `llama-3.3-70b-versatile` was unavailable on the active Groq account.



\*\*Without `SYSTEM\_PROMPT`:\*\* Without the system prompt, the model would lose its fixed card structure and drift into inconsistent headings, greetings, or extra commentary across runs. It would also be far more likely to exceed the three-skill cap or omit the one-sentence verdict needed for reliable ATS parsing.



\---


## Robustness Rules

When writing a system prompt for a colleague who expects it to survive messy or unpredictable inputs, follow these three rules:

1. **Lock the output contract and forbid extras:** State the exact fields or prose limits up front, cap list lengths, and explicitly ban greetings, labels, or commentary so the model cannot improvise a new layout.
2. **Define a fallback for missing or noisy data:** Tell the model what to do when fields are `unknown`, blank, or contradictory (for example, output `Not provided` or state insufficient data) instead of letting it invent facts.
3. **Separate format constraints from domain policy:** Keep structural rules (schema, bullets vs. prose, length) clear and distinct from compliance rules (such as privacy or redaction), then verify both against edge cases before trusting automation.

