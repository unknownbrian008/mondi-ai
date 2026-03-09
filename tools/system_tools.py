#This module provides safe system-level utilities that your AI assistant can call to control and inspect the Kali Linux system.
#It includes functions for:

# -running terminal commands safely
# -opening applications
# -checking system information
# -file operations
# -network status

#It uses psutil for system monitoring.


import subprocess
import psutil
import os
import shutil

# -----------------------------
# Run terminal command
# -----------------------------
def run_command(command):

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )

        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }

    except Exception as e:
        return {"error": str(e)}


# -----------------------------
# Open application
# -----------------------------
def open_application(app_name):

    try:
        subprocess.Popen([app_name])
        return f"{app_name} launched"

    except Exception as e:
        return f"Failed to open {app_name}: {e}"


# -----------------------------
# System Information
# -----------------------------
def system_info():

    info = {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory_percent": psutil.virtual_memory().percent,
        "disk_percent": psutil.disk_usage('/').percent,
        "process_count": len(psutil.pids())
    }

    return info


# -----------------------------
# Network Information
# -----------------------------
def network_info():

    addrs = psutil.net_if_addrs()

    network_data = {}

    for interface, addr_list in addrs.items():

        network_data[interface] = []

        for addr in addr_list:

            network_data[interface].append({
                "address": addr.address,
                "netmask": addr.netmask
            })

    return network_data


# -----------------------------
# File operations
# -----------------------------
def list_files(path="."):

    try:
        return os.listdir(path)

    except Exception as e:
        return str(e)


def copy_file(source, destination):

    try:
        shutil.copy(source, destination)
        return "File copied successfully"

    except Exception as e:
        return str(e)


def delete_file(path):

    try:
        os.remove(path)
        return "File deleted"

    except Exception as e:
        return str(e)


# -----------------------------
# Check installed program
# -----------------------------
def check_program(program):

    if shutil.which(program):
        return f"{program} is installed"

    return f"{program} not found"
