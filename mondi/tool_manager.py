#It's designed to manage and coordinate all installed security tools on Kali Linux. 
#It acts as the central registry for tools like Nmap, Nikto, Metasploit.
#It makes it easy for Mondi to discover, validate, and run them safely.


import shutil
import importlib

# -----------------------------
# Predefined tools
# -----------------------------
TOOLS = {
    "nmap": {
        "module": "tools.nmap_tool",
        "function": "run_scan"
    },
    "nikto": {
        "module": "tools.nikto_tool",
        "function": "scan_web"
    },
    "metasploit": {
        "module": "tools.metasploit_tool",
        "function": "metasploit_exploit"
    }
}

# -----------------------------
# Check if tool is installed
# -----------------------------
def check_tool_installed(tool_name):
    """
    Check if the tool binary exists on system
    """
    if shutil.which(tool_name):
        return True
    return False

# -----------------------------
# List available tools
# -----------------------------
def list_available_tools():
    """
    Return a list of tools that are installed
    """
    available = []
    for tool_name in TOOLS.keys():
        if check_tool_installed(tool_name):
            available.append(tool_name)
    return available

# -----------------------------
# Run a tool dynamically
# -----------------------------
def run_tool(tool_name, target=None, extra_args=None):
    """
    Run a tool by its registered module and function.
    
    Args:
        tool_name (str): Tool name (must be registered in TOOLS)
        target (str): Target host/URL
        extra_args (dict): Optional arguments for the tool function
    
    Returns:
        str: Tool output
    """
    if tool_name not in TOOLS:
        return f"Tool '{tool_name}' not registered."

    if not check_tool_installed(tool_name):
        return f"Tool '{tool_name}' is not installed on the system."

    tool_info = TOOLS[tool_name]
    module_name = tool_info["module"]
    function_name = tool_info["function"]

    try:
        module = importlib.import_module(module_name)
        func = getattr(module, function_name)

        if extra_args is None:
            extra_args = {}

        if target:
            output = func(target, **extra_args)
        else:
            output = func(**extra_args)

        return output

    except Exception as e:
        return f"Error running tool '{tool_name}': {e}"
