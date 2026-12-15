import streamlit as st
import io

from dotenv import load_dotenv
from pypdf import PdfReader

from graph_rag import GraphRAG

load_dotenv()

st.set_page_config(
    page_title="Enterprise GraphRAG Assistant",
    page_icon="🧠",
    layout="wide"
)


@st.cache_resource
def load_graph():
    graph = GraphRAG()
    graph.create_schema()
    return graph


def extract_text(uploaded_file):

    if uploaded_file.name.lower().endswith(".pdf"):

        pdf = PdfReader(
            io.BytesIO(uploaded_file.getvalue())
        )

        text = "\n".join(
            page.extract_text() or ""
            for page in pdf.pages
        )

    else:
        text = uploaded_file.getvalue().decode(
            "utf-8",
            errors="ignore"
        )

    return text


st.title("🧠 Knowledge Graph-Based Enterprise Intelligence")
st.caption(
    "An intelligent Graph RAG application powered by "
    "Gemini, LangChain and Neo4j."
)

try:
    graph = load_graph()
except Exception as e:
    st.error(f"Database or API connection failed: {e}")
    st.stop()


with st.sidebar:

    st.header("📁 Document Management")

    uploaded_files = st.file_uploader(
        "Upload enterprise documents",
        type=["pdf", "txt"],
        accept_multiple_files=True
    )

    if st.button(
        "Build Knowledge Graph",
        use_container_width=True
    ):

        if not uploaded_files:
            st.warning("Please upload a document first.")

        else:

            for file in uploaded_files:

                try:
                    with st.spinner(
                        f"Processing {file.name}..."
                    ):

                        text = extract_text(file)

                        if not text.strip():
                            st.warning(
                                f"No readable text in {file.name}"
                            )
                            continue

                        result = graph.ingest_document(
                            text,
                            file.name
                        )

                        st.success(
                            f"Processed: {file.name}"
                        )

                        st.write(
                            f"Chunks: {result['chunks']}"
                        )

                        st.write(
                            f"Entities: {result['entities']}"
                        )

                        st.write(
                            "Relationships: "
                            f"{result['relationships']}"
                        )

                except Exception as e:
                    st.error(
                        f"Error processing {file.name}: {e}"
                    )

    st.divider()

    st.header("📊 Knowledge Graph Statistics")

    try:
        stats = graph.get_graph_stats()

        col1, col2 = st.columns(2)

        col1.metric(
            "Entities",
            stats["entities"]
        )

        col2.metric(
            "Relationships",
            stats["relationships"]
        )

        st.metric(
            "Document Chunks",
            stats["chunks"]
        )

    except Exception as e:
        st.warning(str(e))

    st.divider()

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


st.subheader("💬 Ask Your Enterprise Knowledge Graph")

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):
            st.caption(
                "Sources: "
                + ", ".join(message["sources"])
            )


question = st.chat_input(
    "Ask about employees, projects, companies..."
)

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(
            "Searching the knowledge graph..."
        ):

            try:
                answer, sources = graph.answer_question(
                    question
                )

                st.markdown(answer)

                if sources:
                    st.caption(
                        "Sources: " + ", ".join(sources)
                    )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:

                error_message = f"Something went wrong: {e}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })