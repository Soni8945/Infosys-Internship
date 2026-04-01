import os
from dotenv import load_dotenv
load_dotenv()
os.getenv("HF_TOKEN")

from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

model  = "openai/gpt-oss-120b"
hf = HuggingFaceEndpoint(repo_id=model)
llm_hf = ChatHuggingFace(llm=hf)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Do as given in examples"),
    ("user", "what is spoken in France"),
    ("ai", "French HaHa"),
    ("user", "what is spoken in Japan"),
    ("ai", "Japanese HaHa"),

    ("user", "{question}"),
])

chain = prompt | llm_hf

response = chain.invoke({"question" : "what is spoken in Germany"})
print(response.content)