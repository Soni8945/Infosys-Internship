import os
from dotenv import load_dotenv
load_dotenv()
os.getenv("HF_TOKEN")

from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

model  = "openai/gpt-oss-120b"
hf = HuggingFaceEndpoint(repo_id=model)
llm_hf = ChatHuggingFace(llm=hf)

response =llm_hf.invoke("What is the capital of France?")
print(response.content)

