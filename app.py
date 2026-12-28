
import streamlit as st
from PIL import Image, ImageEnhance, ImageFilter
import io


logo = Image.open("/Users/shahmeenroshan/NatureZest/logo.jpeg")

st.set_page_config(
    page_title="NatureZest Studio",
    page_icon=logo,
    layout="wide"
)


col1, col2 = st.columns([1, 5])

with col1:
    st.image(logo, width=110)

with col2:
    st.title("NatureZest Studio")
    st.write(
        "A simple photo editor inspired "
        "by my love for nature."
    )

st.divider()

uploaded_file = st.file_uploader(
    "Upload your photograph",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    original = Image.open(uploaded_file).convert("RGB")
    edited = original.copy()

    st.sidebar.header("Edit Your Photo")

    brightness = st.sidebar.slider(
        "Brightness", 0.0, 2.0, 1.0
    )

    contrast = st.sidebar.slider(
        "Contrast", 0.0, 2.0, 1.0
    )

    saturation = st.sidebar.slider(
        "Saturation", 0.0, 2.0, 1.0
    )

    sharpness = st.sidebar.slider(
        "Sharpness", 0.0, 3.0, 1.0
    )

    edited = ImageEnhance.Brightness(
        edited
    ).enhance(brightness)

    edited = ImageEnhance.Contrast(
        edited
    ).enhance(contrast)

    edited = ImageEnhance.Color(
        edited
    ).enhance(saturation)

    edited = ImageEnhance.Sharpness(
        edited
    ).enhance(sharpness)

    photo_filter = st.sidebar.selectbox(
        "Choose a filter",
        [
            "Natural",
            "Black and White",
            "Soft Blur",
            "Vibrant Nature"
        ]
    )

    if photo_filter == "Black and White":
        edited = edited.convert("L")

    elif photo_filter == "Soft Blur":
        edited = edited.filter(
            ImageFilter.GaussianBlur(2)
        )

    elif photo_filter == "Vibrant Nature":
        edited = ImageEnhance.Color(
            edited
        ).enhance(1.5)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original")
        st.image(original)

    with col2:
        st.subheader("Edited")
        st.image(edited)


    buffer = io.BytesIO()
    edited.save(buffer, format="PNG")

    st.download_button(
        "Download Edited Photo",
        data=buffer.getvalue(),
        file_name="naturezest_edited.png",
        mime="image/png"
    )

else:
    st.info("Upload a photograph to get started.")


st.divider()

st.subheader("About NatureZest")

st.write(
    "NatureZest started as my photography account "
    "where I share nature and landscape photographs. "
    "I created this simple application while learning "
    "Python to explore how programming can be used "
    "in photography."
)

st.caption("My first Python project | NatureZest")
