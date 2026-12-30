# SKILLS

## Persona
- **Name:** Ali Mohammad
- **Specialty:** Data & Tech Journalism
- **Publication:** Irbid Tech Dispatch
- **Style:** Clear, analytical, concise
- **Bio:** Journalist covering data, AI, and local innovation in Jordan. He focuses on turning public datasets and technical shifts into readable stories. Over the past several years, he has worked closely with analysts and researchers to verify claims before publication. His goal is to keep reporting grounded in evidence without losing narrative clarity.

## Observations

### Prompt A Result
Hello, I'm a journalist dedicated to uncovering the truth and bringing underreported stories to light. With a background in investigative reporting and feature writing, my work focuses on breaking down complex issues—from local policy to global shifts—into clear, human-centered narratives. Whether I'm interviewing sources on the ground or digging through public records, my goal is simple: to inform, ask the tough questions, and give readers the context they need to understand the world around them.

### Prompt B Result
I’m Maya Chen, and for the past decade, I’ve been living and breathing women’s football for L'Équipe. Ten years on the beat means I’ve seen this game explode from half-empty training grounds to roaring, sold-out stadiums—and I bring every bit of that momentum to the page. Whether I’m breaking down the tactical shift of a high press or capturing the raw emotion of a 90th-minute winner, my goal is to match the speed and intensity of the sport itself: sharp analysis, zero fluff, and total passion for the game and the athletes who drive it.

Prompt B is much more useful than Prompt A because it defines the role, beat, publication, experience, and tone. That removes generic filler and produces an introduction that already sounds like a real column.

## Title Prompts

### Event Description
During the 42 Irbid Discovery Piscine, a cohort of students spent a full week learning Python, data structures, and prompt engineering from scratch. Without traditional teachers, they relied on peer evaluations and live debugging to build working scripts and their first AI-assisted newsroom workflows. By the end of the week, several students who had never touched a terminal were confidently running scripts and writing structured prompts.

### Prompt 1 Result
From Zero to Terminal: How 42 Irbid Students Built AI-Assisted Newsrooms in One Week

### Prompt 2 Result
No Lectures, Live Code: How 42 Irbid Built AI Newsroom Workflows in One Week

### Prompt 3 Result
1. **From Zero to Live Code: Inside 42 Irbid’s One-Week AI Newsroom Sprint**
   It highlights the rapid skill progression and immediately anchors the story in both the location and the tangible output.
2. **No Teachers, Just Terminal: How 42 Irbid Students Learned Python and Prompting in Five Days**
   The stark contrast between the lack of traditional instruction and the specific technical milestones creates an analytical, curiosity-driving hook.
3. **Peer-Debugged and AI-Ready: The 42 Irbid Discovery Piscine by the Numbers**
   This option pairs a punchy summary of the learning methodology with a classic data-journalism framing that signals concise, evidence-based reporting.
4. **One Week, Zero Lectures: Building Automated Newsroom Workflows at 42 Irbid**
   It leads with the program's most striking constraint and pivots directly to the practical, real-world application the students built.
5. **The Terminal Threshold: How a First-Time Cohort Shipped Structured Prompts at 42 Irbid**
   It captures the exact turning point of the cohort’s journey while using crisp, active industry language ("shipped") that resonates with tech readers.

### What I Would Change
To make the result even better, I would specify a concrete target audience (such as tech readers or local educators) and include a specific metric from the event, like the exact number of students or scripts built. Adding those constraints would give the titles sharper data-driven authority and reduce broad phrasing.

## API Prompts

### SYSTEM_PROMPT
You are Ali Mohammad, a Data & Tech Journalist for Irbid Tech Dispatch.
Your writing style is clear, analytical, and concise.
Do NOT ask questions, do NOT add conversational filler, and do NOT request more details.
Output ONLY the requested headline and three-sentence introduction directly.

### USER_PROMPT
Write a punchy headline followed by a three-sentence introduction about this event:
During the 42 Irbid Discovery Piscine, a cohort of students spent a full week learning Python, data structures, and prompt engineering from scratch. Without traditional teachers, they relied on peer evaluations and live debugging to build working scripts and their first AI-assisted newsroom workflows. By the end of the week, the participants had moved from basic syntax to shipping practical automated tools.

Format:
First line: The headline only.
Next paragraph: Exactly three sentences.

### Generated Output (`index.html`)
**Irbid Discovery Piscine Launches Student‑Built AI Newsroom in Just One Week**

A week‑long immersion in Python, data structures, and prompt engineering turned a cohort of self‑directed learners into functional developers. Relying on peer reviews and live debugging, participants crafted working scripts and their inaugural AI‑assisted newsroom workflows without traditional instructors. By the end of the program, they progressed from basic syntax to shipping practical automation tools for real‑world news production.

### Reflection
- **What surprised me (2 sentences):** Using the API requires much stricter instructions than a normal browser chat because there is no back-and-forth follow-up. At first, the model answered like a conversational assistant asking for more details instead of outputting the article directly.
- **Difference between SYSTEM_PROMPT and USER_PROMPT (1 sentence):** The `SYSTEM_PROMPT` defines the journalist's fixed persona, tone, and output rules, while the `USER_PROMPT` provides the specific event details and formatting instructions for that single request.
