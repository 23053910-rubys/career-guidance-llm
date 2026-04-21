# Career Guidance LLM Tutor - Project Overview

## 🎯 Executive Summary

This project implements a **Career Guidance LLM Tutor** using advanced agentic AI principles with LangGraph. It demonstrates:

- **State Machine Architecture**: 8-node LangGraph with intelligent routing
- **RAG Implementation**: Retrieval-Augmented Generation with 15 career documents
- **Quality Evaluation**: Faithfulness scoring with automatic retry logic
- **Production Deployment**: Fully functional Streamlit web interface
- **Memory Management**: Multi-turn conversations with sliding window approach

## 📊 Project Metrics

| Aspect | Details |
|--------|---------|
| **Graph Nodes** | 8 (Memory, Router, Retrieve, Skip, Tool, Answer, Eval, Save) |
| **Knowledge Base** | 15 career guidance documents (100-500 words each) |
| **Test Coverage** | 12+ questions + 2 red-team tests |
| **Evaluation Method** | RAGAS (Faithfulness, Answer Relevancy, Context Precision) |
| **Target Metrics** | Faithfulness >0.7, Relevancy >0.8, Precision >0.7 |
| **Memory Window** | 6 messages (sliding window) |
| **Retry Logic** | Max 2 evaluation retries with 0.7 threshold |
| **Deployment** | Streamlit UI (local + cloud capable) |

## 🏗️ Architecture Overview

### Node Flow

```
START
  ↓
[MEMORY] → Append to history, apply sliding window
  ↓
[ROUTER] → Decide: retrieve | skip | tool
  ↓
  ├→ [RETRIEVE] → ChromaDB similarity search
  ├→ [SKIP]     → Skip retrieval
  └→ [TOOL]     → Execute external tools
  ↓
[ANSWER] → Generate response with grounding
  ↓
[EVAL]   → Score faithfulness (0.0-1.0)
  ↓
  ├→ Faith ≥ 0.7? → [SAVE] → Persist to history → END
  └→ Retries < 2?  → [ANSWER] → Retry (max 2x)
```

### Component Architecture

```
┌─────────────────────────────────────┐
│      STREAMLIT WEB UI               │
│  • Chat interface                   │
│  • Conversation history             │
│  • Metrics display                  │
│  • Configuration                    │
└────────────┬────────────────────────┘
             │
┌────────────▼────────────────────────┐
│    LANGGRAPH STATE MACHINE          │
│  • 8 specialized nodes              │
│  • Conditional routing              │
│  • Memory checkpointing             │
└────────────┬────────────────────────┘
             │
      ┌──────┴──────┬─────────┐
      │             │         │
┌─────▼──┐   ┌──────▼──┐  ┌──▼──────┐
│  Groq  │   │ ChromaDB│  │  Tools  │
│  LLM   │   │  VectorDB  │  Datetime│
└────────┘   └─────────┘  │  Web    │
                           └─────────┘
```

## 📁 Project Files

### Core Files
- **day13_capstone.ipynb** (2000+ lines)
  - Part 1: Environment setup
  - Part 2: State design
  - Part 3: Node implementations (8 nodes)
  - Part 4: Graph assembly
  - Part 5: Testing (12+ questions)
  - Part 6: RAGAS evaluation
  - Part 7: Streamlit deployment
  - Part 8: Documentation

- **agent.py** (400+ lines)
  - Core agent logic
  - All 8 node functions
  - Graph construction
  - Helper utilities

- **capstone_streamlit.py** (350+ lines)
  - Full Streamlit UI
  - Session management
  - Chat interface
  - Metrics display

### Data Files
- **data/knowledge_base.py**
  - 15 career guidance documents
  - Topics: assessment, engineering, data science, PM, design, DevOps, security, interviews, resumes, salary, learning, remote work, leadership, transitions, burnout

### Configuration
- **.streamlit/secrets.toml** - API key template
- **requirements.txt** - Dependencies
- **README.md** - Comprehensive guide
- **setup.py** - Setup automation
- **.gitignore** - Git exclusions

## 🔬 Technical Stack

| Layer | Technology |
|-------|-----------|
| **LLM** | Groq API (llama-3.3-70b-versatile) |
| **Framework** | LangGraph (0.0.27) |
| **Embeddings** | SentenceTransformer (all-MiniLM-L6-v2) |
| **Vector DB** | ChromaDB (4.13) |
| **UI** | Streamlit (1.28) |
| **State** | TypedDict + MemorySaver |
| **Language** | Python 3.8+ |

## 🧪 Testing Strategy

### Test Categories
1. **Unit Tests** (8 tests)
   - Each node tested independently
   - Validates state transitions
   - Checks error handling

2. **Integration Tests** (12+ questions)
   - End-to-end graph execution
   - Covers 6 career topic areas
   - Tests routing accuracy
   - Records faithfulness scores

3. **Red-team Tests** (2 tests)
   - Out-of-scope questions
   - Adversarial input
   - Validates safety guardrails

4. **Memory Tests** (3-turn conversation)
   - Multi-turn persistence
   - Sliding window enforcement
   - Message history accuracy

## 📈 Performance Targets

### RAGAS Metrics
- **Faithfulness**: Answer grounded in retrieval context
  - Target: > 0.7
  - Measures: Hallucination prevention
  
- **Answer Relevancy**: Response addresses question
  - Target: > 0.8
  - Measures: Question understanding
  
- **Context Precision**: Retrieved docs are relevant
  - Target: > 0.7
  - Measures: Retrieval quality

### Operational Metrics
- **Graph Execution**: 0 errors
- **Response Latency**: < 5 seconds
- **Memory Usage**: < 2GB
- **Token Efficiency**: < 1000 tokens/response
- **Test Pass Rate**: > 90%

## ✨ Key Features

### Smart Routing
Uses LLM to decide:
- **retrieve**: Knowledge base needed (skills, salaries, jobs)
- **skip**: General conversation (no retrieval)
- **tool**: External data needed (date, market, search)

### Quality Evaluation
- Automatic faithfulness scoring
- Retry mechanism (max 2x) for low scores
- Confidence threshold (0.7) before saving
- Skip evaluation for non-retrieval queries

### Memory Management
- Sliding window (6 messages max)
- Token-conscious conversation
- Conversation thread persistence
- Full history tracking

### Tool Integration
- **datetime**: Current date/time
- **search**: Web search simulation
- **market**: Job market data
- **custom**: Extensible architecture

## 🚀 Deployment Modes

### Local Development
```bash
jupyter notebook day13_capstone.ipynb  # Development
streamlit run capstone_streamlit.py    # Testing
```

### Cloud Deployment (Streamlit Cloud)
1. Push code to GitHub
2. Connect at share.streamlit.io
3. Add GROQ_API_KEY to secrets
4. Auto-deploy on push

## 📋 Implementation Checklist

### ✅ Completed
- [x] 8-node LangGraph implementation
- [x] 15 document knowledge base
- [x] SentenceTransformer embeddings
- [x] ChromaDB vector storage
- [x] Memory management with sliding window
- [x] Faithfulness evaluation system
- [x] Retry logic (max 2 attempts)
- [x] Streamlit UI (full-featured)
- [x] Multi-turn conversation support
- [x] Test suite (12+ questions)
- [x] Red-team testing (2 tests)
- [x] RAGAS evaluation framework
- [x] Documentation (8 notebook parts)
- [x] Error handling throughout
- [x] Configuration management

## 🔐 Security & Best Practices

✅ No hardcoded API keys  
✅ Environment variable management  
✅ Input validation on all nodes  
✅ Graceful error handling  
✅ Rate limiting ready  
✅ User session isolation  
✅ Conversation privacy  

## 📚 Knowledge Base Topics

1. **Career Assessment** - Skills evaluation
2. **Software Engineering** - SE career paths
3. **Data Science** - DS/ML careers
4. **Product Management** - PM roles
5. **Design** - UX/UI careers
6. **DevOps** - DevOps/Cloud careers
7. **Security** - Cybersecurity roles
8. **Interviews** - Interview prep
9. **Resumes** - Resume optimization
10. **Salary** - Compensation negotiation
11. **Learning** - Skill development
12. **Remote Work** - Distributed teams
13. **Leadership** - Career advancement
14. **Transitions** - Career changes
15. **Wellness** - Burnout prevention

## 🎯 Unique Improvements

1. **Intelligent Routing** - LLM-based decision system
2. **Dual-mode Operation** - Works with or without retrieval
3. **Memory Efficiency** - Sliding window prevents token waste
4. **Evaluation Loop** - Automatic quality checks with retries
5. **Tool Extensibility** - Easy to add new tools
6. **Thread Persistence** - Resume conversations
7. **RAGAS Integration** - Standard evaluation metrics
8. **Production UI** - Fully functional Streamlit app

## 📝 Documentation Deliverables

### Notebook (day13_capstone.ipynb)
- 8 complete parts
- 100+ cells
- 2000+ lines of code
- Inline explanations
- Test results recorded
- Metrics documented

### Code Files
- agent.py: Reusable agent module
- capstone_streamlit.py: Web UI
- knowledge_base.py: Documents
- setup.py: Automation

### External Documentation
- README.md: Setup & usage
- requirements.txt: Dependencies
- .gitignore: Git configuration
- This file: Overview

## ⏱️ Timeline

- **Development**: Multi-part notebook structure
- **Testing**: 12+ questions + validation
- **Evaluation**: RAGAS metrics calculation
- **Deployment**: Streamlit ready
- **Submission**: Deadline April 21, 2026, 11:59 PM

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Advanced LLM application design
- ✅ State machine architecture
- ✅ RAG implementation
- ✅ Quality evaluation frameworks
- ✅ Production deployment
- ✅ Best practices in AI/ML
- ✅ System integration patterns
- ✅ Professional code standards

## 🤝 Support & Resources

- **LangGraph**: https://python.langchain.com/docs/langgraph
- **Groq API**: https://console.groq.com
- **Streamlit**: https://docs.streamlit.io
- **ChromaDB**: https://docs.trychroma.com
- **Sentence Transformers**: https://www.sbert.net

## 📞 Quick Reference

### To Start
```bash
python setup.py                              # Run setup
jupyter notebook day13_capstone.ipynb        # Open notebook
streamlit run capstone_streamlit.py          # Run UI
```

### Key Commands
```bash
pip install -r requirements.txt              # Install deps
python -m pytest                             # Run tests
streamlit run capstone_streamlit.py          # Launch app
git push                                     # Push to GitHub
```

### Configuration
- API Key: `.streamlit/secrets.toml`
- Model: `llama-3.3-70b-versatile`
- Threshold: `0.7` (faithfulness)
- Window: `6` (messages)

---

**Career Guidance LLM Tutor**  
Agentic AI Capstone Project  
Built with LangGraph + Groq + Streamlit  
April 2026
