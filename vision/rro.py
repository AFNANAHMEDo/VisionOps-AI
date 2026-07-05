from vision.extractor import extract_frames

frames = extract_frames("uploads/video.mp4")

print("Frames extracted:", len(frames))

for timestamp, frame in frames:
    print(timestamp)