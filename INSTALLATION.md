# Installation Guide

## Quick Start (25 minutes)

### Step 1: Install Ollama (5 min)

1. Download from https://ollama.ai/download
2. Install (follow installer)
3. Pull model:
```bash
ollama pull llama3.2
```

Verify:
```bash
ollama run llama3.2 "Hello"
```

### Step 2: Python Environment (8 min)

```bash
# Clone
git clone https://github.com/hamzabendaoud/virtual-teleadvisor.git
cd virtual-teleadvisor

# Create venv
python -m venv venv

# Activate
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Initialize System (5 min)

```bash
# Generate knowledge base
python scripts/generate_knowledge_base.py

# Build indices  
python scripts/build_index.py
```

### Step 4: Test (2 min)

```bash
# Quick test
python scripts/test_system.py
```

### Step 5: Run (1 min)

```bash
# Launch dashboard
streamlit run dashboard/app.py
```

Open: http://localhost:8501

---

## Troubleshooting

### Ollama Connection Error
```bash
# Make sure Ollama is running
ollama list

# Restart Ollama service
```

### Python Package Errors
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

### Out of Memory
Use lighter model:
```bash
ollama pull phi3:mini
```

---

## System Requirements

- **RAM**: 8GB minimum (16GB recommended)
- **Disk**: 6GB free space
- **OS**: Windows 10+, macOS, Linux

---

## Next Steps

1. Customize knowledge base in `data/knowledge_base/`
2. Adjust config in `config/config.yaml`
3. Explore notebooks in `notebooks/`
4. Deploy API: `uvicorn src.api.app:app`

---

**Need help?** Check GitHub issues or README.md
