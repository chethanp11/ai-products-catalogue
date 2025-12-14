import sys
import os
sys.path.append(os.path.dirname(__file__))

import streamlit as st
from main_CodeDoc2 import process_directory

def main():
    st.title("Code Documenter")
    directory = st.text_input("Enter Unix Folder Path:")
    if st.button("Generate Documentation"):
        if directory:
            result = process_directory(directory)
            if "error" in result:
                st.error(result["error"])
            else:
                for file_path, doc in result.items():
                    st.subheader(file_path)
                    st.text(doc)
        else:
            st.error("Please enter a valid directory path.")

if __name__ == "__main__":
    main()