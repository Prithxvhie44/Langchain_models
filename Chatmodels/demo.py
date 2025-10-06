from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv

model= ChatOpenAI(model='gpt-4')

result=model.invoke("What's India's Capital")

print(result.content)