import os
from dotenv import load_dotenv
load_dotenv()
os.getenv("HF_TOKEN")

from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
# from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

model  = "openai/gpt-oss-120b"
llm_hf = ChatHuggingFace(llm=HuggingFaceEndpoint(repo_id=model))

ls = [
    SystemMessage(content="Do as given in examples"),
    HumanMessage(content="What is the capital of France?")
]

response = llm_hf.invoke(ls)
# print(response.content)

ls.append(AIMessage(content=response.content))
ls.append(HumanMessage(content="What is the language of France?"))

response = llm_hf.invoke(ls)
# print(response.content)

ls.append(AIMessage(content=response.content))
ls.append(HumanMessage(content="What is the famous food of France?"))

response = llm_hf.invoke(ls)
ls.append(AIMessage(content=response.content))
ls.append(HumanMessage(content="What have I been talking about"))

response = llm_hf.invoke(ls)
print(response.content)