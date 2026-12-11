from retrieval.retriever import retrieve_news


def main():

    print("=" * 55)
    print("NEWS RETRIEVAL TEST")
    print("=" * 55)

    question = "What is happening with Pakistan's economy?"

    print("\nQuestion:", question)

    results = retrieve_news(question, top_k=5)

    print("\nRetrieved Results:", len(results))

    for index, result in enumerate(results, start=1):

        print("\nResult:", index)
        print("Title:", result["metadata"]["title"])
        print("Publisher:", result["metadata"]["publisher"])
        print("Distance:", round(result["distance"], 4))
        print("URL:", result["metadata"]["url"])
        print("Content:")
        print(result["text"][:500])

    assert len(results) > 0

    print("\n" + "=" * 55)
    print("RETRIEVAL TEST PASSED!")
    print("=" * 55)


if __name__ == "__main__":
    main()