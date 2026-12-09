from google import genai
from dotenv import load_dotenv
from os import getenv

load_dotenv()

api_key = getenv("API_KEY")

client = genai.Client(api_key=api_key)


user_question = input("Zeptej se AI: ")

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input=f"Odpověď uživateli sarkasticky: {user_question}"
)

print(interaction.output_text)