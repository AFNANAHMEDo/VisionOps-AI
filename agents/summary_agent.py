from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


def summarize_timeline(timeline):
    prompt = f"""
You are VisionOps AI.

You are analyzing CCTV object detections.

Use ONLY the information explicitly present in the timeline.

Rules:
- Do NOT infer actions like watching TV, cooking, working, sleeping, eating, talking, etc.
- Only describe what was detected.
- If information is unavailable, say so.
- Do not make assumptions.

Timeline:
{timeline}

Generate a report with the following sections:

1. Overall Summary
2. Objects Detected
3. Important Timestamps
4. Observations

Only include facts supported by the timeline.
"""

    response = llm.invoke(prompt)

    return response.content