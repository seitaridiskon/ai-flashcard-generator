from dotenv import load_dotenv
from google import genai

load_dotenv()              # reads your key from the .env file
client = genai.Client()    # connects using that key

notes = "The mitochondria is the powerhouse of the cell. Cells are the basic unit of life."

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"Make 3 flashcards from these notes: {notes}",
)

print(response.text)
