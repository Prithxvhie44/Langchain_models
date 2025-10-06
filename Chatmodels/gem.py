from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

print("GOOGLE_API_KEY:", os.getenv("GOOGLE_API_KEY"))  # must print your key, not None

# Initialize model (langchain_google_genai / google client will read GOOGLE_API_KEY)
model = ChatGoogleGenerativeAI(model="gemini-1.5-pro")

res = model.invoke("What's the capital of India?")
print(res.content)
