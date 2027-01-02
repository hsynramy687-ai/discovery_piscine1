# SKILLS.md — Communications

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
Combining both personas in Test C preserved the clear ATS-friendly section labels from HR while replacing the robotic three-field summary with engaging, concrete prose from the journalist persona. However, the two personas conflicted on length and scope: the strict HR format wanted a compact, minimalist summary, whereas the journalist instinct expanded into richer narrative paragraphs and added extra application details. Overall, Test C bridged the gap between Test A (too rigid and dry for candidates) and Test B (well-written but missing explicit HR structure), producing a posting that is both readable and scannable.

**Which instruction the AI prioritized in Test C (1 sentence):**
The AI prioritized the journalist persona's expansive, engaging writing style over the HR constraint's brevity, expanding the summary and bullet points whenever no hard length cap was enforced.

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
When I added an explicit hierarchy rule stating that structure (the 5-line maximum) always takes priority over style, the AI tightened the opening hook and compressed the team, requirements, and call-to-action into exactly five scannable lines. Making the hierarchy explicit matters because without it, the model resolves conflicts unpredictably on its own and may sacrifice hard formatting or ATS constraints for longer prose.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure should generally take priority in a job posting because if the posting fails ATS parsing or becomes too long to scan, candidates and automated systems will filter it out before the engaging writing ever gets read.

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I chose the Ali Mohammad journalist persona and the 42 Irbid Discovery Piscine opening paragraph because it demonstrates concrete, story-driven clarity without corporate buzzwords or filler.

**How the style reference changed the output (2 sentences):**
Instead of using generic phrases like "fast-paced team" or "exciting opportunity," the model imitated the excerpt's direct, active phrasing ("Join our six-engineer Infrastructure team to rebuild a high-throughput data pipeline from day one"). At the same time, the structured fields (`TITLE`, `PITCH`, `REQUIREMENTS`, `CLOSING`) remained crisp and strictly bounded.

---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
Even though the `STYLE_REFERENCE` excerpt was written in English, the model successfully carried the same concise, action-oriented voice into Arabic while translating every section label (`المسمى الوظيفي`, `نبذة عن الدور`, `المتطلبات`, `الختام`) cleanly. All four structural sections and the two-sentence pitch limit held across all three Arabic postings without drifting into overly stiff bureaucratic Arabic.

**3 tips for consistent content across different inputs:**
1. **Lock a deterministic output skeleton:** Define exact uppercase labels, bullet counts, and sentence caps (such as `TITLE`, `PITCH` max 2 sentences, 4 bullets, `CLOSING`) so technical, creative, and leadership roles all render in the same shape.
2. **Pair rules with a concrete `STYLE_REFERENCE`:** Show the model a real 2–3 sentence sample of your voice instead of relying on vague adjectives like "engaging," and state explicitly that structure wins if style and length ever conflict.
3. **Localize the schema when changing languages:** Translate the field labels and format constraints inside the target-language system prompt (`المسمى الوظيفي`, `نبذة عن الدور`, etc.) so the model does not mix English headers into non-English output.
