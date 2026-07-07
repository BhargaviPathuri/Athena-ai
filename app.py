import streamlit as st
import ollama

from athena.prompts import SYSTEM_PROMPT
from athena.voice import speak

from athena.database import (
    generate_sql,
    explain_sql,
    optimize_query
)

from athena.db_browser import (
    get_tables,
    get_columns,
    preview_table
)

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Athena AI",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------------------------------
# SESSION
# ---------------------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/4712/4712027.png",
        width=90
    )

    st.title("Athena AI")

    st.caption("Local AI Database Copilot")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "💬 Chat",
            "🗄 Database Explorer",
            "⚡ Generate SQL",
            "📖 Explain SQL",
            "🚀 Optimize SQL"
        ]
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "Upload SQL File",
        type=["sql", "txt"]
    )

    if uploaded_file is not None:

        sql_text = uploaded_file.read().decode("utf-8")

        if st.button("Explain Uploaded SQL"):

            prompt = f"""
Explain this SQL code.

{sql_text}
"""

            response = ollama.chat(
                model="qwen3:8b",
                messages=[
                    {
                        "role":"user",
                        "content":prompt
                    }
                ]
            )

            st.write(response["message"]["content"])

    st.divider()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = [
            {
                "role":"system",
                "content":SYSTEM_PROMPT
            }
        ]

        st.rerun()

# =====================================================
# CHAT PAGE
# =====================================================

if page == "💬 Chat":

    st.title("🤖 Athena AI")

    st.subheader("Your Local AI Database Copilot")

    st.caption(
        f"Conversation Messages : {len(st.session_state.messages)-1}"
    )

    for message in st.session_state.messages:

        if message["role"] == "system":
            continue

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask Athena anything..."
    )

    if prompt:

        st.session_state.messages.append(
            {
                "role":"user",
                "content":prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        response = ollama.chat(
            model="qwen3:8b",
            messages=st.session_state.messages
        )

        answer = response["message"]["content"]

        with st.chat_message("assistant"):
            st.markdown(answer)

        speak(answer)

        st.session_state.messages.append(
            {
                "role":"assistant",
                "content":answer
            }
        )

# =====================================================
# DATABASE EXPLORER
# =====================================================

elif page == "🗄 Database Explorer":

    st.title("🗄 Database Explorer")

    st.success("Connected to company.db")

    tables = get_tables()

    table = st.selectbox(
        "Select Table",
        tables
    )

    columns = get_columns(table)

    st.subheader("Columns")

    st.dataframe(columns)

    st.subheader("Data Preview")

    df = preview_table(table)

    st.dataframe(df, use_container_width=True)

    st.metric(
        "Rows Shown",
        len(df)
    )

  # =====================================================
# GENERATE SQL
# =====================================================

elif page == "⚡ Generate SQL":

    st.title("⚡ AI SQL Generator")

    question = st.text_area(
        "Describe what SQL query you need"
    )

    if st.button("Generate SQL"):

        with st.spinner("Athena is generating SQL..."):

            sql = generate_sql(question)

        st.success("SQL Generated!")

        st.code(
            sql,
            language="sql"
        )

# =====================================================
# EXPLAIN SQL
# =====================================================

elif page == "📖 Explain SQL":

    st.title("📖 SQL Explainer")

    sql = st.text_area(
        "Paste SQL Query"
    )

    if st.button("Explain SQL"):

        with st.spinner("Analyzing SQL..."):

            explanation = explain_sql(sql)

        st.markdown(explanation)

# =====================================================
# OPTIMIZE SQL
# =====================================================

elif page == "🚀 Optimize SQL":

    st.title("🚀 SQL Optimizer")

    sql = st.text_area(
        "Paste SQL Query"
    )

    if st.button("Optimize SQL"):

        with st.spinner("Optimizing query..."):

            optimized = optimize_query(sql)

        st.markdown(optimized)

# =====================================================
# FOOTER
# =====================================================

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.caption("🤖 Athena AI")

with col2:
    st.caption("Powered by Ollama + Qwen3:8B")

with col3:
    st.caption("Built with ❤️ using Streamlit")  