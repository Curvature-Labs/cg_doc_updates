#!/usr/bin/env bash
set -euo pipefail

# CoinGlass Doc Monitor - systemd user service manager

SERVICE_NAME="coinglass-doc-monitor"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MONITOR_SCRIPT="$SCRIPT_DIR/monitor.py"
UNIT_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"
UNIT_FILE="$UNIT_DIR/$SERVICE_NAME.service"

if [[ -x "$SCRIPT_DIR/.venv/bin/python3" ]]; then
    PYTHON_BIN="$SCRIPT_DIR/.venv/bin/python3"
else
    PYTHON_BIN="$(command -v python3 || true)"
fi

usage() {
    cat <<EOF
Usage: $0 <command>

Commands:
  install    Install, enable, and start the systemd user service
  start      Start the service
  stop       Stop the service
  restart    Restart the service
  status     Show service status
  logs       Follow service journal logs
  uninstall  Stop, disable, and remove the service file

Service: $SERVICE_NAME.service
EOF
}

require_python() {
    if [[ -z "${PYTHON_BIN:-}" ]]; then
        echo "python3 not found. Install Python 3 or create .venv first."
        exit 1
    fi
}

require_systemd_user() {
    if ! command -v systemctl >/dev/null 2>&1; then
        echo "systemctl not found. This machine does not appear to use systemd."
        exit 1
    fi

    if ! systemctl --user show-environment >/dev/null 2>&1; then
        echo "systemd user session is not available."
        echo "Try logging in normally with a user session, or use a system-level unit instead."
        exit 1
    fi
}

write_unit() {
    mkdir -p "$UNIT_DIR" "$SCRIPT_DIR/logs"

    cat > "$UNIT_FILE" <<EOF
[Unit]
Description=CoinGlass API Documentation Monitor
Documentation=https://docs.coinglass.com
Wants=network-online.target
After=network-online.target

[Service]
Type=simple
WorkingDirectory=$SCRIPT_DIR
ExecStart=$PYTHON_BIN $MONITOR_SCRIPT --watch
Restart=always
RestartSec=30
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=default.target
EOF
}

enable_linger() {
    if ! command -v loginctl >/dev/null 2>&1; then
        echo "loginctl not found; service will start when the user systemd session starts."
        return
    fi

    if loginctl show-user "$USER" -p Linger 2>/dev/null | grep -q "Linger=yes"; then
        echo "User lingering already enabled for $USER"
        return
    fi

    if loginctl enable-linger "$USER" 2>/dev/null; then
        echo "Enabled user lingering for $USER; service can start at boot without an interactive login."
    else
        echo "Could not enable user lingering automatically."
        echo "Run this once if you want the user service to start at boot before login:"
        echo "  loginctl enable-linger $USER"
    fi
}

install_service() {
    require_python
    require_systemd_user
    write_unit
    systemctl --user daemon-reload
    systemctl --user enable --now "$SERVICE_NAME.service"
    enable_linger

    echo "Installed and started $SERVICE_NAME.service"
    echo "Status: $0 status"
    echo "Logs:   $0 logs"
}

start_service() {
    require_systemd_user
    systemctl --user start "$SERVICE_NAME.service"
}

stop_service() {
    require_systemd_user
    systemctl --user stop "$SERVICE_NAME.service"
}

restart_service() {
    require_systemd_user
    systemctl --user restart "$SERVICE_NAME.service"
}

status_service() {
    require_systemd_user
    systemctl --user status "$SERVICE_NAME.service"
}

logs_service() {
    require_systemd_user
    journalctl --user -u "$SERVICE_NAME.service" -f
}

uninstall_service() {
    require_systemd_user
    systemctl --user disable --now "$SERVICE_NAME.service" 2>/dev/null || true
    rm -f "$UNIT_FILE"
    systemctl --user daemon-reload
    echo "Removed $SERVICE_NAME.service"
}

case "${1:-install}" in
    install) install_service ;;
    start) start_service ;;
    stop) stop_service ;;
    restart) restart_service ;;
    status) status_service ;;
    logs) logs_service ;;
    uninstall) uninstall_service ;;
    -h|--help|help) usage ;;
    *)
        usage
        exit 1
        ;;
esac
