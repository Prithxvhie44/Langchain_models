from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of India")

print(result.content)
from langchain_community.llms import HuggingFaceHub
import os
from dotenv import load_dotenv
load_dotenv()

api_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
if not api_token:
    raise ValueError("HUGGINGFACEHUB_API_TOKEN environment variable not set. Please set it in your .env file or environment.")

# Use a supported chat model from HuggingFace
model = HuggingFaceHub(
    repo_id="meta-llama/Llama-2-7b-chat-hf",  # You can change this to another supported chat model
    huggingfacehub_api_token=api_token
)

result = model.invoke("What is the capital of India")
print("Raw result:", result)
if hasattr(result, 'content'):
    print("Result content:", result.content)