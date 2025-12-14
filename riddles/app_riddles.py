import sys
import os

# Add the path to the 'Dev/configs' directory to sys.path to allow the import
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../Dev/configs')))
sys.path.append('/home/ubuntu/Dev/configs')
print(sys.path)  # Check if the path is being added correctly

import streamlit as st
from main_riddles import RiddleGenerator
from env_config import OPENAI_API_KEY  # Dynamically load API key from env_config

# Add an icon to the web page (favicon)
st.set_page_config(page_title="Riddle Game", page_icon=":jigsaw:", layout="wide")

def main():
    # Add a title and an image (icon) to the page
    st.title("Riddle Game")
    
    # Add a description to give a bit of context
    st.markdown("Welcome to the **Riddle Game**! Solve the riddle and test your wit.")
    
    # Load a riddle generator instance
    riddle_generator = RiddleGenerator(api_key=OPENAI_API_KEY)

    # Add a button to generate a riddle
    if st.button("Generate Riddle"):
        riddle = riddle_generator.generate_riddle()
        st.write(riddle)

    # Text input for the user to enter their answer
    user_answer = st.text_input("Enter your answer:")

    # Display the result after user inputs their answer
    if user_answer:
        result = riddle_generator.check_answer(user_answer)
        st.write(result)

    # Additional visual enhancements using Streamlit layout components
    st.markdown(
        """
        ---
        <style>
        .css-18e3th9 {
            background-color: #f5f5f5;
        }
        .css-1d391kg {
            font-size: 20px;
            color: #2c3e50;
        }
        </style>
        """, 
        unsafe_allow_html=True
    )

    # Add a footer message
    st.markdown("Made with 💡 by 🧠 AgentAura")

if __name__ == "__main__":
    main()