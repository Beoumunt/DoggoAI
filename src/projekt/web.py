import torch
import streamlit as st

from PIL import Image, UnidentifiedImageError
from projekt.model import load_model

def web():
    st.title("Rozpoznawanie rasy psa")
    uploaded_image = st.file_uploader(
        "Wybierz zdjęcie",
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
        with st.spinner("Analizuję zdjęcie..."):
            processor, model = load_model()
            inputs = processor(images=image, return_tensors="pt")

            with torch.inference_mode():
                logits = model(**inputs).logits[0]
                probabilities = torch.softmax(logits, dim=-1)
                score, class_index = probabilities.max(dim=0)

        breed = model.config.id2label[class_index.item()].replace("_", " ")
        st.success(f"Najbardziej prawdopodobna rasa: {breed}")
        st.caption(f"Wynik modelu: {score.item():.1%}")