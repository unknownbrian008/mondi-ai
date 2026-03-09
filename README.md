# MondiAi: AI Cybersecurity Assistant for Kali Linux

![MondiAi](https://img.shields.io/badge/AI-Cybersecurity-blue)

**MondiAi** is a local, AI-powered cybersecurity assistant for **Kali Linux**.  
It acts like a “JARVIS” for security tasks: coordinating tools, analyzing outputs, automating workflows, and storing long-term memory — all offline.

---

## Features

- **Interactive CLI**: Type commands naturally to scan hosts, websites, or run workflows.
- **Security tool integration**: Nmap, Nikto, Metasploit, and more.
- **AI analysis**: Uses a local LLM to summarize scan results and suggest remediation.
- **Memory & embeddings**: Stores conversations and scan outputs in `memory.json` and `vector_db/`.
- **System monitoring**: CPU, memory, disk, and network information.
- **Script generation**: Automatically create automation scripts via AI prompts.
- **Offline operation**: Runs entirely locally with GPU acceleration (optional).

---

## Repository Structure

mondi-ai/
├── main.py
├── mondi/
│ ├── brain.py
│ ├── assistant.py
│ ├── voice.py
│ ├── memory.py
│ ├── llm.py
│ ├── commands.py
│ ├── analyzer.py
│ ├── tool_manager.py
│ ├── monitoring.py
│ └── config.py
├── tools/
│   ├── nikto_tool.py
│   ├── nmap_tool.py
│   ├── security_tools.py
│   └── system_tools.py
├── data/
│ ├── memory.json
│ └── vector_db/
├── workflows/
│ └── basic_network_audit.sh
├── scripts/
├── models/
├── requirements.txt
├── setup.sh
└── README.md


---

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/unknownbrian008/mondi-ai.git
cd mondi-ai


## Run setup script (Kali Linux)

chmod +x setup.sh
./setup.sh


## Activate Python virtual environment

source mondi_env/bin/activate


## Start MondiAi

python main.py


## Usage Examples

You: scan host 192.168.1.1
MondiAi: Open ports: 22, 80. Risk: SSH may allow brute-force attacks. Recommendation: use key-based authentication.

You: scan website http://example.com
MondiAi: Nikto scan detected outdated plugins. Recommendation: update server and disable unnecessary services.

You: system status
MondiAi: CPU: 12%, Memory: 34%, Disk: 50%

You: build script that backs up home directory
MondiAi: Script created in scripts/generated.sh


## Adding Security Tools

Place new tool modules in tools/.

Register them in mondi/tool_manager.py.

MondiAi can then call them and analyze results automatically.


## Configuration

Memory storage: data/memory.json

Vector embeddings: data/vector_db/

LLM: ollama with llama3 model by default (can be swapped).


## Recommended Upgrades

Voice control: via SpeechRecognition and pyttsx3.

Automated workflows: define .sh scripts in workflows/.

Report generation: AI-generated pentest reports saved in /reports/.

Autonomous AI agents: plan multi-step security assessments with LangChain.


## System Requirements

Kali Linux (tested on 2023+)

Python 3.9+

CPU or GPU (GPU recommended for faster LLM inference)

Installed security tools: Nmap, Nikto, Metasploit


## What MondiAi Can Do
Feature         	        Function

- Tool discovery	        Detect installed security tools
- Scan orchestration	        Run scans automatically
- AI analysis	                Explain results
- Workflow automation	        Run multi-tool audits
- Local operation	        No cloud needed
