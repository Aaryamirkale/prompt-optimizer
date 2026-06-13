import streamlit as st
import re
import os
from prompt_data import (
    CHATGPT_PATTERNS, IMAGE_PATTERNS,
    CODING_PATTERNS, VIDEO_PATTERNS, FALLBACK_PATTERNS
)

st.set_page_config(
    page_title="Prompt Optimizer",
    page_icon="✨",
    layout="centered"
)

st.markdown("""
<style>
    .tool-description { font-size: 13px; color: #888; margin-top: 4px; margin-bottom: 16px; }
    .tip-box {
        background: #eef4ff;
        border-left: 3px solid #4a7bff;
        border-radius: 0 8px 8px 0;
        padding: 10px 16px;
        font-size: 14px;
        color: #2d4a99;
        margin-bottom: 20px;
    }
    .prompt-label {
        font-size: 11px;
        font-weight: 700;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        margin-bottom: 6px;
    }
    .stTextArea textarea { font-size: 15px !important; }
    .stCodeBlock { border-radius: 10px !important; }
</style>
""", unsafe_allow_html=True)

st.title("✨ Prompt Optimizer")
st.markdown("**Not sure how to talk to AI?** Just describe what you want in plain English — we'll turn it into a powerful prompt for you.")
st.markdown("---")

TOOL_OPTIONS = {
    "💬 ChatGPT / general AI": {
        "key": "chatgpt",
        "description": "ChatGPT, Claude, Gemini, or any AI chatbot",
        "patterns": CHATGPT_PATTERNS
    },
    "🎨 Image generation (Midjourney, DALL-E)": {
        "key": "image",
        "description": "Midjourney, DALL-E, Stable Diffusion, Adobe Firefly",
        "patterns": IMAGE_PATTERNS
    },
    "💻 Coding AI (Copilot, Cursor)": {
        "key": "coding",
        "description": "GitHub Copilot, Cursor, Codeium, or similar tools",
        "patterns": CODING_PATTERNS
    },
    "🎬 Video AI (Sora, Runway)": {
        "key": "video",
        "description": "Sora, Runway, Pika, Kling, or similar tools",
        "patterns": VIDEO_PATTERNS
    },
}

selected_tool_label = st.selectbox(
    "Which AI tool are you using?",
    options=list(TOOL_OPTIONS.keys()),
    index=0
)

selected_tool = TOOL_OPTIONS[selected_tool_label]
st.markdown(f"<div class='tool-description'>Works for: {selected_tool['description']}</div>", unsafe_allow_html=True)

user_input = st.text_area(
    "What do you want to do? (describe in plain words)",
    placeholder="e.g. I want to make a logo for my bakery that feels warm and cozy\ne.g. I want to write a resignation letter that's professional but friendly\ne.g. I want to build a simple to-do app in Python",
    height=120
)

st.markdown("<div style='margin-top: 8px'></div>", unsafe_allow_html=True)
generate_btn = st.button("✨ Generate optimized prompts", type="primary", use_container_width=True)


def find_best_pattern(user_text, patterns):
    user_lower = user_text.lower()
    best_match = None
    best_score = 0
    for pattern in patterns:
        score = sum(1 for kw in pattern["keywords"] if kw in user_lower)
        if score > best_score:
            best_score = score
            best_match = pattern
    return best_match


def fill_prompt(template, user_text):
    context = user_text.strip().rstrip(".")
    return template.replace("{context}", context)


if generate_btn:
    if not user_input.strip():
        st.warning("Please describe what you want to do first.")
    else:
        tool_key = selected_tool["key"]
        patterns = selected_tool["patterns"]

        matched = find_best_pattern(user_input, patterns)

        if matched:
            tip = matched["tip"]
            variations = matched["variations"]
        else:
            fallback = FALLBACK_PATTERNS[tool_key]
            tip = fallback["tip"]
            variations = fallback["variations"]

        st.markdown("---")
        st.markdown(f"<div class='tip-box'>💡 {tip}</div>", unsafe_allow_html=True)
        st.markdown("**Your 3 ready-to-use prompts:**")
        st.markdown("<div style='margin-top: 8px'></div>", unsafe_allow_html=True)

        for v in variations:
            filled = fill_prompt(v["prompt"], user_input)
            st.markdown(f"<div class='prompt-label'>{v['label']}</div>", unsafe_allow_html=True)
            st.code(filled, language=None)

        st.markdown("<div style='font-size:13px; color:#888; margin-top:4px;'>💡 Tip: Click the copy icon on the top-right of each box to copy the prompt instantly.</div>", unsafe_allow_html=True)
