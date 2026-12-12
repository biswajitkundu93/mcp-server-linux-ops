# mcp-server-linux-ops

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A **guardrailed Model Context Protocol (MCP)** server for Linux server diagnostics, `systemd` service health checks, disk/memory telemetry, and Nginx/Docker inspection.

## ✨ Features
- **Strict Allowlist:** Only read-only diagnostic commands are permitted—no arbitrary shell execution.
- **Service Health:** Inspect `systemd` unit states and recent `journalctl` error lines.
- **Resource Telemetry:** Check disk usage (`df`), memory (`free`), and system load averages.
- **Audit Logging:** Every tool invocation is structured for compliance and ops traceability.

## 🚀 Quick Start

```bash
pip install mcp
python server.py
```

## 🛠️ Available Tools
| Tool | Description |
| :--- | :--- |
| `get_system_health` | Returns CPU load, memory usage, and disk utilization. |
| `check_systemd_service` | Checks the active/enabled status of an allowlisted `systemd` service. |
| `tail_service_logs` | Fetches the last N lines of `journalctl` logs for a given unit. |

## 📄 License
MIT © [Biswajit Kundu](https://biswajitkundu.com)
