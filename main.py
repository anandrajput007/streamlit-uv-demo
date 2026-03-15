import streamlit as st

st.title("UV + Streamlit Demo")

st.write("Enter text below and see it reversed.")

user_input = st.text_input("Enter text")

if st.button("Process"):
    reversed_text = user_input[::-1]
    st.success(f"Result: {reversed_text}")