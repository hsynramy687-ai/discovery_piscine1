# Agentic 2x0 — Exercise 03: Publish It

## Publish It

### Which Job Was Hardest to Adapt to the Combined Style, and Why
The **Brand Designer** (creative) role was the hardest to adapt because its brief centers on visual identity, portfolio quality, and design leadership rather than concrete engineering deliverables like pipelines or retention metrics. Without careful constraints, a data-and-tech journalist voice can sound overly technical for a creative role, so the prompt had to balance crisp, direct phrasing with design-focused language.

### What Changed in the System Prompt for the Language Version
To add the **Arabic** version alongside English, I created a second system prompt (`SYSTEM_PROMPT_AR`) that kept the exact same hierarchy rule, 2-sentence pitch limit, and `STYLE_REFERENCE`, while explicitly instructing the model to write the entire posting in natural, clear, modern Arabic and localizing the four section labels (`المسمى الوظيفي:`, `نبذة عن الدور:`, `المتطلبات:`, `الختام:`). I also updated `posting.py` to loop through all 3 briefs in `jobs.txt` for both English and Arabic and render them into two separate sections (`English Postings` and `النسخة العربية` with `dir="rtl"`) in `index.html`.
