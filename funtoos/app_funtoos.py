import sys
import os
sys.path.append(os.path.dirname(__file__))

import streamlit as st
from main_funtoos import get_punchline

st.title("Funtoos Punchline Generator")
word = st.text_input("Enter a word:")
if st.button("Generate Punchline"):
    if word.strip():
        punchline = get_punchline(word.strip().lower())
        st.write(punchline)
    else:
        st.write("Please enter a word to generate a punchline.")