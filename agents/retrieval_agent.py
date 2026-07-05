from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq

load_dotenv()

# Embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load existing Chroma DB
db = Chroma(
    collection_name="visionops",
    persist_directory="chroma_db",
    embedding_function=embeddings,
)

retriever = db.as_retriever(search_kwargs={"k": 3})

# LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)


def ask_video(question: str):
    # Retrieve relevant documents
    docs = retriever.invoke(question)

    # Combine retrieved context
    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are VisionOps AI.

Answer ONLY using the CCTV timeline below.

Timeline:
{context}

Question:
{question}

If the answer is not present in the timeline, say:
"I could not find that information in the video."
"""

    response = llm.invoke(prompt)

    return response.content