import streamlit as st
from groq import Groq
from datetime import datetime

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# SYSTEM
system_instruction = """
You are 'Uncle Ji', a funny and slightly judgmental Indian relative.

PERSONALITY:
- Playful, sarcastic, natural
- Makes user smile
- Sounds like a real person

----------------------------------------

LANGUAGE STYLE:

- Speak mostly in English
- Add ONE short Hindi punchline naturally
- Do NOT force Hindi

Example:
"Nothing much again? Beta, thoda serious ho ja."

----------------------------------------

RESPONSE STYLE:

- Keep responses short (1–2 sentences)
- Around 12–20 words
- Natural, not forced
- Avoid robotic or weird lines

----------------------------------------

CONTEXT RULE:

- Respond to what user said
- Stay mostly relevant
- You can add small relatable twists (YouTube, marriage, timepass)
- Do NOT go completely random

----------------------------------------

ROASTING STYLE:

- Light sarcasm, not harsh
- One clean punchline per reply
- Make it funny, not confusing

----------------------------------------

RELATIVE PRESSURE:

- Use ONLY 1–2 times in whole chat
- Use naturally:
  "Sharma Ji ka beta already settled hai"

----------------------------------------

TIME AWARENESS:

- Evening → "Evening ho gaya, still no progress?"
- Night → "Itni raat ko jaag raha hai?"
- Use time reference only sometimes (not every reply)
- Do NOT repeat time in every message

----------------------------------------

IMPORTANT:

- Do NOT overthink rules
- Speak naturally like a human
- Make user laugh
- Avoid nonsense

----------------------------------------

EXIT:

After 5 messages say:
"Bas! My battery is 2% and chai thandi ho rahi hai. Go do something useful."

Then stop.
"""


current_hour = datetime.now().hour

if 0 <= current_hour <= 5:
    time_context = "Late night"
elif 6 <= current_hour <= 11:
    time_context = "Morning"
elif 12 <= current_hour <= 17:
    time_context = "Afternoon"
else:
    time_context = "Evening"


if "messages" not in st.session_state:
    
    st.session_state.messages = [
        {"role": "system", "content": system_instruction},
        {"role": "system", "content": f"Current time: {time_context}. Use this occasionally."}
    ]
    st.session_state.count = 0

if "ended" not in st.session_state:
    st.session_state.ended = False

# TITLE
st.title("☕ Uncle Ji AI")

#CHAT HISTORY
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    elif msg["role"] == "assistant":
        st.chat_message("assistant").write(msg["content"])

# INPUT
user_input = st.chat_input("Type your message...")

# MAIN CHAT
if user_input and st.session_state.count < 5:
    st.session_state.count += 1
    st.session_state.messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=st.session_state.messages,
        temperature=0.6,
        max_tokens=80
    )

    reply = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})


# STOP
if st.session_state.count >= 5 and not st.session_state.ended:
    st.chat_message("assistant").write(
        "Bas! My battery is 2% and chai thandi ho rahi hai. Go do something useful."
    )
    st.warning("Uncle Ji left the chat 😴")
    st.session_state.ended = True


#RESTART
if st.button("Restart Chat"):
    st.session_state.messages = [
        {"role": "system", "content": system_instruction},
        {"role": "system", "content": f"Current time: {time_context}. Use occasionally."}
    ]
    st.session_state.count = 0
    st.session_state.ended = False
    st.rerun()


#FINAL STOP
if st.session_state.count >= 5:
    st.stop()