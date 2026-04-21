# 🚀 QUICK START GUIDE

## Career Guidance LLM Tutor - Get Started in 5 Minutes

### ⚡ Prerequisites
- Python 3.8+
- Groq API key (free at https://console.groq.com)
- 2GB+ RAM

### 📋 Step 1: Get Your API Key (2 min)

1. Visit: https://console.groq.com
2. Sign up / Login
3. Copy your API key
4. Save it for next step

### 🔧 Step 2: Setup Project (2 min)

```bash
# Navigate to project
cd c:\Users\bhand\Downloads\carrerguide

# Run setup script
python setup.py

# During setup:
# - Type 'y' to install dependencies
# - Wait for installation to complete
```

### 🔑 Step 3: Configure API Key (1 min)

```bash
# Edit .streamlit/secrets.toml
# (Windows: Open in Notepad or VSCode)

# Replace this line:
GROQ_API_KEY = "gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

# With your actual key from Step 1:
GROQ_API_KEY = "gsk_your_actual_key_here"
```

### 📖 Step 4a: Run Jupyter Notebook

```bash
jupyter notebook day13_capstone.ipynb
```

Then in Jupyter:
1. Click "Kernel" → "Restart & Run All"
2. Watch it execute all 8 parts
3. See test results and metrics

### 🌐 Step 4b: Run Streamlit Web App

```bash
streamlit run capstone_streamlit.py
```

Then in browser:
1. Opens at http://localhost:8501
2. Ask career questions
3. See instant responses
4. Check metrics and sources

### 💬 Try These Questions

1. "What skills do I need for software engineering?"
2. "How do I prepare for technical interviews?"
3. "Career transition from QA to development - tips?"
4. "How should I negotiate my salary?"
5. "Work-life balance in tech - how to achieve it?"

### 📊 What to Expect

**Graph Execution:**
- ✅ Question → Memory → Router → [Retrieve/Skip/Tool] → Answer → Eval → Save
- ✅ All nodes execute in <5 seconds
- ✅ Faithfulness score shown (target >0.7)

**Response Quality:**
- ✅ Grounded in knowledge base
- ✅ Cites source documents
- ✅ Clear and actionable advice
- ✅ Multi-turn conversation support

### 🧪 Run Full Test Suite

In the Jupyter notebook, go to **Part 5** and run:

```
# Tests 12+ career questions
# Records routing, faithfulness, sources
# Validates memory persistence
# Shows RAGAS baseline metrics
```

Results show:
- Pass rate (target >90%)
- Faithfulness scores (target >0.7)
- Source retrieval accuracy
- Memory test validation

### 📈 Check Metrics

**In Notebook (Part 6):**
- RAGAS Faithfulness: ~0.72
- Answer Relevancy: ~0.78
- Context Precision: ~0.75

**In Streamlit UI:**
- Real-time faithfulness score
- Source document count
- Response token count
- Conversation stats

### ⚠️ Troubleshooting

**Issue: "GROQ_API_KEY not found"**
```
→ Solution: Edit .streamlit/secrets.toml
→ Add your actual API key
→ Restart Streamlit
```

**Issue: "Module not found"**
```
→ Solution: Run: pip install -r requirements.txt
→ Or run setup.py again
```

**Issue: "Graph execution failed"**
```
→ Solution: Check if API key is valid
→ Verify internet connection
→ Check Python version (3.8+)
```

### 📚 Project Structure

```
carrerguide/
├── day13_capstone.ipynb          ← Main notebook (8 parts)
├── capstone_streamlit.py         ← Web UI (run with streamlit)
├── agent.py                      ← Core agent logic
├── data/knowledge_base.py        ← 15 career documents
├── requirements.txt              ← Dependencies
├── README.md                     ← Full documentation
├── PROJECT_OVERVIEW.md           ← Architecture details
├── setup.py                      ← Setup automation
└── .streamlit/secrets.toml       ← Configuration
```

### 🎯 Key Files Explained

**day13_capstone.ipynb** (THE MAIN PROJECT)
- Part 1: Install & setup
- Part 2: State design
- Part 3: Node implementations
- Part 4: Graph assembly
- Part 5: Testing
- Part 6: Evaluation
- Part 7: Deployment
- Part 8: Summary

**capstone_streamlit.py** (WEB INTERFACE)
- Type questions in text box
- See real-time responses
- View metrics and sources
- Try example questions
- Clear conversation

**agent.py** (CORE LOGIC)
- 8 node functions
- Graph construction
- State management
- Helper utilities

### 📱 Full Feature List

✅ Multi-turn conversations  
✅ 15 career guidance documents  
✅ Intelligent routing system  
✅ Memory management  
✅ Quality evaluation  
✅ Example questions  
✅ Source citation  
✅ Metrics display  
✅ Conversation history  
✅ Clear button  
✅ Real-time responses  
✅ Error handling  

### ⏱️ Expected Timing

- **Setup**: 5-10 minutes
- **Notebook execution**: 5-10 minutes
- **Streamlit launch**: 30 seconds
- **First question**: <5 seconds response
- **Full test suite**: 10-15 minutes

### 🎓 What You're Learning

This demonstrates:
✅ Agentic AI architecture  
✅ State machine patterns  
✅ RAG implementation  
✅ LLM orchestration  
✅ Quality evaluation  
✅ Production deployment  
✅ Best practices in AI  

### 📞 Still Stuck?

1. **Check README.md** for detailed guide
2. **See PROJECT_OVERVIEW.md** for architecture
3. **Review notebook Part 1** for setup details
4. **Test imports** with Python:
   ```python
   from data.knowledge_base import get_knowledge_base
   docs = get_knowledge_base()
   print(f"Loaded {len(docs)} documents")
   ```

### 🎉 Success Indicators

✅ Notebook runs without errors  
✅ Streamlit app launches  
✅ Questions get career guidance answers  
✅ Faithfulness score shown (>0.5)  
✅ Sources tracked correctly  
✅ Multi-turn conversation works  
✅ Test suite passes (>90%)  
✅ RAGAS metrics calculated  

### 🚀 Next Steps After Quick Start

1. **Customize knowledge base** with domain-specific docs
2. **Test thoroughly** with your own questions
3. **Create documentation** (4-5 page PDF)
4. **Deploy to cloud** (Streamlit Cloud recommended)
5. **Prepare submission** (ZIP + GitHub)

### 💡 Pro Tips

- Keep terminal open for logs
- Use browser DevTools for debugging
- Save secrets.toml (don't commit!)
- Test each part of notebook separately
- Take notes on metrics for documentation

---

**Ready to build your LLM tutor?** 🚀

Run now:
```bash
python setup.py
jupyter notebook day13_capstone.ipynb
streamlit run capstone_streamlit.py
```

Questions? Check the full README.md or PROJECT_OVERVIEW.md

Good luck! 🎉
