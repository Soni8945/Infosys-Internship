import os
from dotenv import load_dotenv
load_dotenv()
os.getenv("HF_TOKEN")

from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
# from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

model  = "openai/gpt-oss-120b"
hf = HuggingFaceEndpoint(repo_id=model)
llm_hf = ChatHuggingFace(llm=hf)

ls = [
    SystemMessage(content="Do as given in examples"),

    HumanMessage(content="What is the capital of France?"),
    AIMessage(content="Paris"),
    HumanMessage(content="What is the capital of Japan?"),
    AIMessage(content="Tokyo"),

    HumanMessage(content="What is the capital of Germany?")
]

response = llm_hf.invoke(ls)
print(response.content)
