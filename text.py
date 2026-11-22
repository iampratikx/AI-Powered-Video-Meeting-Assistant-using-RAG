
import os
from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA

load_dotenv()

try:
    llm = ChatNVIDIA(
        model="mistralai/mistral-large-4-1t-a52b",
        api_key=os.getenv("NVIDIA_API_KEY"),
        temperature=0.5,
        top_p=1,
        max_completion_tokens=4096
    )

    response = llm.invoke("Hello! Reply in one sentence.")

    print("API Connected Successfully!")
    print("Model Response:", response.content)

except Exception as e:
    print("API Connection Failed!")
    print("Error:", e)
