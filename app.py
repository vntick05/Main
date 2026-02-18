from pathlib import Path
import tempfile

import cv2
import streamlit as st
import supervision as sv
from ultralytics import YOLO


st.set_page_config(page_title="Person Detector FMV", layout="wide")
st.title("Person Detector (Full-Motion Video)")
st.write("Upload a video, click **Run detection**, and download the processed result.")


@st.cache_resource
def load_model(model_name: str):
    return YOLO(model_name)


def process_video(input_path: Path, output_path: Path, model_name: str, conf: float) -> tuple[int, int]:
    model = load_model(model_name)
    tracker = sv.ByteTrack()
    box_annotator = sv.BoxAnnotator()
    label_annotator = sv.LabelAnnotator()

    cap = cv2.VideoCapture(str(input_path))
    if not cap.isOpened():
        raise RuntimeError(f"Could not open uploaded file: {input_path}")

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))

    frame_count = 0
    detection_count = 0

    progress = st.progress(0.0, text="Processing video...")
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        result = model(frame, classes=[0], conf=conf, verbose=False)[0]
        detections = sv.Detections.from_ultralytics(result)
        detections = tracker.update_with_detections(detections)

        labels = []
        for score, tid in zip(detections.confidence, detections.tracker_id):
            person_id = int(tid) if tid is not None else -1
            labels.append(f"person #{person_id} {score:.2f}")

        detection_count += len(detections)

        annotated = box_annotator.annotate(scene=frame.copy(), detections=detections)
        annotated = label_annotator.annotate(
            scene=annotated,
            detections=detections,
            labels=labels,
        )

        writer.write(annotated)
        frame_count += 1

        if total_frames > 0:
            progress.progress(min(frame_count / total_frames, 1.0), text=f"Processed {frame_count}/{total_frames} frames")

    cap.release()
    writer.release()
    progress.empty()
    return frame_count, detection_count


with st.sidebar:
    st.header("Settings")
    model_name = st.selectbox("Model", ["yolo11n.pt", "yolo11s.pt", "yolo11m.pt"], index=0)
    conf = st.slider("Confidence threshold", 0.1, 0.9, 0.35, 0.05)

uploaded_file = st.file_uploader("Upload video", type=["mp4", "mov", "avi", "mkv"])

if uploaded_file is not None:
    st.video(uploaded_file)

    if st.button("Run detection", type="primary"):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_dir_path = Path(tmp_dir)
            input_path = tmp_dir_path / uploaded_file.name
            output_path = tmp_dir_path / "output.mp4"

            input_path.write_bytes(uploaded_file.getbuffer())

            with st.spinner("Running YOLO + ByteTrack..."):
                frames, detections = process_video(input_path, output_path, model_name, conf)

            st.success(f"Done. Processed {frames} frames with {detections} person detections.")
            st.video(str(output_path))
            st.download_button(
                label="Download processed video",
                data=output_path.read_bytes(),
                file_name="person_detection_output.mp4",
                mime="video/mp4",
            )
else:
    st.info("Upload a video file to get started.")
