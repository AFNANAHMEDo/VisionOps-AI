import cv2 as cv2
#this is a lib in opencv

#defining a function with the doc strings now whcih will take the video as an input 


def extract_frames(video_path):
    """ Extratx 1 frame every second in the video 
      Arguments:
      video_path (str): path to the video file

      list:list of tuples ypu have to return (timestamp,frame)"""
      
    Videosobj=cv2.VideoCapture(video_path)
    #cv2.VideoCapture is a function call in the cv2 library
    if not Videosobj.isOpened():
        raise Exception("Could not open video fck off....!")
    FRAMES=[]
    current_frame=0
    fps=int(Videosobj.get(cv2.CAP_PROP_FPS)) #INE FPS NIKAAL KE DETA
    while True:
        Success,frame=Videosobj.read()
        #Videosobj.read() is a function in the cv2 library which is used to read the video frame by frame
        #it returns the 2 values success=frame capture hua ki nhi ,frame=array of RGB values 
        if not Success :#frame is an obj of img of current video frame
            break
        if current_frame%fps==0:#this is for 1 frame shall be captured every second 
            Time_stamp=current_frame//fps
            FRAMES.append((Time_stamp, frame))
        current_frame+=1

    Videosobj.release()
    return FRAMES




