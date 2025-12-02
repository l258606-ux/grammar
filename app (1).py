import streamlit as st
import requests

st.title("Grammar Checker (Cloud)")

text = st.text_area("Enter text:")

if st.button("Check"):
    url = "https://api.languagetoolplus.com/v2/check"
    payload = {
        "text": text,
        "language": "en-US"
    }
    response = requests.post(url, data=payload)
    result = response.json()

    matches = result.get("matches", [])
    if not matches:
        st.success("No errors found!")
    else:
        st.write("Errors found:")
        for m in matches:
            st.write(f"- {m['message']} (at position {m['offset']})")
