import streamlit as st

st.title("💬 Feedback")

name = st.text_input("Your Name")
message = st.text_area("Your Feedback")

if st.button("Submit"):
    if name and message:
        st.success("Thank you for your feedback!")
    else:
        st.error("Please fill all fields")
