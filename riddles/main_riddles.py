import sys
import os

# Add the path to the 'Dev/configs' directory to sys.path to allow the import
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../Dev/configs')))
sys.path.append('/home/ubuntu/Dev/configs')

import openai
from configs.env_config import OPENAI_API_KEY, OPENAI_MODEL

class RiddleGenerator:
    def __init__(self, api_key):
        self.api_key = api_key
        self.current_answer = ""

    def generate_riddle(self):
        openai.api_key = self.api_key  # Use the provided API key

        # Use the new API for chat models (v1/chat/completions) with 'gpt-4o'
        response = openai.chat.completions.create(
            model="gpt-4o",  # Use 'gpt-4o' model here
            messages=[
                {"role": "system", "content": "Generate a riddle"}
            ]
        )

        # Correct way to access the response from OpenAI's API
        riddle = response.choices[0].message.content.strip()  # Use .content to access the riddle
        self.current_answer = "expected answer"  # Set the expected answer (you can dynamically set this)
        return riddle

    def check_answer(self, answer):
        if answer.lower() == self.current_answer.lower():
            return "Congratulations! That's correct."
        else:
            # Display the correct answer when the user's answer is incorrect
            return f"Try again! The correct answer is: {self.current_answer}"