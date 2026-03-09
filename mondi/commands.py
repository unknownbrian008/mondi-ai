# System Command Control

import os

def handle_command(cmd):

    if "update system" in cmd:
        os.system("sudo apt update && sudo apt upgrade -y")
        return "System updated."

    if "open browser" in cmd:
        os.system("firefox &")
        return "Opening browser."

    return None
