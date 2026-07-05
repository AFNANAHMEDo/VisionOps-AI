import json

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def build_chroma(timeline_path):
    """
    Read timeline.json and store every event as a document in ChromaDB.
    """

    with open(timeline_path, "r") as file:
        timeline = json.load(file)

    documents = []

    for event in timeline:

        text = f"""
Timestamp: {event['timestamp']}

Objects Detected:
{', '.join(event['objects'])}
"""

        documents.append(
            Document(
                page_content=text,
                metadata={
                    "timestamp": event["timestamp"],
                    "objects": event["objects"]
                }
            )
        )

    vector_db = Chroma(
        collection_name="visionops",
        embedding_function=embeddings,
        persist_directory="chroma_db"
    )

    vector_db.add_documents(documents)

    return vector_db