"""Streamlit interface for uploading and previewing an original image."""
from io import BytesIO
import streamlit as st
from PIL import Image, UnidentifiedImageError

def render_upload():
    """Show the upload interface and return a valid uploaded file or None."""
    st.subheader("Upload an image")
    uploaded_file = st.file_uploader(
        "Choose a JPG or PNG image",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=False,
        key="image_upload",
    )
    if uploaded_file is None:
        st.info("Choose a JPG or PNG image to get started.")
        return None

    file_bytes = uploaded_file.getvalue()
    file_name = (uploaded_file.name or "").lower()
    if not file_name.endswith((".jpg", ".jpeg", ".png")):
        st.error("Unsupported file type. Please choose a JPG or PNG image.")
        return None

    try:
        with Image.open(BytesIO(file_bytes)) as image:
            image.verify()
        with Image.open(BytesIO(file_bytes)) as image:
            image.load()
    except (UnidentifiedImageError, OSError, ValueError):
        st.error("This file could not be opened as an image. Please choose a valid JPG or PNG file.")
        return None

    st.image(file_bytes, caption="Original image", use_container_width=True)
    st.success("Image ready.")
    return uploaded_file
