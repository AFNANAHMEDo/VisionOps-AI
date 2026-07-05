from vision.timeline import build_timeline
from vectordb.chroma_manager import store_timeline

def process_video(video_path):
    """you ahve to process the video and give the json"""
    T=build_timeline(
        video_path=video_path,
        output_path="timelines/timeline.json"

    )
    store_timeline(T)
    return T
