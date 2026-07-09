#!/usr/bin/env python3
import subprocess
import datetime
import socket

# Color codes
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
CYAN   = "\033[96m"
RESET  = "\033[0m"
GRAY   = "\033[90m"

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip()

def color_status(value, warn=60, crit=80):
    if value >= crit:
        return RED, "✗ CRITICAL"
    elif value >= warn:
        return YELLOW, "⚠ WARNING"
    else:
        return GREEN, "✓ OK"

def make_bar(percent, width=10):
    filled = int(width * percent / 100)
    return "▓" * filled + "░" * (width - filled)

def get_disk():
    out = run_cmd("df / | tail -1 | awk '{print $5}'")
    return int(out.replace("%", ""))

def get_memory():
    total = run_cmd("free | grep Mem | awk '{print $2}'")
    used  = run_cmd("free | grep Mem | awk '{print $3}'")
    return round(int(used) / int(total) * 100)

def get_cpu_load():
    return run_cmd("cat /proc/loadavg | awk '{print $1}'")

def check_service(name):
    out = run_cmd(f"systemctl is-active {name}")
    return out == "active"


def show_dashboard():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    host = socket.gethostname()
    passed = 0
    total = 0

    print(f"\n{CYAN}╔══════════════════════════════════╗")
    print(f"║     SYSTEM HEALTH DASHBOARD      ║")
    print(f"╚══════════════════════════════════╝{RESET}")
    print(f"{GRAY}Hostname  : {RESET}{host}")
    print(f"{GRAY}Time      : {RESET}{now}\n")

    # Disk
    disk = get_disk()
    col, status = color_status(disk)
    total += 1
    if "OK" in status: passed += 1
    print(f"{GRAY}── Disk Usage ──────────────────────{RESET}")
    print(f"{GRAY}Used      : {col}{make_bar(disk)}  {disk}%  {status}{RESET}\n")

    # Memory
    mem = get_memory()
    col, status = color_status(mem)
    total += 1
    if "OK" in status: passed += 1
    print(f"{GRAY}── Memory ──────────────────────────{RESET}")
    print(f"{GRAY}Used      : {col}{make_bar(mem)}  {mem}%  {status}{RESET}\n")

    # CPU
    cpu = get_cpu_load()
    print(f"{GRAY}── CPU Load ────────────────────────{RESET}")
    print(f"{GRAY}1m avg    : {GREEN}{cpu}  ✓{RESET}\n")

    # Services
    services = ["nginx", "ssh"]
    print(f"{GRAY}── Services ────────────────────────{RESET}")
    for svc in services:
        total += 1
        if check_service(svc):
            passed += 1
            print(f"  {GREEN}✓ {svc:<14} RUNNING{RESET}")
        else:
            print(f"  {RED}✗ {svc:<14} STOPPED  ← needs attention{RESET}")

    # Summary
    print(f"\n{GRAY}────────────────────────────────────{RESET}")
    summary_col = GREEN if passed == total else YELLOW if passed >= total//2 else RED
    print(f"{summary_col}Overall: {passed}/{total} checks passed{RESET}\n")

if __name__ == "__main__":
    show_dashboard()
