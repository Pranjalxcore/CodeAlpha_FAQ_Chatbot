"""Chat interface for the FAQ bot."""
import streamlit as st

from chatbot import FAQBot

st.set_page_config(page_title="CodeAlpha FAQ Bot", page_icon="💬")
st.title("💬 CodeAlpha FAQ Bot")
st.caption("Ask me about the AI internship.")

bot = st.cache_resource(FAQBot)()
st.session_state.setdefault("messages", [])

with st.sidebar:
    st.subheader("Try asking")
    examples = ["How many tasks do I need?", "What perks will I get?", "How do I submit?"]
    picked = None
    for example in examples:
        if st.button(example, width="stretch"):
            picked = example
    if st.button("Clear chat", type="primary", width="stretch"):
        st.session_state.messages = []

question = st.chat_input("Type your question") or picked
if question:
    answer, score = bot.reply(question)
    st.session_state.messages += [("user", question, None), ("assistant", answer, score)]

for role, text, score in st.session_state.messages:
    with st.chat_message(role):
        st.markdown(text.replace("\n", "  \n"))
        if score is not None:
            st.caption(f"Match score: {score:.0%}")
