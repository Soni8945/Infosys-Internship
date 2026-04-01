import os
from dotenv import load_dotenv
load_dotenv()
os.getenv("HF_TOKEN")

from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.prompts import ChatPromptTemplate

model  = "openai/gpt-oss-120b"
hf = HuggingFaceEndpoint(repo_id=model)
llm_hf = ChatHuggingFace(llm=hf)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer in just one word."),
    ("user", "{input}"),
])

chain = prompt | llm_hf

response =chain.invoke({"input" : "What is the capital of France"})
print(response.content)
