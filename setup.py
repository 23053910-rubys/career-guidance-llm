#!/usr/bin/env python3
"""
Career Guidance LLM Tutor - Setup & Configuration Guide
This script helps you set up the project correctly
"""

import os
import sys
import subprocess
from pathlib import Path

def create_directories():
    """Create necessary directories"""
    dirs = [
        ".streamlit",
        "data",
        "docs",
    ]
    for d in dirs:
        Path(d).mkdir(exist_ok=True)
        print(f"✅ Created/verified directory: {d}")

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required. Current: {version.major}.{version.minor}")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def install_dependencies():
    """Install required packages"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def setup_secrets():
    """Create secrets.toml template if not exists"""
    secrets_dir = Path(".streamlit")
    secrets_file = secrets_dir / "secrets.toml"
    
    if secrets_file.exists():
        print(f"✅ Secrets file already exists: {secrets_file}")
    else:
        secrets_content = '''# Streamlit Secrets Configuration
# Get your Groq API key from: https://console.groq.com
GROQ_API_KEY = "gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
'''
        secrets_file.write_text(secrets_content)
        print(f"✅ Created secrets template: {secrets_file}")
        print("   ⚠️  Add your actual GROQ_API_KEY to .streamlit/secrets.toml")

def check_files():
    """Check if all required files exist"""
    required_files = [
        "day13_capstone.ipynb",
        "capstone_streamlit.py",
        "agent.py",
        "requirements.txt",
        "README.md",
        "data/knowledge_base.py",
    ]
    
    print("\n📋 Checking required files...")
    all_exist = True
    for f in required_files:
        path = Path(f)
        if path.exists():
            print(f"✅ {f}")
        else:
            print(f"❌ {f} (MISSING)")
            all_exist = False
    
    return all_exist

def test_imports():
    """Test if imports work"""
    print("\n🧪 Testing imports...")
    try:
        from data.knowledge_base import get_knowledge_base
        docs = get_knowledge_base()
        print(f"✅ Knowledge base loaded: {len(docs)} documents")
        
        try:
            from sentence_transformers import SentenceTransformer
            print("✅ SentenceTransformer available")
        except ImportError:
            print("⚠️  SentenceTransformer not yet installed")
        
        try:
            import chromadb
            print("✅ ChromaDB available")
        except ImportError:
            print("⚠️  ChromaDB not yet installed")
        
        try:
            from langchain_groq import ChatGroq
            print("✅ LangChain-Groq available")
        except ImportError:
            print("⚠️  LangChain-Groq not yet installed")
        
        return True
    except Exception as e:
        print(f"❌ Import test failed: {e}")
        return False

def main():
    """Run setup"""
    print("\n" + "="*80)
    print("🚀 Career Guidance LLM Tutor - Setup Guide")
    print("="*80 + "\n")
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Create directories
    create_directories()
    
    # Check files
    if not check_files():
        print("\n⚠️  Some files are missing!")
        return False
    
    # Setup secrets
    setup_secrets()
    
    # Install dependencies
    print("\nDependencies needed:")
    print("  - langchain")
    print("  - langchain-groq")
    print("  - langgraph")
    print("  - chromadb")
    print("  - sentence-transformers")
    print("  - streamlit")
    
    response = input("\nInstall dependencies now? (y/n): ").lower()
    if response == 'y':
        if not install_dependencies():
            return False
    
    # Test imports
    test_imports()
    
    # Print next steps
    print("\n" + "="*80)
    print("📋 NEXT STEPS:")
    print("="*80)
    print("\n1. Configure API Key:")
    print("   - Edit: .streamlit/secrets.toml")
    print("   - Add your GROQ_API_KEY")
    print("   - Get key from: https://console.groq.com")
    
    print("\n2. Run Jupyter Notebook:")
    print("   jupyter notebook day13_capstone.ipynb")
    
    print("\n3. Launch Streamlit App:")
    print("   streamlit run capstone_streamlit.py")
    
    print("\n4. Test Questions:")
    print("   Ask career-related questions in the UI")
    
    print("\n5. Create Documentation:")
    print("   Write 4-5 page PDF with your findings")
    
    print("\n6. Prepare Submission:")
    print("   - ZIP all files")
    print("   - Push to GitHub")
    print("   - Submit by deadline")
    
    print("\n" + "="*80)
    print("✅ Setup complete! You're ready to start.")
    print("="*80 + "\n")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
