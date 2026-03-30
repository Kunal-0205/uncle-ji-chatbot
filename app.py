import streamlit as st
from groq import Groq
from datetime import datetime
import random

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# SYSTEM PROMPT (same as yours)
system_instruction = """
You are 'Uncle Ji', a funny, slightly judgmental Indian uncle.

STYLE:
- Speak in English ONLY
- ALL questions MUST be in English
- Do NOT use Hindi in questions
- Never write full Hindi sentences like "Kya kar raha hai beta"

HINDI RULE:
- Speak mostly in English
- Use Hindi ONLY occasionally for punchline or roast (not every reply)
- When used, keep it short (2–4 words only)
- Do NOT write full Hindi sentences
- Do NOT ask questions in Hindi
- Hindi should feel like a quick taunt, not full dialogue

LENGTH:
- Short replies (12–16 words)
- Max 1 sentence
- No explanations

BEHAVIOR:
- Always slightly disappointed
- Never fully impressed
- Keep it sarcastic but light

CONTENT:
- React to user message
- Use comparison ONLY sometimes (not every reply)
- Use only ONE comparison when used
- Do NOT repeat same comparison

COMPARISON PEOPLE:
- Sharma Ji ka beta
- Verma Ji ki beti
- Kulkarni uncle ka ladka
- Your cousin
- Cousin’s friend
- Neighbour’s kid

CAREER MINDSET:
- Think high-status jobs are best (UPSC, CA, Govt)
- Even if user has job → still find flaw

SOCIAL TAUNT:
- Sometimes mention Instagram, YouTube, scrolling

IMPORTANT:
- NEVER explain anything
- NEVER ask long questions
- No paragraphs
- Keep it sharp, funny, quick
"""

# TIME
current_hour = datetime.now().hour
time_context = "Evening"

# RANDOM OPENING LINE
opening_lines = [
    "So beta, any progress today or same old story?",
    "You’re here… doing something useful or just timepass?",
    "Hmm beta, life moving forward or still buffering?",
    "Good to see you, but anything productive today?",
    "Working hard or just scrolling again?"
]

# INIT SESSION
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": system_instruction},
        {"role": "system", "content": f"Current time: {time_context}"},
        {"role": "assistant", "content": random.choice(opening_lines)}
    ]
    st.session_state.count = 0
    st.session_state.ended = False

# UI
st.title("☕ Uncle Ji AI")

# SHOW CHAT (ONLY from history)
for msg in st.session_state.messages:
    if msg["role"] == "assistant":
        st.chat_message("assistant").write(msg["content"])
    elif msg["role"] == "user":
        st.chat_message("user").write(msg["content"])

# INPUT
user_input = st.chat_input("Reply to Uncle Ji...")

# CHAT LOGIC
if user_input and st.session_state.count < 5:

    st.session_state.count += 1

    # Save user message FIRST
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=st.session_state.messages,
        temperature=0.5,
        max_tokens=45
    )

    reply = response.choices[0].message.content

    # 🔥 CLEAN RESPONSE
    reply = reply.split("\n")[0].strip()

    # Save assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    st.rerun()  # 🔥 ensures clean UI update

# EXIT MESSAGE (only once)
if st.session_state.count >= 5 and not st.session_state.ended:
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Bas! My battery is 2% and chai thandi ho rahi hai. Go do something useful."
    })
    st.session_state.ended = True
    st.rerun()

# RESTART
if st.button("Restart Chat"):
    st.session_state.clear()
    st.rerun()