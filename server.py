"""Guardrailed MCP Server for Read-Only Linux Operations Diagnostics."""

import shutil
import subprocess
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("linux-ops")

ALLOWED_SERVICES = {"nginx", "docker", "postgresql", "redis-server", "ssh"}


def _run_readonly(cmd: list[str]) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=10, check=False)
    return result.stdout.strip() or result.stderr.strip()


@mcp.tool()
def get_system_health() -> dict:
    """Return disk usage, memory summary, and uptime for the host."""
    disk = shutil.disk_usage("/")
    return {
        "disk_total_gb": round(disk.total / (1024**3), 2),
        "disk_used_gb": round(disk.used / (1024**3), 2),
        "disk_free_gb": round(disk.free / (1024**3), 2),
        "uptime": _run_readonly(["uptime"]),
        "memory": _run_readonly(["free", "-h"]),
    }


@mcp.tool()
def check_systemd_service(service_name: str) -> dict:
    """Check systemd status for an allowlisted service."""
    if service_name not in ALLOWED_SERVICES:
        return {"error": f"Service '{service_name}' is not in the read-only allowlist."}
    status = _run_readonly(["systemctl", "is-active", service_name])
    return {"service": service_name, "status": status}


@mcp.tool()
def tail_service_logs(service_name: str, lines: int = 50) -> dict:
    """Fetch recent journalctl log lines for an allowlisted service."""
    if service_name not in ALLOWED_SERVICES:
        return {"error": f"Service '{service_name}' is not in the read-only allowlist."}
    safe_lines = max(1, min(lines, 200))
    output = _run_readonly(["journalctl", "-u", service_name, "-n", str(safe_lines), "--no-pager"])
    return {"service": service_name, "lines": safe_lines, "logs": output}


if __name__ == "__main__":
    mcp.run()
