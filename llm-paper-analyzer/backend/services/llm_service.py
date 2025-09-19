import os
import openai
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

# --- Configuration & API Key Setup ---
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Please set it in your .env file.")

openai.api_key = api_key

# --- Helper Function for OpenAI API Calls ---
def _call_openai_api(prompt, system_message, temperature, max_tokens):
    """
    A private helper function to handle the core logic of calling the
    OpenAI Chat Completions API, centralizing error handling.
    """
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
    except openai.APIError as e:
        print(f"OpenAI API Error: {e}")
        return f"An OpenAI API error occurred: {e}"
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return f"An unexpected error occurred: {e}"

# --- Public Functions for Specific Tasks ---
def summarize_text(text):
    """
    Generates a concise summary of the provided text using the OpenAI API.
    This function corresponds to the 'LLM-Powered Summarization' feature.
    """
    system_message = "You are a helpful assistant that summarizes academic papers. Generate a concise summary of the key findings, methodology, and results of the paper."
    return _call_openai_api(text, system_message, temperature=0.3, max_tokens=500)

def identify_research_gaps(text):
    """
    Analyzes the text to identify research gaps and future work suggestions.
    This function corresponds to the 'Research Gap Analysis' feature.
    """
    system_message = "You are a research analyst. Based on the provided academic paper, identify potential research gaps, limitations, and suggest future work. Format the output as a clear list."
    return _call_openai_api(text, system_message, temperature=0.5, max_tokens=500)
