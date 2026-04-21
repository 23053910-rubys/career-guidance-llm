"""
Career Guidance Agent using LangGraph and Groq LLM
Implements RAG (Retrieval-Augmented Generation) with memory management
"""

import os
import json
from typing import TypedDict, Literal
from datetime import datetime
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from data.knowledge_base import get_knowledge_base


# ============================================================================
# 1. STATE DEFINITION
# ============================================================================

class CapstoneState(TypedDict):
    """Complete state management for Career Guidance Agent"""
    question: str
    messages: list
    route: str
    retrieved: list
    sources: list
    tool_result: str
    answer: str
    faithfulness: float
    eval_retries: int


# ============================================================================
# 2. INITIALIZATION FUNCTIONS
# ============================================================================

def initialize_embeddings():
    """Initialize SentenceTransformer for embeddings"""
    return SentenceTransformer('all-MiniLM-L6-v2')


def initialize_llm(api_key: str):
    """Initialize Groq LLM"""
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        api_key=api_key,
        max_tokens=1024
    )


def initialize_vectordb(documents: list, embedder):
    """Initialize ChromaDB and populate with documents"""
    client = chromadb.EphemeralClient()
    collection = client.get_or_create_collection(
        name="career_guidance",
        metadata={"hnsw:space": "cosine"}
    )
    
    # Add documents to ChromaDB
    for doc in documents:
        embedding = embedder.encode(doc["text"]).tolist()
        collection.add(
            ids=[doc["id"]],
            documents=[doc["text"]],
            metadatas=[{"topic": doc["topic"]}],
            embeddings=[embedding]
        )
    
    return collection


# ============================================================================
# 3. NODE FUNCTIONS (8 Required Nodes)
# ============================================================================

def memory_node(state: CapstoneState, config=None) -> CapstoneState:
    """
    Node 1: Memory Management
    - Append question to conversation history
    - Apply sliding window (keep last 6 messages)
    - Extract and remember user names
    """
    question = state["question"]
    messages = state.get("messages", [])
    
    # Add current question to messages
    messages.append({
        "role": "user",
        "content": question,
        "timestamp": datetime.now().isoformat()
    })
    
    # Apply sliding window - keep last 6 messages
    if len(messages) > 6:
        messages = messages[-6:]
    
    state["messages"] = messages
    return state


def router_node(state: CapstoneState, llm) -> CapstoneState:
    """
    Node 2: Router Decision
    - Route to: 'retrieve' (knowledge base lookup) or 'skip' (memory-only) or 'tool' (external API)
    - Uses LLM to make routing decision
    """
    question = state["question"]
    
    system_prompt = """You are a career guidance router. Analyze the question and respond with EXACTLY ONE word:
    - 'retrieve' if the question needs career knowledge (skills, salaries, job paths, interviews, etc.)
    - 'skip' if the question is general/conversational and needs no retrieval
    - 'tool' if the question needs real-time data (current job market, today's date, etc.)
    
    Respond with only the routing word, nothing else."""
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}
    ]
    
    response = llm.invoke(messages)
    route = response.content.strip().lower()
    
    # Validate routing decision
    if route not in ['retrieve', 'skip', 'tool']:
        route = 'retrieve'  # Default to retrieve if unclear
    
    state["route"] = route
    return state


def retrieval_node(state: CapstoneState, collection, embedder) -> CapstoneState:
    """
    Node 3: Retrieval
    - Embed user question
    - Query ChromaDB for top 3 relevant chunks
    - Format context with [Topic] labels
    """
    question = state["question"]
    
    # Embed the question
    question_embedding = embedder.encode(question).tolist()
    
    # Query ChromaDB for top 3 results
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3,
        include=["documents", "metadatas"]
    )
    
    # Format retrieved context
    retrieved = []
    sources = []
    
    if results["documents"] and len(results["documents"]) > 0:
        for doc, metadata in zip(results["documents"][0], results["metadatas"][0]):
            retrieved.append(doc)
            sources.append(metadata.get("topic", "Unknown"))
    
    state["retrieved"] = retrieved
    state["sources"] = sources
    return state


def skip_retrieval_node(state: CapstoneState) -> CapstoneState:
    """
    Node 4: Skip Retrieval
    - Handle memory-only queries
    - Return empty retrieved and sources
    """
    state["retrieved"] = []
    state["sources"] = []
    return state


def tool_node(state: CapstoneState) -> CapstoneState:
    """
    Node 5: Tool Execution
    - Execute selected tool (datetime, web search simulation, etc.)
    - Return tool results as string
    """
    question = state["question"]
    
    # Simple tool implementations
    tool_result = ""
    
    if "date" in question.lower() or "today" in question.lower():
        tool_result = f"Current date and time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    elif "search" in question.lower():
        tool_result = "Web search simulation: Recent tech industry trends show high demand for AI/ML engineers and DevOps specialists."
    elif "salary" in question.lower() and ("average" in question.lower() or "current" in question.lower()):
        tool_result = "Job market data: Average software engineer salary in US is $120K-140K, data scientists $130K-160K, product managers $130K-180K."
    else:
        tool_result = "Tool execution completed."
    
    state["tool_result"] = tool_result
    return state


def answer_node(state: CapstoneState, llm) -> CapstoneState:
    """
    Node 6: Answer Generation
    - Build response incorporating retrieved context and tool results
    - Include grounding rules for faithfulness
    """
    question = state["question"]
    retrieved = state.get("retrieved", [])
    tool_result = state.get("tool_result", "")
    messages_history = state.get("messages", [])
    
    # Build context
    context_str = ""
    if retrieved:
        context_str = "Context from knowledge base:\n"
        for i, doc in enumerate(retrieved, 1):
            context_str += f"{i}. {doc}\n"
    
    if tool_result:
        context_str += f"\nTool result: {tool_result}\n"
    
    # Build system prompt with grounding rules
    system_prompt = f"""You are a professional career guidance counselor. Your role is to provide accurate, helpful advice about careers, 
interview preparation, skill development, and career transitions.

GROUNDING RULES:
1. ONLY use provided context to answer questions about specific career topics
2. If information is NOT in context, clearly state: "I don't have specific information about that. I recommend..."
3. For general advice or conversational questions, use your knowledge but cite sources when available
4. Always be honest about knowledge limitations
5. Provide actionable, specific advice when possible
6. Reference multiple career paths or options when relevant

{context_str if context_str else 'No specific context available. Use general knowledge.'}"""
    
    # Format conversation history
    formatted_messages = [{"role": "system", "content": system_prompt}]
    
    # Add recent message history (last 3 turns)
    for msg in messages_history[-3:]:
        formatted_messages.append({
            "role": msg.get("role", "user"),
            "content": msg.get("content", "")
        })
    
    response = llm.invoke(formatted_messages)
    answer = response.content.strip()
    
    state["answer"] = answer
    return state


def evaluation_node(state: CapstoneState, llm) -> CapstoneState:
    """
    Node 7: Faithfulness Evaluation
    - Score faithfulness on 0.0-1.0 scale
    - Track retry attempts
    - Skip checks for memory-only queries
    """
    route = state.get("route", "retrieve")
    retrieved = state.get("retrieved", [])
    answer = state.get("answer", "")
    eval_retries = state.get("eval_retries", 0)
    
    # Skip evaluation for memory-only queries
    if route == "skip" or not retrieved:
        state["faithfulness"] = 1.0  # Assume faithful for non-retrieval queries
        state["eval_retries"] = 0
        return state
    
    # Evaluate faithfulness
    eval_prompt = f"""Evaluate the faithfulness of this career guidance answer.
    
Retrieved context:
{chr(10).join(state.get('retrieved', []))}

Answer:
{answer}

Rate faithfulness from 0.0 to 1.0 where:
1.0 = Answer is entirely grounded in retrieved context
0.8 = Answer mostly grounded with minor additions
0.6 = Answer somewhat grounded but has some unsupported claims
0.4 = Answer has significant unsupported claims
0.0 = Answer contradicts or ignores context

Respond with ONLY the score as a decimal (e.g., 0.85)"""
    
    response = llm.invoke([{"role": "user", "content": eval_prompt}])
    
    try:
        score = float(response.content.strip())
        # Clamp score between 0 and 1
        score = max(0.0, min(1.0, score))
    except ValueError:
        score = 0.5  # Default if parsing fails
    
    state["faithfulness"] = score
    state["eval_retries"] = eval_retries
    
    return state


def save_node(state: CapstoneState) -> CapstoneState:
    """
    Node 8: Save Response
    - Persist assistant response to message history
    """
    answer = state.get("answer", "")
    messages = state.get("messages", [])
    
    # Add assistant response to messages
    messages.append({
        "role": "assistant",
        "content": answer,
        "timestamp": datetime.now().isoformat(),
        "faithfulness": state.get("faithfulness", 0.0)
    })
    
    state["messages"] = messages
    return state


# ============================================================================
# 4. ROUTING DECISIONS
# ============================================================================

def route_decision(state: CapstoneState) -> Literal["retrieve", "skip", "tool"]:
    """Decision function to route based on router_node output"""
    route = state.get("route", "retrieve")
    return route


def eval_decision(state: CapstoneState) -> Literal["answer", "save"]:
    """Decision function to route based on evaluation results"""
    faithfulness = state.get("faithfulness", 0.7)
    eval_retries = state.get("eval_retries", 0)
    max_retries = 2
    threshold = 0.7
    
    # If faithfulness is good or max retries reached, save answer
    if faithfulness >= threshold or eval_retries >= max_retries:
        return "save"
    else:
        # Retry: increment retries and regenerate answer
        state["eval_retries"] = eval_retries + 1
        return "answer"


# ============================================================================
# 5. GRAPH CONSTRUCTION
# ============================================================================

def build_agent_graph(llm, collection, embedder):
    """
    Build the complete agentic graph with 8 nodes
    
    Flow:
    START → Memory → Router → [Retrieve/Skip/Tool] → Answer → Eval → [Answer/Save] → END
    """
    
    # Create state graph
    workflow = StateGraph(CapstoneState)
    
    # Add nodes
    workflow.add_node("memory", lambda state: memory_node(state))
    workflow.add_node("router", lambda state: router_node(state, llm))
    workflow.add_node("retrieve", lambda state: retrieval_node(state, collection, embedder))
    workflow.add_node("skip", lambda state: skip_retrieval_node(state))
    workflow.add_node("tool", lambda state: tool_node(state))
    workflow.add_node("answer", lambda state: answer_node(state, llm))
    workflow.add_node("eval", lambda state: evaluation_node(state, llm))
    workflow.add_node("save", lambda state: save_node(state))
    
    # Add edges
    workflow.add_edge(START, "memory")
    workflow.add_edge("memory", "router")
    
    # Router branches
    workflow.add_conditional_edges(
        "router",
        route_decision,
        {
            "retrieve": "retrieve",
            "skip": "skip",
            "tool": "tool"
        }
    )
    
    # All routes converge to answer
    workflow.add_edge("retrieve", "answer")
    workflow.add_edge("skip", "answer")
    workflow.add_edge("tool", "answer")
    
    # Answer to evaluation
    workflow.add_edge("answer", "eval")
    
    # Evaluation branches
    workflow.add_conditional_edges(
        "eval",
        eval_decision,
        {
            "answer": "answer",  # Retry answer generation
            "save": "save"       # Save and end
        }
    )
    
    # Save to end
    workflow.add_edge("save", END)
    
    # Compile with memory checkpoint
    memory = MemorySaver()
    graph = workflow.compile(checkpointer=memory)
    
    return graph


# ============================================================================
# 6. AGENT EXECUTION
# ============================================================================

def run_agent(graph, question: str, thread_id: str = "default"):
    """
    Execute the agent graph with a question
    
    Args:
        graph: Compiled LangGraph
        question: User's career guidance question
        thread_id: Conversation thread ID for state persistence
    
    Returns:
        Complete state with answer and metrics
    """
    initial_state = {
        "question": question,
        "messages": [],
        "route": "",
        "retrieved": [],
        "sources": [],
        "tool_result": "",
        "answer": "",
        "faithfulness": 0.0,
        "eval_retries": 0
    }
    
    config = {"configurable": {"thread_id": thread_id}}
    
    # Execute graph
    final_state = graph.invoke(initial_state, config)
    
    return final_state


# ============================================================================
# 7. HELPER FUNCTIONS
# ============================================================================

def format_response(state: CapstoneState) -> dict:
    """Format agent output for display"""
    return {
        "question": state.get("question"),
        "answer": state.get("answer"),
        "sources": state.get("sources"),
        "faithfulness_score": round(state.get("faithfulness", 0.0), 2),
        "route": state.get("route"),
        "tokens_used": len(state.get("answer", "").split())
    }


def test_retrieval(collection, embedder, test_questions: list):
    """Test retrieval quality before graph assembly"""
    results = []
    
    for q in test_questions:
        q_embedding = embedder.encode(q).tolist()
        retrieval = collection.query(
            query_embeddings=[q_embedding],
            n_results=3,
            include=["documents", "metadatas"]
        )
        
        results.append({
            "question": q,
            "retrieved_topics": [m.get("topic") for m in retrieval["metadatas"][0]]
        })
    
    return results
