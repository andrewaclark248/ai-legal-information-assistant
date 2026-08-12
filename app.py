import streamlit as st

st.title("⚖️ Michigan Legal Information Assistant")

st.info(
    "This application provides general legal information "
    "and does not provide legal advice."
)

question = st.chat_input(
    "Ask a Michigan landlord-tenant question..."
)

if question:

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        st.write(
            "This is where the AI-generated answer will appear."
        )

        st.write("**Sources:**")
        st.write("- Michigan Legislature")
        st.write("- Michigan Courts")