#Acts as the central AI brain that coordinates:
# -Security tool execution
# -System monitoring
# -Memory logging
# -AI analysis via analyzer.py
#This is the core interface Mondi uses to “think” and respond to commands.


from mondi import analyzer
from mondi.tool_manager import list_available_tools, run_tool
from mondi.monitoring import full_system_summary
from mondi.memory import load_memory, save_memory
from mondi.embeddings import store_memory
from mondi.config import MEMORY_FILE
import datetime

class MondiAiBrain:
    """
    Central AI brain for MondiAi
    Handles user commands, runs tools, and provides AI summaries.
    """

    def __init__(self):
        # Load memory on startup
        self.memory = load_memory()

    def process(self, command):
        """
        Main command processor
        """
        command_lower = command.lower()

        # -----------------------------
        # Exit command
        # -----------------------------
        if command_lower in ["exit", "quit"]:
            return "Shutting down MondiAi..."

        # -----------------------------
        # List available tools
        # -----------------------------
        if command_lower in ["list tools", "tools available"]:
            tools = list_available_tools()
            return f"Available tools: {', '.join(tools) if tools else 'No tools installed.'}"

        # -----------------------------
        # System monitoring
        # -----------------------------
        if "system status" in command_lower or "monitor" in command_lower:
            status = full_system_summary()
            return status

        # -----------------------------
        # Run security tool commands
        # -----------------------------
        # Example: "scan host 192.168.1.1 with nmap"
        if command_lower.startswith("scan"):
            parts = command.split()
            # Determine target
            target = None
            tool = None

            for word in parts:
                # Check if word is a known tool
                if word.lower() in list_available_tools():
                    tool = word.lower()
                # If IP or URL, treat as target
                if "." in word or ":" in word:
                    target = word

            if not tool:
                # Default to nmap if available
                if "nmap" in list_available_tools():
                    tool = "nmap"
                else:
                    return "No scan tool specified or installed."

            if not target:
                return "No target specified."

            # Run tool
            scan_output = run_tool(tool, target=target)

            # Analyze output
            analysis = analyzer.analyze_scan(tool, target, scan_output)

            # Log to memory.json
            self._log_memory(command, analysis)

            return analysis

        # -----------------------------
        # Unknown command
        # -----------------------------
        return "Command not recognized. You can ask me to 'scan', 'list tools', or 'system status'."

    def _log_memory(self, user_input, ai_response):
        """
        Store conversation in memory.json and vector_db
        """
        timestamp = str(datetime.datetime.now())

        # Update memory.json
        self.memory.setdefault("conversations", []).append({
            "timestamp": timestamp,
            "user": user_input,
            "mondi_response": ai_response
        })
        save_memory(self.memory)

        # Update vector database
        store_memory(f"User: {user_input}\nMondiSec: {ai_response}")
