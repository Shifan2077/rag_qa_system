import streamlit as st
import requests

st.title(
    "AWS Customer Agreement Assistant"
)

question = st.text_input(
    "Ask a question"
)

if st.button("Ask"):

    response = requests.post(
    "http://127.0.0.1:8000/ask",
    json={"query": question}
)

    data = response.json()

    st.subheader("Answer")

    with st.container():
        st.markdown(data["answer"])

    st.subheader("Sources")

    for source in data["sources"]:
    
        with st.expander(
            f"Score: {source['score']:.3f}"
        ):
            st.write(
                source["snippet"]
            )

st.sidebar.title("Analytics")

analytics = requests.get(
    "http://127.0.0.1:8000/analytics"
).json()

st.sidebar.metric(
    "Total Queries",
    analytics["total_queries"]
)

st.sidebar.metric(
    "Avg Latency",
    f"{analytics['avg_latency']} s"
)

st.sidebar.metric(
    "Failed Queries",
    analytics["failed_queries"]
)