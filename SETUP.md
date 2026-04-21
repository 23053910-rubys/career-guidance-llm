# Setup Guide for Career Guidance LLM Tutor

This guide will help you set up the project locally and deploy it.

## Prerequisites

- Python 3.8+
- Groq API key (free account at https://console.groq.com)
- Git

## Local Development Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/career-guidance-llm.git
cd career-guidance-llm
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

**For local development:**

1. Create `.env` file from example:
```bash
cp .env.example .env
```

2. Edit `.env` and add your Groq API key:
```env
GROQ_API_KEY=your_actual_api_key_here
```

**For Streamlit Cloud deployment:**

1. Create `.streamlit/secrets.toml`:
```bash
mkdir -p ~/.streamlit
cp .streamlit/secrets.example.toml ~/.streamlit/secrets.toml
```

2. Edit `~/.streamlit/secrets.toml` with your API key

### 5. Run the Application

```bash
# Using Streamlit
streamlit run capstone_streamlit.py

# Or use VS Code task (Ctrl+Shift+B)
```

The app will be available at `http://localhost:8501`

## Deployment to Streamlit Cloud

1. Push to GitHub (without `.env` file)
2. Go to https://share.streamlit.io
3. Deploy from GitHub repo
4. Add secrets in Streamlit Cloud dashboard:
   - Settings → Secrets
   - Add `GROQ_API_KEY = "your-key"`

## Troubleshooting

### API Key Not Found Error
- Check if `.env` file exists in project root
- Verify API key is valid at https://console.groq.com
- For Streamlit Cloud, ensure secret is added in dashboard

### Module Not Found Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Port Already in Use
```bash
# Change port
streamlit run capstone_streamlit.py --server.port 8502
```

## Important: Security

⚠️ **NEVER commit your API keys to GitHub!**

- `.env` file is already in `.gitignore`
- `.streamlit/secrets.toml` is already in `.gitignore`
- Use `.env.example` as a template for users
- Use environment variables or Streamlit Secrets for deployments

## Support

For issues or questions, please open a GitHub issue with:
- Error message/screenshot
- Steps to reproduce
- Python version
- OS information

## License

[Add your license here]
