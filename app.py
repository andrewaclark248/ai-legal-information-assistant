import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=st.secrets["OPENAI_API_KEY"]
)
vector_store_id = st.secrets["VECTOR_STORE_ID"]
SOURCE_TITLES = {
    "tenantlandlord.pdf":
        "A Practical Guide for Tenants and Landlords — Michigan Legislature",

    "mcl-act-348-of-1972.pdf":
        "Landlord and Tenant Relationships Act, 1972 PA 348 — Michigan Legislature",
}

st.title("Michigan Landlord-Tenant Legal Information Assistant")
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

        response = client.responses.create(
            model="gpt-5-mini",

            instructions="""
            You are a legal information assistant focused on
            Michigan landlord-tenant law.

            Answer using the approved Michigan legal documents
            available through file search.

            When the source contains a relevant Michigan statute,
            identify the applicable MCL section when appropriate.
            Do not invent statute numbers or citations.

            Provide general legal information only.
            Do not provide personalized legal advice.

            If the question is outside Michigan landlord-tenant law,
            politely explain that it is outside the scope of this assistant.

            If the available sources do not contain enough information
            to answer confidently, clearly say so.

            Encourage the user to consult a qualified Michigan attorney
            when individualized legal advice is appropriate.

            Write answers in clear language that a non-lawyer can understand.
            """,

            input=question,

            tools=[
                {
                    "type": "file_search",
                    "vector_store_ids": [vector_store_id]
                }
            ]
        )

    with st.chat_message("assistant"):
        st.write(response.output_text)

        cited_files = set()

        for item in response.output:
            if item.type == "message":
                for content in item.content:
                    if content.type == "output_text":
                        for annotation in content.annotations:
                            if annotation.type == "file_citation":
                                cited_files.add(annotation.filename)

        if cited_files:
            st.write("**Sources:**")

            for filename in cited_files:
                display_name = SOURCE_TITLES.get(filename, filename)
                st.write(f"- {display_name}")