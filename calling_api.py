from google import genai
from dotenv import load_dotenv
import os

# loading environment variable
load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
#initializing a client
client=genai.Client(api_key=api_key)

#Genarate only Hints
def code_debugger(images,option):
    promt=f"""what is the error of these code of the image? 
              how its debugs? provide me those only {option} """
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,promt]
    )
    return response.text

