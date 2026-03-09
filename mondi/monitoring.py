#It's designed to give real-time system information about your Kali Linux machine. 
#This integrates well with the AI assistant to report CPU, memory, disk usage, network status, and running processes.


import psutil
import platform
import socket

# -----------------------------
# System Health Summary
# -----------------------------
def system_status():
    """
    Return CPU, memory, and disk usage percentages
    """
    status = {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory_percent": psutil.virtual_memory().percent,
        "disk_percent": psutil.disk_usage('/').percent
    }
    return status

# -----------------------------
# Network Information
# -----------------------------
def network_info():
    """
    Return basic network info: hostname, IP addresses
    """
    hostname = socket.gethostname()
    try:
        ip_address = socket.gethostbyname(hostname)
    except Exception:
        ip_address = "N/A"

    net_interfaces = {}
    for interface, addrs in psutil.net_if_addrs().items():
        net_interfaces[interface] = []
        for addr in addrs:
            net_interfaces[interface].append({
                "address": addr.address,
                "netmask": addr.netmask,
                "family": str(addr.family)
            })

    return {
        "hostname": hostname,
        "ip_address": ip_address,
        "interfaces": net_interfaces
    }

# -----------------------------
# Running Processes
# -----------------------------
def running_processes(limit=10):
    """
    List currently running processes (top N by CPU usage)
    """
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Sort by CPU usage descending
    processes = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)

    return processes[:limit]

# -----------------------------
# Full System Summary
# -----------------------------
def full_system_summary():
    """
    Returns a full summary of system health, network, and top processes
    """
    summary = {
        "system": {
            "platform": platform.system(),
            "platform_release": platform.release(),
            "platform_version": platform.version(),
            "architecture": platform.machine()
        },
        "status": system_status(),
        "network": network_info(),
        "top_processes": running_processes(limit=10)
    }
    return summary
