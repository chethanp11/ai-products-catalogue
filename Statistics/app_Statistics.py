import sys
import os
sys.path.append(os.path.dirname(__file__))

import streamlit as st
from main_Statistics import calculate_statistics

st.title("Statistics Calculator")

user_input = st.text_input("Enter numbers separated by commas:")
if user_input:
    try:
        numbers = [float(item.strip()) for item in user_input.split(",") if item.strip()]
        stats = calculate_statistics(numbers)
        if stats:
            st.write(f"Mean: {stats['Mean']}")
            st.write(f"Median: {stats['Median']}")
        else:
            st.error("Invalid input. Please enter a valid list of numbers.")
    except ValueError:
        st.error("Invalid input. Please enter a list of numbers.")