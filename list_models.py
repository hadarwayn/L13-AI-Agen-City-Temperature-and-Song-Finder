import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load the .env file to get the key
load_dotenv()

try:
    # Configure the client
    gemini_key = os.getenv("GEMINI_API_KEY")
    if not gemini_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    genai.configure(api_key=gemini_key)

    print("Successfully connected. Fetching available models...\n")

    # This is the "Call ListModels" step
    # We will loop through all models and find the ones that can 'generateContent'

    found_models = False
    print("--- Usable Models ---")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name) # This will print the *exact* name we need
            found_models = True
    print("---------------------")

    if not found_models:
        print("\nError: No models supporting 'generateContent' were found for your API key.")

except Exception as e:
    print(f"An error occurred: {e}")