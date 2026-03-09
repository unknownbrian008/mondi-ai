#designed to work on Kali Linux.
#It installs dependencies, sets up Python packages, installs the local LLM (Ollama)
#Prepares the vector database and folder structure.


#!/bin/bash

# -----------------------------
# MondiAi Setup Script
# -----------------------------
# Safe installation for Kali Linux
# -----------------------------

echo "=== MondiAi Setup Script ==="

# Update system packages
echo "[1/6] Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install system dependencies for Python packages
echo "[2/6] Installing system packages for Python..."
sudo apt install -y python3-pip python3-venv build-essential libssl-dev libffi-dev \
                    libxml2-dev libxslt1-dev zlib1g-dev portaudio19-dev python3-pyaudio

# Create Python virtual environment
echo "[3/6] Creating Python virtual environment..."
python3 -m venv mondi_env
source mondi_env/bin/activate

# Upgrade pip
echo "[4/6] Upgrading pip..."
pip install --upgrade pip

# Install Python dependencies
echo "[5/6] Installing Python packages from requirements.txt..."
pip install -r requirements.txt

# Install Ollama (offline/local LLM)
if ! command -v ollama &> /dev/null
then
    echo "[6/6] Installing Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh
else
    echo "Ollama already installed."
fi

# Pull a local LLM model for offline use (adjust model name if needed)
echo "Pulling Llama 3 model for offline use..."
ollama pull llama3

# Create necessary folders for memory and vector DB
echo "Creating data directories..."
mkdir -p data/vector_db
touch data/memory.json

echo "=== Setup Complete ==="
echo "Activate virtual environment: source mondi_env/bin/activate"
echo "Run MondiAi: python main.py"
