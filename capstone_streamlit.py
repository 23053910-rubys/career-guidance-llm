"""
Career Guidance Agent - Streamlit UI
Interactive web interface for career guidance chatbot
"""

import os
import json
import streamlit as st
from datetime import datetime
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent import (
    initialize_embeddings,
    initialize_llm,
    initialize_vectordb,
    build_agent_graph,
    run_agent,
    format_response
)
from data.knowledge_base import get_knowledge_base


# ============================================================================
# STREAMLIT PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="Career Guidance Agent",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
        .main-header {
            color: #1f77b4;
            text-align: center;
            padding: 20px 0;
        }
        .response-box {
            background-color: #f0f2f6;
            padding: 15px;
            border-radius: 10px;
            margin: 10px 0;
        }
        .metrics-box {
            display: flex;
            gap: 20px;
            margin: 10px 0;
        }
        .metric {
            background-color: #e8f4f8;
            padding: 10px 15px;
            border-radius: 5px;
            flex: 1;
        }
        /* Compact spacing */
        .css-1dp5vir { margin-bottom: 0.5rem !important; }
    </style>
""", unsafe_allow_html=True)


# ============================================================================
# INITIALIZE SESSION STATE
# ============================================================================

@st.cache_resource
def load_agent_resources():
    """Initialize LLM, embeddings, and knowledge base"""
    # Get API key
    api_key = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY"))

    if not api_key:
        st.error("❌ GROQ_API_KEY not found. Please set it in .streamlit/secrets.toml")
        st.stop()

    # Initialize components
    embedder = initialize_embeddings()
    llm = initialize_llm(api_key)
    documents = get_knowledge_base()
    collection = initialize_vectordb(documents, embedder)

    # Build graph
    graph = build_agent_graph(llm, collection, embedder)

    return {
        "embedder": embedder,
        "llm": llm,
        "collection": collection,
        "graph": graph,
        "documents": documents
    }


# Initialize session state
if "resources" not in st.session_state:
    with st.spinner("🔄 Loading Career Guidance Agent..."):
        try:
            st.session_state.resources = load_agent_resources()
        except Exception as e:
            st.error(f"Failed to initialize agent: {str(e)}")
            st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = f"session_{datetime.now().timestamp()}"


# ============================================================================
# SIDEBAR CONFIGURATION
# ============================================================================

with st.sidebar:
    st.markdown("## 🎯 Career Guidance Agent")
    st.markdown("---")

    st.markdown("""
    ### About This Agent

    This AI-powered career guidance tutor helps you with:

    - **Career Assessment** - Evaluate your skills and find suitable paths
    - **Job Information** - Learn about different roles, salaries, and requirements
    - **Interview Prep** - Get tips for technical, behavioral, and design interviews
    - **Resume Help** - Optimize your resume and LinkedIn profile
    - **Skill Development** - Discover learning paths and resources
    - **Career Transitions** - Plan shifts between roles and industries

    ### How It Works

    1. Ask any career-related question
    2. The agent retrieves relevant knowledge from its database
    3. Generates personalized guidance based on context
    4. Evaluates answer quality for accuracy
    """)

    st.markdown("---")

    # Display conversation statistics
    if st.session_state.messages:
        st.markdown("### 📊 Conversation Stats")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Messages", len(st.session_state.messages))
        with col2:
            # Calculate average faithfulness
            faithfulness_scores = [
                m.get("faithfulness", 1.0)
                for m in st.session_state.messages
                if m.get("role") == "assistant" and "faithfulness" in m
            ]
            avg_faith = sum(faithfulness_scores) / len(faithfulness_scores) if faithfulness_scores else 0
            st.metric("Avg Faithfulness", f"{avg_faith:.2f}")

    st.markdown("---")

    # Clear conversation
    if st.button("🔄 Clear Conversation"):
        st.session_state.messages = []
        st.session_state.thread_id = f"session_{datetime.now().timestamp()}"
        st.success("✅ Conversation cleared!")
        st.rerun()

    # About knowledge base
    st.markdown("### 📚 Knowledge Base")
    st.info(f"📖 {len(st.session_state.resources['documents'])} career guidance documents available")


# ============================================================================
# MAIN INTERFACE
# ============================================================================

st.markdown("# 🎯 Career Guidance LLM Tutor")
st.markdown("**Your Personal AI Career Coach** | *Ask anything about careers, skills, and interviews*")
st.markdown("<hr style='margin: 0.5rem 0;'>", unsafe_allow_html=True)

# Display conversation history

if not st.session_state.messages:
    st.info("👋 Welcome! Ask me anything about careers, interviews, skills, and career transitions.")
else:
    for msg in st.session_state.messages:
        role = msg.get("role", "user")

        if role == "user":
            with st.chat_message("user", avatar="👤"):
                st.write(msg.get("content", ""))

        elif role == "assistant":
            with st.chat_message("assistant", avatar="🤖"):
                st.write(msg.get("content", ""))

                # Display metrics
                if "faithfulness" in msg:
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        faith_score = msg.get("faithfulness", 0.0)
                        faith_color = "🟢" if faith_score >= 0.7 else "🟡" if faith_score >= 0.5 else "🔴"
                        st.metric("Faithfulness", f"{faith_score:.2f}", help="Answer grounding in knowledge base")

                    if "sources" in msg and msg["sources"]:
                        with col2:
                            st.metric("Sources", len(msg.get("sources", [])))

                    if "timestamp" in msg:
                        with col3:
                            st.caption(f"⏱️ {msg['timestamp']}")


# ============================================================================
# USER INPUT
# ============================================================================

st.markdown("<hr style='margin: 0.5rem 0;'>", unsafe_allow_html=True)

# Chat input with Enter to submit
user_question = st.chat_input(
    placeholder="Ask anything about careers, interviews, skills... (Press Enter to submit)",
)

# Action buttons for examples and details - compact layout
col1, col2, col3 = st.columns([2, 1, 0.8])

with col1:
    example_index = st.selectbox(
        "📝 Examples:",
        options=range(7),
        format_func=lambda i: [
            "Select example...",
            "Software engineering skills",
            "Interview preparation",
            "QA to development transition",
            "Salary negotiation",
            "Work-life balance in tech",
            "DevOps career path"
        ][i],
        label_visibility="collapsed"
    )

    # If an example is selected, use it and trigger submission
    if example_index > 0:
        example_questions = [
            "",
            "What skills do I need for software engineering?",
            "How do I prepare for technical interviews?",
            "Career transition from QA to development - tips?",
            "How should I negotiate my salary?",
            "Work-life balance in tech careers?",
            "What's the career path for DevOps engineers?"
        ]
        user_question = example_questions[example_index]

with col2:
    show_details = st.checkbox("Details", value=False, label_visibility="collapsed")

with col3:
    pass  # Spacer for alignment


# ============================================================================
# PROCESS QUESTION
# ============================================================================

if user_question:
    with st.spinner(f"🤔 Analyzing your question and retrieving career guidance..."):
        try:
            # Run agent
            final_state = run_agent(
                st.session_state.resources["graph"],
                user_question,
                thread_id=st.session_state.thread_id
            )

            # Add to message history
            st.session_state.messages.append({
                "role": "user",
                "content": user_question,
                "timestamp": datetime.now().strftime("%H:%M:%S")
            })

            st.session_state.messages.append({
                "role": "assistant",
                "content": final_state.get("answer", "Unable to generate response"),
                "timestamp": datetime.now().strftime("%H:%M:%S"),
                "faithfulness": final_state.get("faithfulness", 0.0),
                "sources": final_state.get("sources", []),
                "route": final_state.get("route"),
                "token_count": len(final_state.get("answer", "").split())
            })

            # Show success message
            st.success("✅ Response generated!")
            st.rerun()

        except Exception as e:
            st.error(f"❌ Error processing question: {str(e)}")


# ============================================================================
# DETAILED METRICS (Optional)
# ============================================================================

if show_details and st.session_state.messages:
    st.markdown("---")
    st.markdown("## 📊 Detailed Metrics")

    # Last assistant response
    for msg in reversed(st.session_state.messages):
        if msg.get("role") == "assistant":
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric(
                    "Routing Decision",
                    msg.get("route", "N/A").upper()
                )

            with col2:
                st.metric(
                    "Faithfulness Score",
                    f"{msg.get('faithfulness', 0.0):.2f}/1.0"
                )

            with col3:
                st.metric(
                    "Response Length",
                    f"{msg.get('token_count', 0)} tokens"
                )

            with col4:
                sources = msg.get("sources", [])
                st.metric(
                    "Sources Used",
                    len(set(sources)) if sources else 0
                )

            # Show retrieved sources if available
            if msg.get("sources"):
                st.markdown("### 📚 Retrieved Sources")
                unique_sources = sorted(set(msg.get("sources", [])))
                for source in unique_sources:
                    st.caption(f"✓ {source}")

            break


# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; font-size: 12px;'>
    <p>🤖 Career Guidance LLM Tutor | Powered by Groq & LangGraph</p>
    <p>Built as part of Agentic AI Capstone Project</p>
</div>
""", unsafe_allow_html=True)
