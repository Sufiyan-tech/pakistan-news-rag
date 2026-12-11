import streamlit as st

from retrieval.rag_pipeline import ask_news


# Page configuration
st.set_page_config(
    page_title="Pakistan News Research",
    page_icon="📰",
    layout="wide"
)


# Application heading
st.title("📰 Pakistan News Research")
st.caption(
    "Research Pakistan news using articles collected "
    "from Dawn and Business Recorder."
)


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and "sources" in message:

            with st.expander("View News Sources"):

                for index, source in enumerate(
                    message["sources"],
                    start=1
                ):

                    st.markdown(
                        f"**Source {index}: {source['title']}**"
                    )

                    st.write("Publisher:", source["publisher"])
                    st.write("Published:", source["published_date"])

                    st.markdown(
                        f"[Read Article]({source['url']})"
                    )


# Chat input
question = st.chat_input(
    "Ask a question about Pakistan news..."
)


if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate answer
    with st.chat_message("assistant"):

        with st.spinner("Searching news and generating answer..."):

            try:

                result = ask_news(
                    question=question,
                    top_k=5
                )

                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                # Display sources
                with st.expander("View News Sources"):

                    for index, source in enumerate(
                        sources,
                        start=1
                    ):

                        st.markdown(
                            f"**Source {index}: {source['title']}**"
                        )

                        st.write("Publisher:", source["publisher"])
                        st.write("Published:", source["published_date"])

                        st.markdown(
                            f"[Read Article]({source['url']})"
                        )

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:

                st.error(f"Something went wrong: {error}")