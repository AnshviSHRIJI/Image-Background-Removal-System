"""Standalone demonstration of the image upload interface."""
import streamlit as st
from upload_ui import render_upload

st.set_page_config(page_title="Image Upload Demo", page_icon="🖼️")
st.title("Image Background Removal System")
st.write("Upload an image to see the original-image preview.")
uploaded_image = render_upload()

if uploaded_image is not None:
    st.caption(f"Selected file: {uploaded_image.name}")
    st.caption(f"Uploaded size: {len(uploaded_image.getvalue())} bytes")

# Background processing and result downloading are handled separately.
