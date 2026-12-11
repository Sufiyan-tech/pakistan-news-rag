from llm.ollama_client import get_llm


def main():

    print("=" * 55)
    print("OLLAMA LLM TEST")
    print("=" * 55)

    llm = get_llm()

    question = "What is the importance of agriculture in Pakistan?"

    print("\nQuestion:", question)
    print("\nGenerating response...")

    response = llm.invoke(question)

    print("\nLLM Response:")
    print(response.content)

    print("\n" + "=" * 55)
    print("OLLAMA TEST PASSED!")
    print("=" * 55)


if __name__ == "__main__":
    main()