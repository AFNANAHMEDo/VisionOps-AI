from ultralytics import YOLO 
model=YOLO("yolov8n.pt")


def detect_objects(F):#Frame =F here
    """Detect objects of 1 frame 
     Input will be FRAME :OPENCV image 
     Returns List of Unique detected Objects"""


    R=model(F)
    DetectedOBJ=[]
    for r in R:
        for box in r.boxes:
            class_id=int(box.cls[0])
            class_name=model.names[class_id]
            DetectedOBJ.append(class_name)
    DetectedOBJ=list(set(DetectedOBJ))
    return DetectedOBJ
    

