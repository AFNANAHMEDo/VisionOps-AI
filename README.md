
## 🎥 VisionOps AI

Chat with your CCTV footage using  Multi Agent AI Systems ..

## Features

1.Video Upload
2.Frame Extraction (OpenCV)
3.Object Detection (YOLOv8)
4.📄 Timeline Generation
5. RAG with ChromaDB
6.🤖 Multi-Agent Architecture
7. Retrieval Agent
8. Summary Agent
9. LangGraph Supervisor
10. Streamlit UI

## Tech Stack

- Python
- OpenCV
- YOLOv8
- LangChain
- LangGraph
- ChromaDB
- Sentence Transformers
- Groq API
- Streamlit

## Architecture

Upload Video
->Video Agent
->Timeline JSON
->ChromaDB
->Supervisor Agent
I->>Retrieval Agent
I->>Summary Agent
->
Final Response