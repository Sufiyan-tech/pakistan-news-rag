from retrieval.rag_pipeline import ask_news


def main():

    print("=" * 55)
    print("PAKISTAN NEWS RAG TEST")
    print("=" * 55)

    question = (
        "What commitments did Prime Minister Shehbaz "
        "make regarding Pakistan's international human "
        "rights obligations?"
    )

    print("\nQuestion:", question)
    print("\nRetrieving news and generating answer...")

    result = ask_news(question, top_k=5)

    print("\nGENERATED ANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for index, source in enumerate(result["sources"], start=1):

        print(f"\nSource {index}")
        print("Title:", source["title"])
        print("Publisher:", source["publisher"])
        print("Published:", source["published_date"])
        print("URL:", source["url"])

    print("\n" + "=" * 55)
    print("RAG TEST COMPLETED!")
    print("=" * 55)


if __name__ == "__main__":
    main()