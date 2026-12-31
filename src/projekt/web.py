from pathlib import Path

import streamlit as st
from PIL import Image, UnidentifiedImageError

LOGO = Path(__file__).with_name("logo.png")


def web():
    st.set_page_config(page_title="DogooAI", page_icon=LOGO)
    st.logo(LOGO, size="large")
    st.title("ROZPOZNAJ RASE PSA!")
    uploaded_image = st.file_uploader(
        "Wybierz lub wklej zdjęcie",
        type=["jpg", "jpeg", "png", "webp"],
    )

    if uploaded_image is None:
        return

    try:
        image = Image.open(uploaded_image).convert("RGB")
    except UnidentifiedImageError:
        st.error("Nie udało się odczytać tego pliku jako obrazu.")
        return

    st.image(image, caption=uploaded_image.name)

    if st.button("Rozpoznaj rasę", type="primary"):
        from projekt.model import get_breed

        breed, score = get_breed(image)

        st.success(f"Najbardziej prawdopodobna rasa: {breed}")
        st.caption(f"Wynik modelu: {score.item():.1%}")
