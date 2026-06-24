from google import genai
from config import API_KEY

client = genai.Client(api_key=API_KEY)

def ask_ai(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        return response.text

    except Exception as e:
        print(f"Error: {e}") 