
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Retrieve the API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found.")

# Initialize the language model
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# Send a question to the model
response = llm.invoke(
    "Explain RAG in simple words in three sentences."
)

# Display the generated answer
print("AI Response:")
print(response.content)
