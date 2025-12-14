import sys
import os
sys.path.append(os.path.dirname(__file__))

import streamlit as st
from main_chartly import read_data, determine_chart_type, generate_chart

def main():
    st.title("Chartly: Data Visualization Tool")

    uploaded_file = st.file_uploader("Upload a CSV or Excel file", type=['csv', 'xlsx'])

    if uploaded_file is not None:
        try:
            data = read_data(uploaded_file)
            chart_type = determine_chart_type(data)
            chart = generate_chart(data, chart_type)
            st.plotly_chart(chart)
        except Exception as e:
            st.error(f"Error: {e}")

if __name__ == "__main__":
    main()