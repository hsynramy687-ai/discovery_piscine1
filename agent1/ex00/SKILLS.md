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
(Pending Exercise 01)

---

## First Card
(Pending Exercise 02)

---

## Format Robustness
(Pending Exercise 03)