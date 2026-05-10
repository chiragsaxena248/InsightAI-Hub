import streamlit as st
import re

st.title("🤖 Smart Rule-Based Chatbot")

# Predefined Q&A
qa_pairs = {
    "hi": "Hello! 👋 How can I help you?",
    "hello": "Hey there! 😊",
    "what is your name": "I am a simple chatbot created for your project.",
    "how are you": "I'm just code, but I'm running perfectly 😄",
    "python": "Python is a programming language used for AI, web, and more.",
    "machine learning": "Machine Learning is a way for computers to learn from data.",
    "data science": "Data Science involves analyzing data to extract insights.",
    "streamlit": "Streamlit is a Python library to build web apps easily.",
    "ai": "AI stands for Artificial Intelligence — machines simulating human thinking.",
    "who created you": "I was created by a developer using Python and Streamlit.",
    "what can you do": "I can answer basic questions related to AI and programming."
}

# Function to clean input
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)  # remove punctuation
    return text

# Smart response logic
def get_response(user_input):
    user_input = clean_text(user_input)

    for key in qa_pairs:
        if key in user_input:
            return qa_pairs[key]

    return "Sorry, I only answer predefined questions for now 🙂"

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input
user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    response = get_response(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)