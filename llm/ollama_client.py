from langchain_ollama import ChatOllama

MODEL_NAME = "qwen2.5:3b"


def get_llm():

    llm = ChatOllama(
        model=MODEL_NAME,
        temperature=0.2
    )

    return llm