import subprocess

def scan_web(target):

    cmd = [
        "nikto",
        "-h",
        target
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )

    return result.stdout
