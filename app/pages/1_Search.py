import streamlit as st
import os
from search_engine import search_image

st.title("🔍 Jewellery Reverse Image Search")

category = st.selectbox(
    "Select category",
    ["ring", "earring", "bracelet", "necklace"]
)

uploaded = st.file_uploader(
    "Upload query image",
    type=["jpg", "jpeg", "png"]
)

if uploaded:
    os.makedirs("uploads", exist_ok=True)
    img_path = os.path.join("uploads", uploaded.name)

    with open(img_path, "wb") as f:
        f.write(uploaded.read())

    st.image(img_path, caption="Query Image", width=300)

    if st.button("Search Similar Images"):
        results = search_image(img_path, category)

        st.subheader("Results")
        for path, score in results:
            st.image(path, caption=f"Score: {score:.3f}", width=200)

if not results:
    st.warning("No similar images found")

