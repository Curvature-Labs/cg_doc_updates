#!/bin/bash
# CoinGlass Doc Monitor - Cron Setup Script
# This script sets up a daily cron job to run the documentation monitor

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MONITOR_SCRIPT="$SCRIPT_DIR/monitor.py"
LOG_FILE="$SCRIPT_DIR/logs/cron.log"

# Cron job entry - runs daily at 8:00 AM UTC
PYTHON_BIN="$SCRIPT_DIR/.venv/bin/python3"
CRON_ENTRY="0 8 * * * $PYTHON_BIN $MONITOR_SCRIPT --check >> $LOG_FILE 2>&1"

# Check if cron job already exists
if crontab -l 2>/dev/null | grep -q "monitor.py"; then
    echo "Cron job already exists. Current crontab:"
    crontab -l | grep "monitor.py"
    echo ""
    read -p "Do you want to replace it? (y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Aborted."
        exit 0
    fi
    # Remove existing entry
    crontab -l 2>/dev/null | grep -v "monitor.py" | crontab -
fi

# Add the cron job
(crontab -l 2>/dev/null; echo "$CRON_ENTRY") | crontab -

echo "Cron job installed successfully!"
echo "Schedule: Daily at 8:00 AM UTC"
echo "Command: python3 $MONITOR_SCRIPT --check"
echo ""
echo "To verify, run: crontab -l"
echo "To remove, run: crontab -l | grep -v 'monitor.py' | crontab -"
