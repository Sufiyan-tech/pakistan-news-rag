def build_prompt(question, retrieved_results):

    context_parts = []

    for index, result in enumerate(retrieved_results, start=1):

        metadata = result["metadata"]

        context = f"""
[Source {index}]
Title: {metadata['title']}
Publisher: {metadata['publisher']}
Published Date: {metadata['published_date']}
URL: {metadata['url']}

News Content:
{result['text']}
"""

        context_parts.append(context)

    context = "\n\n".join(context_parts)

    prompt = f"""
You are a Pakistan news research assistant.

Answer the user's question using ONLY the news context
provided below.

Instructions:
1. Do not use your pretrained knowledge to add factual claims.
2. Do not invent facts or information.
3. If the context does not contain enough information,
   clearly say that the available news articles do not
   provide sufficient information.
4. Write clear and understandable answers.
5. Cite your sources using [Source 1], [Source 2], etc.
6. Only cite sources that support your statements.

NEWS CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    return prompt