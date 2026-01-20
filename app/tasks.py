import os
import time
import subprocess
import requests
from app.state import tasks

FIRMAE_PATH = "/home/nu/Documents/soc-work/FirmAE"

def run_firmae_analysis(task_id: str):
    try:
        task = tasks[task_id]
        workdir = task["workdir"]
        os.makedirs(workdir, exist_ok=True)

        # ---------- Stage 1: Download firmware ----------
        task["status"] = "running"
        task["progress"] = 10

        firmware_url = task["firmware_url"]
        firmware_path = os.path.join(workdir, "firmware.bin")

        r = requests.get(firmware_url, timeout=60)
        r.raise_for_status()

        with open(firmware_path, "wb") as f:
            f.write(r.content)

        time.sleep(1)

        # ---------- Stage 2: Run FirmAE ----------
        task["progress"] = 40

        cmd = [
            "sudo", "bash", f"{FIRMAE_PATH}/run.sh",
            "-d", firmware_path
        ]

        log_path = os.path.join(workdir, "firmae.log")

        with open(log_path, "w") as log:
            subprocess.run(
                cmd,
                stdout=log,
                stderr=log,
                timeout=300
            )

        # ---------- Stage 3: Parse results ----------
        task["progress"] = 80

        strings_found = []
        with open(log_path, "r", errors="ignore") as f:
            content = f.read()
            for keyword in ["admin", "root", "telnet"]:
                if keyword in content:
                    strings_found.append(keyword)

        # ---------- Stage 4: Normalize output ----------
        task["progress"] = 100
        task["status"] = "completed"
        task["results"] = {
            "vulnerabilities": len(strings_found),
            "components": ["kernel", "busybox"],
            "risk_score": min(10.0, 2.0 + len(strings_found)),
            "strings": strings_found,
            "analysis_log": content[-2000:]
        }

    except Exception as e:
        task["status"] = "failed"
        task["error"] = str(e)
