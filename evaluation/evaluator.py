import json
import re
from pathlib import Path

from retrieval.rag_pipeline import ask_news


BASE_DIR = Path(__file__).resolve().parent.parent

TEST_FILE = BASE_DIR / "evaluation" / "test_questions.json"

TOP_K = 5


def load_test_questions():

    with open(TEST_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def find_relevant_rank(retrieved_chunks, expected_keywords):

    if not expected_keywords:
        return None

    for rank, result in enumerate(retrieved_chunks, start=1):

        title = result["metadata"]["title"].lower()

        if all(keyword.lower() in title for keyword in expected_keywords):
            return rank

    return None


def check_citations(answer, total_chunks):

    citations = re.findall(
        r"\[Source\s+(\d+)\]",
        answer
    )

    if not citations:
        return False

    for citation in citations:

        source_number = int(citation)

        if source_number < 1 or source_number > total_chunks:
            return False

    return True


def evaluate_question(test_case):

    question_id = test_case["id"]
    question = test_case["question"]
    expected_keywords = test_case["expected_source_title_keywords"]

    print("\n" + "=" * 65)
    print("QUESTION ID:", question_id)
    print("QUESTION:", question)
    print("=" * 65)

    result = ask_news(
        question=question,
        top_k=TOP_K
    )

    answer = result["answer"]
    sources = result["sources"]
    retrieved_chunks = result["retrieved_chunks"]

    # Retrieval evaluation
    relevant_rank = find_relevant_rank(
        retrieved_chunks,
        expected_keywords
    )

    if expected_keywords is not None:

        hit_at_k = relevant_rank is not None

        reciprocal_rank = (
            1 / relevant_rank
            if relevant_rank is not None
            else 0
        )

        print("\nRETRIEVAL EVALUATION")
        print("Expected keywords:", expected_keywords)
        print("Relevant article rank:", relevant_rank)
        print("Hit@5:", hit_at_k)
        print("Reciprocal Rank:", round(reciprocal_rank, 3))

    else:

        hit_at_k = None
        reciprocal_rank = None

        print("\nRETRIEVAL EVALUATION: Manual review required.")

    # Citation evaluation
    citation_valid = check_citations(
        answer,
        len(retrieved_chunks)
    )

    print("\nGENERATED ANSWER")
    print(answer)

    print("\nCITATION CHECK")
    print("Valid source references:", citation_valid)

    print("\nRETRIEVED SOURCES")

    for index, source in enumerate(sources, start=1):

        print(f"\nSource {index}")
        print("Title:", source["title"])
        print("Publisher:", source["publisher"])
        print("URL:", source["url"])

    return {
        "id": question_id,
        "hit_at_k": hit_at_k,
        "reciprocal_rank": reciprocal_rank,
        "citation_valid": citation_valid
    }


def run_evaluation():

    test_questions = load_test_questions()

    results = []

    print("\n")
    print("#" * 65)
    print("PAKISTAN NEWS RAG EVALUATION")
    print("#" * 65)

    for test_case in test_questions:

        result = evaluate_question(test_case)
        results.append(result)

    # Aggregate only labelled retrieval questions
    labelled_results = [
        result for result in results
        if result["hit_at_k"] is not None
    ]

    if labelled_results:

        average_hit = sum(
            result["hit_at_k"]
            for result in labelled_results
        ) / len(labelled_results)

        average_mrr = sum(
            result["reciprocal_rank"]
            for result in labelled_results
        ) / len(labelled_results)

        print("\n" + "=" * 65)
        print("FINAL EVALUATION SUMMARY")
        print("=" * 65)

        print("Total questions:", len(results))
        print("Labelled questions:", len(labelled_results))

        print("Hit@5:", round(average_hit, 3))
        print("MRR:", round(average_mrr, 3))

        citation_rate = sum(
            result["citation_valid"]
            for result in results
        ) / len(results)

        print("Citation validity rate:", round(citation_rate, 3))

    print("\nEvaluation completed.")


if __name__ == "__main__":
    run_evaluation()