Prompt Optimizer
A lot of people want to use AI tools but don't know how to talk to them. They type something vague, get a mediocre response, and assume AI just isn't that useful. This tool fixes that.
You describe what you want in plain English — the way you'd explain it to a friend — and the app turns it into a well-structured, optimized prompt you can copy and paste directly into any AI tool.
Live demo: [https://prompt-optimizer-cobkpvesabah7bm3tqr6vv.streamlit.app/]
What it does
●	Takes plain language input from the user (e.g. "I want to write a professional email declining a job offer")
●	Detects the intent using keyword matching across a curated library of prompt patterns
●	Returns 3 prompt variations with different tones and approaches — concise, detailed, storytelling, formal, etc.
●	Works across 4 AI tool categories: general chatbots, image generation, coding assistants, and video AI
No login. No API key. No cost. Just paste the prompt and go.
Why I built this
I kept seeing the same problem — people trying AI tools, getting bad results, and giving up. The issue wasn't the AI. It was the prompts. Most people don't know that how you phrase a request completely changes what you get back.
I wanted to build something that removes that barrier entirely, especially for people who aren't technical.
How it works
Instead of calling an external AI API (which costs money and has rate limits), this app uses a hand-curated pattern matching system built entirely in Python.
The core logic lives in prompt_data.py — a library of prompt templates organized by tool type and use case. Each pattern has a set of trigger keywords and 3 pre-engineered prompt variations. When a user submits their input, the app scores each pattern by how many keywords match and returns the best fit.
User input  →  keyword scoring  →  best pattern match  →  fill template  →  display 3 variations
If nothing matches well enough, it falls back to a set of general-purpose prompts that work for any use case.
Stack:
●	Python
●	Streamlit (UI + hosting)
●	No external APIs or dependencies beyond Streamlit itself
Running it locally
git clone https://github.com/Aaryamirkale/prompt-optimizer.git
cd prompt-optimizer
pip install streamlit
streamlit run app.py
Project structure
app.py              — Main Streamlit app and UI logic
prompt_data.py      — Prompt pattern library (the core data layer)
requirements.txt    — Dependencies
What's next
●	Adding more pattern categories (music AI, presentation tools, research assistants)
●	Smarter matching using TF-IDF or lightweight NLP instead of simple keyword scoring
●	User feedback loop to improve pattern quality over time
About
Built by Aarya Rajesh — M.S. Information Systems, Syracuse University.
