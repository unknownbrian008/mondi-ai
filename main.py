#This is the entry point for running the assistant on Kali Linux. It integrates:

# -Security tools (security_tools.py)
# -System monitoring (system_tools.py)
# -Memory (memory.json + vector embeddings)
# -Analysis of results (analyzer.py)

#This script is interactive, allows natural-language commands, 
#and can be extended with workflows, voice, or autonomous agents later.


from mondi.brain import MondiSecBrain
from mondi.embeddings import store_memory
from mondi.memory import load_memory, save_memory
import os
import datetime

# Load conversation memory
MEMORY_FILE = "data/memory.json"
os.makedirs("data", exist_ok=True)
memory = load_memory()

# Initialize AI brain
brain = MondiSecBrain()

print("\n=== MondiAi: AI Cybersecurity Assistant ===")
print("Type 'exit' to quit\n")

while True:

    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Shutting down MondiAi...")
        break

    # Process the command using AI brain
    result = brain.process(user_input)

    # Print the AI response
    print("\nMondiAi:\n")
    print(result)
    print("-" * 50)

    # Store conversation in memory.json
    memory.setdefault("conversations", []).append({
        "timestamp": str(datetime.datetime.now()),
        "user": user_input,
        "mondi_response": result
    })

    save_memory(memory)

    # Store conversation in vector DB for context-aware retrieval
    store_memory(f"User: {user_input}\nMondiAi: {result}")
