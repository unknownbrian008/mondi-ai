#Provides a central place to manage configurable settings, paths, AI model options, and defaults.
#This makes the project modular and easier to maintain.


import os

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
MEMORY_FILE = os.path.join(DATA_DIR, "memory.json")
VECTOR_DB_DIR = os.path.join(DATA_DIR, "vector_db")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
WORKFLOWS_DIR = os.path.join(BASE_DIR, "workflows")
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")

# Ensure folders exist
for folder in [DATA_DIR, VECTOR_DB_DIR, REPORTS_DIR, WORKFLOWS_DIR, SCRIPTS_DIR]:
    os.makedirs(folder, exist_ok=True)

# -----------------------------
# AI / LLM Settings
# -----------------------------
LLM_MODEL_NAME = "llama3"         # Default local LLM
LLM_PATH = "/usr/local/bin/ollama"  # Ollama binary path

# Max tokens or context length for AI
MAX_TOKENS = 2048

# -----------------------------
# Security Tools Settings
# -----------------------------
DEFAULT_TOOLS = ["nmap", "nikto", "metasploit"]

# Default scan options
SCAN_OPTIONS = {
    "nmap": {
        "ports": None,   # Default: all ports
        "speed": 4       # Nmap -T4
    },
    "nikto": {
        "options": []    # Additional Nikto flags
    },
    "metasploit": {
        "resource_file": None
    }
}

# -----------------------------
# System Monitoring Settings
# -----------------------------
MONITORING = {
    "top_process_count": 10
}

# -----------------------------
# Logging / Debug
# -----------------------------
DEBUG_MODE = True
LOG_FILE = os.path.join(BASE_DIR, "mondi.log")
