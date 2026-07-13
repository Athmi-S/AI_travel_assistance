import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config()
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #E3F2FD, #F5F7FA, #E8F5E9);
}

/* Chat messages */
[data-testid="stChatMessage"] {
    border-radius: 15px;
    padding: 12px;
    margin-bottom: 10px;
    background-color: rgba(255,255,255,0.7);
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
}

/* Chat input box */
.stChatInput {
    border-radius: 15px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(to bottom, #4CAF50, #2196F3);
    color: white;
}

/* Buttons */
.stButton>button {
    background-color: #2196F3;
    color: white;
    border-radius: 10px;
    border: none;
}

.stButton>button:hover {
    background-color: #1976D2;
    color: white;
}

/* Title */
h1 {
    color: #1565C0;
}

/* Subheadings */
h3 {
    color: #2E7D32;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<div style="
background: linear-gradient(90deg,#2196F3,#4CAF50);
padding:20px;
border-radius:15px;
color:white;
text-align:center;
margin-bottom:20px;">

<h2>🌍 Plan Your Perfect Journey</h2>

<p>Discover destinations, create itineraries, estimate budgets, and explore travel recommendations with AI.</p>

</div>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="AI Travel Assistant",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AI Travel Assistant")
st.write("Ask me anything about travel!")
st.markdown("""Welcome!! I'm your AI travel assistant.I can help you with:
            - Trip planning
            - Suggesting places to visit
            - Recommending hotels and restaurants
            - Providing transport options""")
with st.sidebar:
    st.title("AI travel assistant")
    st.markdown("temples, beaches, mountains, cities, and more")
    st.write("trip planning")
    st.write("suggesting places to visit")
    st.markdown("-----")
    st.info("powered by Groq AI+LlaMA 3.3-70B model")

# Conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Type your travel question...")

if prompt:

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        messages = [
            {
                "role": "system",
                "content": "You are a helpful AI Travel Assistant. Help users plan trips, suggest places, hotels, restaurants, transport, budgets, and travel tips."
            }
        ]

        messages.extend(st.session_state.messages)

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.7,
            max_tokens=1024
        )

        reply = response.choices[0].message.content

        st.session_state.messages.append(
            {"role": "assistant", "content": reply}
        )

        with st.chat_message("assistant"):
            st.markdown(reply)

    except Exception as e:
        st.error(f"Error: {e}")

# Clear chat
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()