from langchain_community.chat_message_histories import InMemoryChatMessageHistory
# from langchain_community.chat_message_histories.in_memory import ChatMessageHistory

chat = ChatMessageHistory()
chat.add_user_message("What is the capital of France")
chat.add_ai_message("Paris")
chat.add_user_message("What is the currency of France")
chat.add_ai_message("Euro")
chat.add_user_message("What is the population of France")
chat.add_ai_message("Tokyo")

print(chat)

dict = {}
dict['david'] = ChatMessageHistory()
dict['david'].add_user_message("what is the capital of France")
dict['david'].add_ai_message("Paris")
dict['david'].add_user_message("what is the language of France")
dict['david'].add_ai_message("French")

print(dict['david'])























