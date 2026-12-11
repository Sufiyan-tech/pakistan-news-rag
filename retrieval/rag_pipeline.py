from retrieval.retriever import retrieve_news
from llm.ollama_client import get_llm
from llm.prompts import build_prompt


def ask_news(question, top_k=5):

    # Step 1: Retrieve relevant news
    retrieved_results = retrieve_news(
        question,
        top_k=top_k
    )

    if not retrieved_results:
        return {
            "answer": "No relevant news articles were found.",
            "sources": []
        }

    # Step 2: Build prompt using retrieved news
    prompt = build_prompt(
        question,
        retrieved_results
    )

    # Step 3: Generate answer using Ollama
    llm = get_llm()
    response = llm.invoke(prompt)

    # Step 4: Collect unique source articles
    sources = []
    seen_urls = set()

    for result in retrieved_results:

        metadata = result["metadata"]

        if metadata["url"] not in seen_urls:

            sources.append({
                "title": metadata["title"],
                "publisher": metadata["publisher"],
                "published_date": metadata["published_date"],
                "url": metadata["url"]
            })

            seen_urls.add(metadata["url"])

    return {
        "answer": response.content,
        "sources": sources,
        "retrieved_chunks": retrieved_results
    }