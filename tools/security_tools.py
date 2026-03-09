#Designed to safely coordinate Kali Linux security tools and provide structured outputs that the AI can analyze.
#It’s modular, safe, and supports Nmap, Nikto, and Metasploit Framework (msfconsole) as starter examples. 
#Later, you can extend it to tools like Wireshark, Gobuster, or custom scripts.


import subprocess
import shutil
import os

# -----------------------------
# Nmap scanner
# -----------------------------
def nmap_scan(target, ports=None):
    """
    Run Nmap scan on target host.
    :param target: IP or hostname
    :param ports: Optional port range string, e.g., "22-80"
    :return: Scan output as string
    """

    if not shutil.which("nmap"):
        return "Nmap is not installed."

    cmd = ["nmap", "-sV", "-T4"]

    if ports:
        cmd += ["-p", ports]

    cmd.append(target)

    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout
    except Exception as e:
        return str(e)


# -----------------------------
# Nikto web scanner
# -----------------------------
def nikto_scan(target_url):
    """
    Run Nikto scan on target URL.
    :param target_url: URL to scan
    :return: Scan output as string
    """

    if not shutil.which("nikto"):
        return "Nikto is not installed."

    cmd = ["nikto", "-h", target_url]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout
    except Exception as e:
        return str(e)


# -----------------------------
# Metasploit automation (safe wrapper)
# -----------------------------
def metasploit_exploit(resource_file=None):
    """
    Launch Metasploit Framework in batch mode with a resource file.
    :param resource_file: Path to .rc script
    :return: Output as string
    """
    if not shutil.which("msfconsole"):
        return "Metasploit Framework not installed."

    cmd = ["msfconsole", "-q", "-r", resource_file] if resource_file else ["msfconsole", "-q"]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        return result.stdout
    except subprocess.TimeoutExpired:
        return "Metasploit execution timed out."
    except Exception as e:
        return str(e)


# -----------------------------
# Utility: check if tool installed
# -----------------------------
def check_tool(tool_name):
    """
    Verify if a tool is installed
    """
    if shutil.which(tool_name):
        return f"{tool_name} is installed"
    return f"{tool_name} not found"


# -----------------------------
# Example: scan and summarize (for AI processing)
# -----------------------------
def scan_and_return(tool, target):
    """
    Run a scan and return raw output for AI analysis
    """
    if tool.lower() == "nmap":
        return nmap_scan(target)
    if tool.lower() == "nikto":
        return nikto_scan(target)
    if tool.lower() == "metasploit":
        return metasploit_exploit(target)
    return "Unknown tool"
