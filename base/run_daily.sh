#!/bin/bash
# Run the daily OMM download and append its output to a log file.
# Launched by Windows Task Scheduler through wsl.exe.

REPO="$HOME/collision-avoidance-ops"
LOG_DIR="$HOME/data/two-days-ahead/logs"

mkdir -p "$LOG_DIR"

{
    echo "--- run at $(date -u '+%F %T') UTC"
    echo "windows utc: $(powershell.exe -NoProfile -Command "(Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')" | tr -d '\r')"
    "$REPO/.venv/bin/python" "$REPO/base/download_omm.py"
    status=$?
    echo "exit code: $status"
} >> "$LOG_DIR/download.log" 2>&1

exit $status
