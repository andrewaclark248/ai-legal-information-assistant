from openai import OpenAI
import streamlit as st
from pathlib import Path

client = OpenAI(
    api_key=st.secrets["OPENAI_API_KEY"]
)

# Create a vector store
vector_store = client.vector_stores.create(
    name="Michigan Landlord Tenant Sources"
)

print("Vector store created:")
print(vector_store.id)

# Find PDFs in documents/
document_folder = Path("documents")

pdf_files = list(document_folder.glob("*.pdf"))

if not pdf_files:
    raise RuntimeError("No PDF files found in documents/")

# Open the PDFs
file_streams = [open(path, "rb") for path in pdf_files]

try:
    file_batch = client.vector_stores.file_batches.upload_and_poll(
        vector_store_id=vector_store.id,
        files=file_streams
    )

    print("Upload status:", file_batch.status)
    print("Files:", file_batch.file_counts)

finally:
    for file in file_streams:
        file.close()

print("\nSAVE THIS VECTOR STORE ID:")
print(vector_store.id)

# python setup_documents.py