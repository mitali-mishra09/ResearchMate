
import streamlit as st
import os
import hashlib
import uuid

from backend.ragpipeline import (
    run_rag_pipeline,
    ensure_document_index
)


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ResearchMate",
    page_icon="📚",
    layout="wide"
)


# --------------------------------------------------
# 2. CUSTOM UI DESIGN
# --------------------------------------------------

st.markdown("""
<style>

/* Main background */

.stApp {
    background: linear-gradient(135deg, #080D1B, #10152A);
    color: #FFFFFF;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Main content */

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 7rem;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #0D1427;
    border-right: 1px solid #26304B;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #E0E5F5 !important;
}

/* Headings */

h1, h2, h3, h4, h5 {
    color: #FFFFFF !important;
}

/* General text */

p, label {
    color: #D0D7EC;
}

/* Buttons */

div.stButton > button {
    background: linear-gradient(90deg, #3446A5, #7654C8);
    color: #FFFFFF !important;
    border: 1px solid transparent;
    border-radius: 10px;
    padding: 10px 16px;
    font-weight: 600;
}

div.stButton > button p {
    color: #FFFFFF !important;
}

div.stButton > button:hover {
    border: 1px solid #A99AFF;
    color: #FFFFFF !important;
}

/* Chat messages */

div[data-testid="stChatMessage"] {
    background-color: #151F38 !important;
    border: 1px solid #29385B;
    border-radius: 15px;
    padding: 16px;
    margin-bottom: 15px;
}

/* All answer text */

div[data-testid="stChatMessage"] .stMarkdown,
div[data-testid="stChatMessage"] .stMarkdown p,
div[data-testid="stChatMessage"] .stMarkdown li,
div[data-testid="stChatMessage"] .stMarkdown ul,
div[data-testid="stChatMessage"] .stMarkdown ol,
div[data-testid="stChatMessage"] .stMarkdown blockquote {
    color: #F1F3FF !important;
}

/* Answer headings */

div[data-testid="stChatMessage"] .stMarkdown h1,
div[data-testid="stChatMessage"] .stMarkdown h2,
div[data-testid="stChatMessage"] .stMarkdown h3,
div[data-testid="stChatMessage"] .stMarkdown h4,
div[data-testid="stChatMessage"] .stMarkdown h5 {
    color: #FFFFFF !important;
}

/* Bold text */

div[data-testid="stChatMessage"] strong {
    color: #FFFFFF !important;
}

/* Italic text */

div[data-testid="stChatMessage"] em {
    color: #E1E7FF !important;
}

/* Links */

div[data-testid="stChatMessage"] a {
    color: #A99AFF !important;
}

/* Tables */

div[data-testid="stChatMessage"] table {
    color: #F1F3FF !important;
}

div[data-testid="stChatMessage"] th {
    color: #FFFFFF !important;
    background-color: #263454 !important;
}

div[data-testid="stChatMessage"] td {
    color: #F1F3FF !important;
}

/* Chat input background */

div[data-testid="stBottom"],
div[data-testid="stBottom"] > div,
div[data-testid="stBottomBlockContainer"],
div[data-testid="stBottomBlockContainer"] > div {
    background: transparent !important;
    background-color: transparent !important;
    box-shadow: none !important;
}

/* Chat input container */

div[data-testid="stChatInput"] {
    background: transparent !important;
    background-color: transparent !important;
    border: 1px solid #5966A5 !important;
    border-radius: 18px !important;
    box-shadow: none !important;
    padding: 5px !important;
}

div[data-testid="stChatInput"] > div {
    background-color: #151F38 !important;
    border-radius: 16px !important;
}

/* Chat input text */

div[data-testid="stChatInput"] textarea {
    background-color: transparent !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    caret-color: #FFFFFF !important;
    border: none !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #AAB5D0 !important;
    -webkit-text-fill-color: #AAB5D0 !important;
    opacity: 1 !important;
}

div[data-testid="stChatInput"]:focus-within {
    border-color: #9B8AFF !important;
    box-shadow: 0 0 0 1px #9B8AFF !important;
}

div[data-testid="stChatInput"] button {
    color: #FFFFFF !important;
}

/* Success and indexing notifications */

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
}

/* Expanders */

div[data-testid="stExpander"] {
    background-color: #151F38 !important;
    border: 1px solid #29385B;
    border-radius: 12px;
}

div[data-testid="stExpander"] summary {
    color: #FFFFFF !important;
}

/* Source text */

div[data-testid="stExpander"] .stMarkdown,
div[data-testid="stExpander"] p,
div[data-testid="stExpander"] li {
    color: #F1F3FF !important;
}

/* File uploader */

div[data-testid="stFileUploader"] {
    background-color: #151F38;
    border: 1px solid #29385B;
    border-radius: 12px;
    padding: 12px;
}

/* Select box */

div[data-baseweb="select"] > div {
    background-color: #151F38 !important;
    border-color: #5966A5 !important;
    color: #FFFFFF !important;
}

/* Divider */

hr {
    border-color: #29385B;
}

/* Spinner */

div[data-testid="stSpinner"] p {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. SESSION STATE
# --------------------------------------------------

if "papers" not in st.session_state:
    st.session_state.papers = {}

if "chat_sessions" not in st.session_state:
    st.session_state.chat_sessions = {}

if "active_chat_ids" not in st.session_state:
    st.session_state.active_chat_ids = {}


# --------------------------------------------------
# 4. SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("📚 ResearchMate")
    st.caption("AI-Powered Research Workspace")

    st.divider()

    st.subheader("Workspace")

    uploaded_files = st.file_uploader(
        "Upload research papers",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button(
        "＋ Process All Papers",
        use_container_width=True
    ):

        if not uploaded_files:

            st.warning("Please select PDF files first.")

        else:

            os.makedirs(
                "data/uploadedpapers",
                exist_ok=True
            )

            progress = st.progress(0)
            successful_count = 0

            for i, uploaded_file in enumerate(uploaded_files):

                file_bytes = uploaded_file.getvalue()

                file_hash = hashlib.sha256(
                    file_bytes
                ).hexdigest()

                safe_name = os.path.basename(
                    uploaded_file.name
                )

                pdf_path = os.path.join(
                    "data",
                    "uploadedpapers",
                    f"{file_hash[:12]}_{safe_name}"
                )

                try:

                    if not os.path.exists(pdf_path):

                        with open(pdf_path, "wb") as file:
                            file.write(file_bytes)

                    if file_hash not in st.session_state.papers:

                        with st.spinner(
                            f"Indexing {safe_name}..."
                        ):

                            ensure_document_index(pdf_path)

                        st.session_state.papers[file_hash] = {
                            "name": safe_name,
                            "path": pdf_path
                        }

                        st.session_state.chat_sessions[file_hash] = []

                        successful_count += 1

                        st.success(
                            f"Indexed: {safe_name}"
                        )

                    else:

                        st.info(
                            f"Already added: {safe_name}"
                        )

                    progress.progress(
                        (i + 1) / len(uploaded_files)
                    )

                except Exception as e:

                    st.error(
                        f"Error processing {safe_name}: {e}"
                    )

            st.success(
                f"Processing completed! "
                f"{successful_count} new paper(s) indexed."
            )

    st.divider()

    # --------------------------------------------------
    # RESEARCH LIBRARY
    # --------------------------------------------------

    st.subheader("Research Library")

    paper_hashes = list(
        st.session_state.papers.keys()
    )

    selected_hash = None

    if paper_hashes:

        selected_hash = st.selectbox(
            "Select document",
            options=paper_hashes,
            format_func=lambda x: (
                st.session_state.papers[x]["name"]
            ),
            key="selected_paper"
        )

    else:

        st.caption("No documents uploaded yet.")

    st.divider()

    # --------------------------------------------------
    # CHAT HISTORY
    # --------------------------------------------------

    st.subheader("Chat History")

    if selected_hash:

        sessions = st.session_state.chat_sessions.setdefault(
            selected_hash,
            []
        )

        empty_chats = [
            chat for chat in sessions
            if not chat["messages"]
        ]

        active_id = st.session_state.active_chat_ids.get(
            selected_hash
        )

        if len(empty_chats) > 1:

            active_empty = next(
                (
                    chat for chat in empty_chats
                    if chat["id"] == active_id
                ),
                empty_chats[0]
            )

            sessions = [
                chat for chat in sessions
                if chat["messages"]
                or chat["id"] == active_empty["id"]
            ]

            st.session_state.chat_sessions[selected_hash] = sessions

        if not sessions:

            new_chat = {
                "id": str(uuid.uuid4()),
                "title": "New conversation",
                "messages": []
            }

            sessions.append(new_chat)

            st.session_state.active_chat_ids[selected_hash] = (
                new_chat["id"]
            )

        valid_ids = [
            chat["id"] for chat in sessions
        ]

        active_id = st.session_state.active_chat_ids.get(
            selected_hash
        )

        if active_id not in valid_ids:

            st.session_state.active_chat_ids[selected_hash] = (
                sessions[0]["id"]
            )

        # New Chat

        if st.button(
            "＋ New Chat",
            use_container_width=True
        ):

            current_id = st.session_state.active_chat_ids[
                selected_hash
            ]

            current_chat = next(
                chat for chat in sessions
                if chat["id"] == current_id
            )

            if current_chat["messages"]:

                new_chat = {
                    "id": str(uuid.uuid4()),
                    "title": "New conversation",
                    "messages": []
                }

                sessions.append(new_chat)

                st.session_state.active_chat_ids[selected_hash] = (
                    new_chat["id"]
                )

            st.rerun()

        st.divider()

        # Previous conversations

        for chat in reversed(sessions):

            is_active = (
                chat["id"]
                == st.session_state.active_chat_ids[selected_hash]
            )

            button_label = (
                "● " + chat["title"]
                if is_active
                else "💬 " + chat["title"]
            )

            if st.button(
                button_label,
                key="history_" + chat["id"],
                use_container_width=True,
                type="primary" if is_active else "secondary"
            ):

                st.session_state.active_chat_ids[selected_hash] = (
                    chat["id"]
                )

                st.rerun()

    st.divider()

    st.caption("ResearchMate | AI Research Assistant")


# --------------------------------------------------
# 5. MAIN CHAT WORKSPACE
# --------------------------------------------------

if not selected_hash:

    st.title("ResearchMate")

    st.caption(
        "Your AI-powered scientific research workspace."
    )

    st.divider()

    st.markdown("### Welcome to ResearchMate 👋")

    st.write(
        "Upload a scientific research paper from the sidebar "
        "to begin exploring its contents."
    )

    st.info(
        "Your PDF will be processed and indexed locally. "
        "You can then ask questions about its contents."
    )

else:

    selected_paper = st.session_state.papers[selected_hash]

    sessions = st.session_state.chat_sessions[selected_hash]

    active_id = st.session_state.active_chat_ids[selected_hash]

    active_chat = next(
        chat for chat in sessions
        if chat["id"] == active_id
    )

    # Chat header

    st.title("ResearchMate")

    st.caption(
        "Currently researching: "
        + selected_paper["name"]
    )

    st.divider()

    # Conversation area

    if not active_chat["messages"]:

        st.markdown("### Start your research conversation")

        st.write(
            "Ask questions about the paper, explore its findings "
            "or understand its methodology."
        )

        st.caption(
            "ResearchMate retrieves relevant passages "
            "to support its answers."
        )

    else:

        for message in active_chat["messages"]:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

                if message["role"] == "assistant":

                    sources = message.get("sources", [])

                    if sources:

                        with st.expander(
                            f"📖 View {len(sources)} retrieved sources"
                        ):

                            for i, source in enumerate(
                                sources,
                                start=1
                            ):

                                st.markdown(
                                    f"**Source {i} | "
                                    f"Page {source['page']} | "
                                    f"Similarity: "
                                    f"{source['similarity']:.4f}**"
                                )

                                st.write(source["text"])

                                st.divider()

    # --------------------------------------------------
    # CHAT INPUT
    # --------------------------------------------------

    question = st.chat_input(
        "Message ResearchMate..."
    )

    if question:

        active_chat["messages"].append({
            "role": "user",
            "content": question
        })

        if active_chat["title"] == "New conversation":

            active_chat["title"] = question[:40]

        try:

            with st.spinner(
                "ResearchMate is analyzing your paper..."
            ):

                result = run_rag_pipeline(
                    selected_paper["path"],
                    question
                )

            active_chat["messages"].append({
                "role": "assistant",
                "content": result["answer"],
                "sources": result["retrieved_chunks"]
            })

        except Exception as e:

            active_chat["messages"].append({
                "role": "assistant",
                "content": (
                    "I couldn't generate an answer right now.\n\n"
                    f"**Error:** {e}\n\n"
                    "Your research paper is still indexed. "
                    "Please try again later."
                ),
                "sources": []
            })

        st.rerun()

