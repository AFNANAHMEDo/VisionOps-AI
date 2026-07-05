import chromadb

client = chromadb.PersistentClient(path="vectordb/chroma_data")

collection = client.get_or_create_collection(
    name="video_events"
)


def store_timeline(timeline):
    """
    Stores every timeline event inside ChromaDB.
    """

    # Prevent duplicates if you rerun
    try:
        collection.delete(ids=[str(i) for i in range(len(timeline))])
    except:
        pass

    for i, event in enumerate(timeline):

        document = f"""
Timestamp: {event['timestamp']}

Detected Objects:
{", ".join(event['objects'])}
"""

        collection.add(
            ids=[str(i)],
            documents=[document],
            metadatas=[{
                "timestamp": event["timestamp"]
            }]
        )


def search_events(query, k=5):

    results = collection.query(
        query_texts=[query],
        n_results=k
    )

    return results["documents"][0]