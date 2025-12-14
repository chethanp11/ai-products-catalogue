import sys
import os
#sys.path.append(os.path.dirname(__file__))

import streamlit as st
from main_CodeDoc import review_code

def main():
    st.set_page_config(page_title="Python Code Reviewer")
    st.title("Python Code Reviewer")
    path = st.text_input("Enter directory path:")
    if st.button("Review Code"):
        if path:
            result = review_code(path)
            if "error" in result:
                st.error(result["error"])
            else:
                for file, doc in result.items():
                    st.subheader(file)
                    st.text(doc if doc else "No functions or classes found.")
        else:
            st.error("Please enter a valid directory path.")

if __name__ == "__main__":
    main()