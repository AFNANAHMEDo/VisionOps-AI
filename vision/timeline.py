import json
from vision.extractor import extract_frames
from vision.detector import detect_objects


def build_timeline(video_path,output_path):
    """Building a timeline JSON from a video
    Inputs are teh  
    video_path:path of the input vieo
    output path is the path of the Json file built in this function 
    we just save the JSON in that path and return nothimg here"""
    frames=extract_frames(video_path)#this will give us the tuple of tuples(frame_number,image)
    timeline=[]
    for timestamp,frame in frames:#frame ek img hai in opencv format 
        objects=detect_objects(frame)#here the list is return by the detect_objects function 
        minute=timestamp//60
        second=timestamp%60
        formatted_time = f"{minute:02}:{second:02}"
        timeline.append({
            "timestamp":formatted_time,
            "objects":objects}
        )
    with open(output_path,"w") as file:
        json.dump(timeline,file,indent=4)

    return timeline


