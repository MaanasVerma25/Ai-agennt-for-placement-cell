import streamlit as st
from placement_chatbot import chatbot_response

# ── Page config ──────────────────────────────
st.set_page_config(
    page_title="Placement Cell Chatbot",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 College Placement Cell Assistant")
st.caption("Ask me anything about student placements, CGPA, skills, eligibility, and more.")
st.divider()

# ── Init chat history ─────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I am the Placement Cell Assistant.\nType 'help' to see what I can answer."}
    ]

# ── Display chat history ──────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── User input ────────────────────────────────
if prompt := st.chat_input("Ask a placement question..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get bot response
    response = chatbot_response(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)
