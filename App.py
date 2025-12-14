import streamlit as st
from PIL import Image
import io

# App config
st.set_page_config(
    page_title="Skool Header Image Resizer",
    layout="centered"
)

st.title("Skool Header Image Resizer")
st.write("Upload any image and resize it to **1460 × 752** (Skool header size).")

TARGET_WIDTH = 1460
TARGET_HEIGHT = 752

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png", "webp"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")

    st.subheader("Original Image")
    st.image(image, use_container_width=True)

    # Resize image
    resized_image = image.resize(
        (TARGET_WIDTH, TARGET_HEIGHT),
        Image.LANCZOS
    )

    st.subheader("Resized Image (1460 × 752)")
    st.image(resized_image, use_container_width=True)

    # Save to buffer for download
    buffer = io.BytesIO()
    resized_image.save(buffer, format="JPEG", quality=95)
    buffer.seek(0)

    st.download_button(
        label="Download Skool Header Image",
        data=buffer,
        file_name="skool_header_1460x752.jpg",
        mime="image/jpeg"
    )
