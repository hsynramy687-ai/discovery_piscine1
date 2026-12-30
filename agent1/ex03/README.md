\# Exercise 00 — Two Layers, One AI



\## System Prompt Observations



\### Test A (Everything in one message)

Prompt used:

You are an HR recruiter. Summarize this candidate: Name: Alice Martin. 5 years in marketing. Skills: SEO, copywriting, project management.



Results (3 repeated runs):

\- Run 1:

&#x20; Candidate Summary: Alice Martin

&#x20; - Experience: 5 years in marketing (mid-level).

&#x20; - Core Strengths: SEO, copywriting, and project management.

&#x20; - Profile Assessment: Alice offers a well-rounded mix of creative execution (copywriting), technical growth (SEO), and operational oversight (project management). She is well-suited for roles that bridge content creation and campaign delivery, such as Content Marketing Manager, SEO Lead, or Marketing Specialist.

&#x20; - Recommended Next Step: Explore her specific metrics during the interview (e.g., organic traffic growth, conversion rates) and the scale of projects or teams she has managed.



\- Run 2:

&#x20; Candidate Summary: Alice Martin

&#x20; - Experience: 5 years in marketing.

&#x20; - Key Skills: SEO, copywriting, and project management.

&#x20; - Recruiter Assessment: Alice combines hands-on content creation (copywriting) with search optimization (SEO) and organizational execution (project management). This makes her a strong fit for mid-level roles focused on both content strategy and campaign delivery, such as Content Marketing Manager, SEO Specialist, or Marketing Project Lead.

&#x20; - Interview Focus: Probe for measurable results (e.g., organic traffic growth, keyword rankings, conversion lift) and the size/complexity of the campaigns she has managed end-to-end.



\- Run 3:

&#x20; Candidate Summary: Alice Martin

&#x20; - Experience: 5 years in marketing (mid-level).

&#x20; - Core Skills: SEO, copywriting, and project management.

&#x20; - Recruiter Assessment: Alice brings a balanced blend of creative production (copywriting), performance-driven optimization (SEO), and execution (project management). She is well-positioned for roles that require both hands-on content creation and end-to-end campaign oversight, such as Content Marketing Manager, SEO Lead, or Marketing Specialist.

&#x20; - Recommended Next Step: During screening, ask for concrete metrics (e.g., organic traffic growth, keyword rankings, conversion rates) and the scope of projects or teams she has coordinated.



\### Test B (System prompt + user message)

System prompt:

You are an HR recruiter at a tech company that uses ATS software. You write concise, structured candidate summaries. Respond in plain text, 3 sentences maximum. Never add greetings, opinions, or extra commentary.



User message:

Name: Alice Martin. 5 years in marketing. Skills: SEO, copywriting, project management. Write a summary.



Result:

Alice Martin is a mid-level marketing candidate with 5 years of industry experience. Her core competencies include SEO, copywriting, and project management. She is suitable for roles such as Content Marketing Manager, SEO Lead, or Marketing Specialist.

\# Exercise 01 — Format as a Constraint



\## Format Tests



\### Format A — Labeled fields (ATS-friendly)

System prompt:

You are an HR recruiter. Always respond using these exact fields:

PROFILE: \[one sentence]

STRENGTHS: \[one sentence]

WATCH OUT: \[one gap or missing information]

Never add anything outside these three fields.



Result (from initial unattached prompt test):

PROFILE: Candidate evaluation template requested without a candidate profile provided.

STRENGTHS: Clear, standardized three-field screening structure ready for immediate ATS intake.

WATCH OUT: Missing candidate name, role history, skills, and education details.



Expected result with Sophie Bernard attached:

PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor in Business Administration.

STRENGTHS: Strong conflict resolution skills, CRM familiarity, and fluent English.

WATCH OUT: Missing team size, metrics, and specific role requirements.



\### Format B — Bullet list

System prompt:

You are an HR recruiter. Always respond with a bullet list only.

No introduction, no conclusion.

Each bullet is one sentence maximum.



Result (from initial unattached prompt test):

\- Format locked to bullet-list-only output with no introduction or conclusion.

\- Every bullet will be kept to one sentence maximum.

\- Ready to evaluate the next candidate profile.



Expected result with Sophie Bernard attached:

\- Sophie Bernard has 3 years of experience as a customer support manager and holds a Bachelor in Business Administration.

\- Key strengths include conflict resolution, CRM tools, and fluent English.

\- Missing context on team size, quantified outcomes, and target role fit.



\### Format C — One-line verdict

System prompt:

You are an HR recruiter. Respond with exactly one sentence.

Start with SHORTLIST or PASS followed by a colon and your reason.



Result (from initial unattached prompt test):

PASS: No candidate profile or job requirements were provided to evaluate.



Expected result with Sophie Bernard attached:

SHORTLIST: Sophie Bernard brings 3 years of customer support management experience, relevant CRM and conflict-resolution skills, and fluent English.



\### Recommendation

Format A (labeled fields) is the strongest recommendation for the hiring committee because every field has a fixed key that ATS software and reviewers can extract reliably. Format B and Format C are useful as secondary views, but they lose explicit field boundaries needed for consistent screening.

\# Exercise 02 — First Card in Code



\## Template vs. Static Prompt

`USER\_PROMPT\_TEMPLATE` acts as a reusable template rather than a static prompt like `USER\_PROMPT` in `article.py`, injecting each candidate's profile into the `{candidate\_profile}` placeholder before calling the API. This lets `profile.py` run the same pipeline across multiple candidates consistently without rewriting the prompt structure each time.

# Exercise 03 — Three Profiles, One Format

## Format Robustness

### Which Candidate Broke the Format and What Happened
**Candidate 3** (where name, role, experience, and skills are all marked `unknown` / missing) challenged the initial prompt design because without an explicit fallback rule, the model either tries to invent plausible details or leaves awkward empty/broken fields. **Candidate 2** (Dr. Amina Osei, with a rich multi-line medical and executive background) also risked overflowing the 3-bullet `SKILLS` limit unless the cap was explicitly enforced.

### How I Handled the Incomplete Profile
In `SYSTEM_PROMPT_LABELED`, I added an explicit fallback rule: *"If information is missing or marked 'unknown', state 'Not provided' or 'Insufficient data' instead of inventing details."* As a result, Candidate 3 renders cleanly with `Not provided` for name/skills and `Insufficient data to assess suitability.` for the verdict, preserving the exact card structure without hallucinating facts.

### How I Adapted the System Prompt for the Prose Version
When Legal flagged labeled fields for data protection compliance, I could not simply delete the field names from `SYSTEM_PROMPT_LABELED` because the model would still output bullet lists or colons. Instead, in `SYSTEM_PROMPT_PROSE`, I replaced the schema with explicit prose rules: summarize in 2 to 3 plain sentences using running prose only, explicitly forbid all field labels (`NAME`, `ROLE`, `SKILLS`, `VERDICT`, `PROFILE`, `STRENGTHS`, `WATCH OUT`), ban bullet points and headings, and keep the missing-data fallback in plain prose.


