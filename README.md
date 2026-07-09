# System Health Dashboard 🖥️

A color-coded terminal dashboard that monitors real-time system health
including disk usage, memory, CPU load, and service status.
Built with pure Python — no external libraries required.

## Demo Output
╔══════════════════════════════════╗
║     SYSTEM HEALTH DASHBOARD      ║
╚══════════════════════════════════╝
Hostname  : yash-ubuntu
Time      : 2026-07-09 11:45:00
── Disk Usage ──────────────────────
Used      : ▓▓▓▓░░░░░░  38%  ✓ OK
── Memory ──────────────────────────
Used      : ▓▓▓▓▓▓░░░░  61%  ⚠ WARNING
── CPU Load ────────────────────────
1m avg    : 0.42  ✓
── Services ────────────────────────
✓ nginx         RUNNING
✗ mysql         STOPPED  ← needs attention
────────────────────────────────────
Overall: 3/4 checks passed

## Features

- ✅ Real-time disk, memory and CPU monitoring
- ✅ Color-coded output — green/yellow/red based on thresholds
- ✅ Visual progress bars for usage metrics
- ✅ Service status checker (nginx, ssh, or any systemctl service)
- ✅ Overall health summary with pass/fail count
- ✅ Zero external dependencies — uses Python standard library only

## How to Run

```bash
# Clone the repo
git clone https://github.com/yashraj-1012/health-dashboard.git
cd health-dashboard

# Run the dashboard
python3 dashboard.py
```

## Thresholds

| Metric | Warning | Critical |
|--------|---------|----------|
| Disk   | 60%     | 80%      |
| Memory | 60%     | 80%      |

## Customization

To monitor different services, edit the `services` list in `dashboard.py`:

```python
services = ["nginx", "ssh", "mysql"]
```

## Skills Demonstrated

- Python functions, loops, dictionaries (Weeks 3)
- subprocess module — running shell commands from Python
- ANSI terminal color codes
- Linux system commands (df, free, /proc/loadavg, systemctl)
- Git version control and GitHub workflow

## Part of

AWS Cloud Engineer learning roadmap — Week 3 bonus project  
Following the [Cloud Engineer Roadmap 2026](https://youtu.be/w4c88CmYtuw)

## Author

Yashraj | Aspiring Cloud/DevOps Engineer  
📍 Learning AWS | Open to internship opportunities
