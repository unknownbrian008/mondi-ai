#It is designed to intelligently analyze the output from security tools (like Nmap, Nikto, Metasploit) and generate human-readable summaries. 
#It uses the local LLM (Ollama or any LLM you’ve configured) to provide insights and recommendations.


from .llm import ask_llm
import datetime
import os
import json

# Folder to save analysis reports
REPORTS_DIR = "reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

def analyze_scan(tool_name, target, scan_output):
    """
    Analyze scan output using AI and generate a readable summary.
    
    Args:
        tool_name (str): Name of the tool (e.g., 'nmap', 'nikto')
        target (str): Host or URL scanned
        scan_output (str): Raw output from the tool
    
    Returns:
        str: AI-generated analysis summary
    """

    prompt = f"""
You are a cybersecurity analyst.

Tool: {tool_name}
Target: {target}

Analyze the following scan output and provide:
1. Detected services or vulnerabilities
2. Risk assessment
3. Recommended actions

Scan output:
{scan_output}

Provide a concise summary.
"""

    analysis = ask_llm(prompt)

    # Save analysis to a timestamped report
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = os.path.join(REPORTS_DIR, f"{tool_name}_{target}_{timestamp}.txt")

    with open(report_file, "w") as f:
        f.write(f"Tool: {tool_name}\nTarget: {target}\n\nScan Output:\n{scan_output}\n\nAnalysis:\n{analysis}\n")

    return analysis

def load_reports():
    """
    Load all saved reports from the reports directory.
    """
    reports = []
    for filename in os.listdir(REPORTS_DIR):
        if filename.endswith(".txt"):
            with open(os.path.join(REPORTS_DIR, filename), "r") as f:
                reports.append(f.read())
    return reports

def summarize_reports():
    """
    Generate a summary across all reports using AI.
    """
    reports = load_reports()
    if not reports:
        return "No reports available to summarize."

    combined_text = "\n\n".join(reports)

    prompt = f"""
You are a cybersecurity analyst.

Summarize the following reports, highlighting:
- Key vulnerabilities
- High-risk issues
- Recommended actions
- Patterns or repeated issues

Reports:
{combined_text}
"""

    summary = ask_llm(prompt)
    return summary
