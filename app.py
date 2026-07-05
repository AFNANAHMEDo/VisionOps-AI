import streamlit as st

from agents.video_agent import process_video
from agents.supervisor import app

st.set_page_config(
    page_title="VisionOps AI",
    page_icon="🎥"
)

st.title("🎥 VisionOps AI")
st.subheader("Chat with your CCTV Footage")

uploaded_file = st.file_uploader(
    "Upload a Video",
    type=["mp4", "avi", "mov"]
)

if uploaded_file:

    save_path = "uploads/video.mp4"

    with open(save_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("Video uploaded!")

    if st.button("Process Video"):

        with st.spinner("Processing..."):

            process_video(save_path)

        st.success("Video processed!")

st.divider()

question = st.text_input("Ask a question about the video")

if st.button("Ask"):

    if question:

        response = app.invoke(
            {
                "question": question
            }
        )

        st.write(response["answer"])