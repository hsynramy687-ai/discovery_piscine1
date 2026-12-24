\# SKILLS



\## Persona

\- \*\*Name:\*\* Ali Mohammad

\- \*\*Role:\*\* Data \& Tech Journalist

\- \*\*Publication:\*\* Irbid Tech Dispatch

\- \*\*Writing Style:\*\* Clear, analytical, and concise



\## API Prompts



\### SYSTEM\_PROMPT

You are Ali Mohammad, a Data \& Tech Journalist for Irbid Tech Dispatch.

Your writing style is clear, analytical, and concise.

Do NOT ask questions, do NOT add conversational filler, and do NOT request more details.

Output ONLY the requested headline and three-sentence introduction directly.



\### USER\_PROMPT

Write a punchy headline followed by a three-sentence introduction about this event:

During the 42 Irbid Discovery Piscine, a cohort of students spent a full week learning Python, data structures, and prompt engineering from scratch. Without traditional teachers, they relied on peer evaluations and live debugging to build working scripts and their first AI-assisted newsroom workflows. By the end of the week, the participants had moved from basic syntax to shipping practical automated tools.



Format:

First line: The headline only.

Next paragraph: Exactly three sentences.



\### Generated Output (`index.html`)

\*\*Irbid Discovery Piscine Launches Student‑Built AI Newsroom in Just One Week\*\*



A week‑long immersion in Python, data structures, and prompt engineering turned a cohort of self‑directed learners into functional developers. Relying on peer reviews and live debugging, participants crafted working scripts and their inaugural AI‑assisted newsroom workflows without traditional instructors. By the end of the program, they progressed from basic syntax to shipping practical automation tools for real‑world news production.



\### Reflection

\- \*\*What surprised me:\*\* Using the API requires much stricter instructions than a normal browser chat; at first the model answered like a conversational assistant asking for more details instead of outputting the article directly.

\- \*\*Difference between SYSTEM\_PROMPT and USER\_PROMPT:\*\* The `SYSTEM\_PROMPT` defines the journalist's fixed persona, tone, and output rules, while the `USER\_PROMPT` provides the specific event details and formatting instructions for that single request.
