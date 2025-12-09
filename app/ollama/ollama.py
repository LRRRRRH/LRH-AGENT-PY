from langchain_ollama.chat_models import ChatOllama

if __name__ == "__main__":
    llm = ChatOllama(model="deepseek-r1:latest", base_url="http://192.168.1.244:11434" )
    messages = [
        (
            "system",
            "You are a helpful assistant that translates English to French. Translate the user sentence.",
        ),
        ("human", "I love programming.You are a helpful assistant that translates English to French."),
    ]
    ai_msg = llm.stream(messages)
    for msg in ai_msg:
        print(msg.content, end="")
    # resp = llm.invoke("你是谁？")
    # print(resp)
