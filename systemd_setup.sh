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
Usage: $0 [command]

Commands:
  menu       Open the interactive menu (default)
  install    Install, enable, and start the systemd user service
  start      Start the service
  stop       Stop the service
  restart    Restart the service
  status     Show service status
  logs       Follow service journal logs
  file-logs  Follow logs/monitor.log
  linger     Enable user lingering for boot startup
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

clear_screen() {
    if [[ -t 1 ]] && command -v clear >/dev/null 2>&1; then
        clear
    fi
}

service_value() {
    local property="$1"
    local fallback="$2"

    if systemctl --user show-environment >/dev/null 2>&1; then
        systemctl --user show "$SERVICE_NAME.service" -p "$property" --value 2>/dev/null || echo "$fallback"
    else
        echo "systemd user unavailable"
    fi
}

service_summary() {
    local load_state active_state sub_state unit_enabled linger_state

    load_state="$(service_value LoadState "not-found")"
    active_state="$(service_value ActiveState "unknown")"
    sub_state="$(service_value SubState "unknown")"

    if systemctl --user show-environment >/dev/null 2>&1; then
        unit_enabled="$(systemctl --user is-enabled "$SERVICE_NAME.service" 2>/dev/null || true)"
    else
        unit_enabled="unknown"
    fi

    if command -v loginctl >/dev/null 2>&1; then
        linger_state="$(loginctl show-user "$USER" -p Linger --value 2>/dev/null || echo unknown)"
    else
        linger_state="unknown"
    fi

    cat <<EOF
Service:   $SERVICE_NAME.service
Loaded:    $load_state
Active:    $active_state ($sub_state)
Enabled:   ${unit_enabled:-unknown}
Boot mode: linger=${linger_state:-unknown}
Unit file: $UNIT_FILE
Python:    ${PYTHON_BIN:-not found}
Project:   $SCRIPT_DIR
EOF
}

pause() {
    echo ""
    read -r -p "Press Enter to continue..." _
}

confirm() {
    local prompt="$1"
    local reply

    read -r -p "$prompt [y/N]: " reply
    [[ "$reply" =~ ^[Yy]$ ]]
}

run_menu_action() {
    local label="$1"
    shift

    clear_screen
    echo "== $label =="
    echo ""
    set +e
    "$@"
    local rc=$?
    set -e
    echo ""
    if [[ $rc -eq 0 ]]; then
        echo "Done."
    else
        echo "Command exited with status $rc."
    fi
    pause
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

file_logs_service() {
    mkdir -p "$SCRIPT_DIR/logs"
    touch "$SCRIPT_DIR/logs/monitor.log"
    tail -f "$SCRIPT_DIR/logs/monitor.log"
}

uninstall_service() {
    require_systemd_user
    systemctl --user disable --now "$SERVICE_NAME.service" 2>/dev/null || true
    rm -f "$UNIT_FILE"
    systemctl --user daemon-reload
    echo "Removed $SERVICE_NAME.service"
}

interactive_menu() {
    while true; do
        clear_screen
        echo "CoinGlass Doc Monitor"
        echo "====================="
        echo ""
        service_summary
        echo ""
        echo "1) Install, enable, and start service"
        echo "2) Start service"
        echo "3) Stop service"
        echo "4) Restart service"
        echo "5) Show service status"
        echo "6) Follow systemd logs"
        echo "7) Follow logs/monitor.log"
        echo "8) Enable boot startup (loginctl linger)"
        echo "9) Uninstall service"
        echo "h) Help"
        echo "q) Quit"
        echo ""
        read -r -p "Choose an option: " choice

        case "$choice" in
            1) run_menu_action "Install Service" install_service ;;
            2) run_menu_action "Start Service" start_service ;;
            3) run_menu_action "Stop Service" stop_service ;;
            4) run_menu_action "Restart Service" restart_service ;;
            5) run_menu_action "Service Status" status_service ;;
            6) run_menu_action "Systemd Logs" logs_service ;;
            7) run_menu_action "File Logs" file_logs_service ;;
            8) run_menu_action "Enable Boot Startup" enable_linger ;;
            9)
                if confirm "Uninstall $SERVICE_NAME.service?"; then
                    run_menu_action "Uninstall Service" uninstall_service
                fi
                ;;
            h|H|help) run_menu_action "Help" usage ;;
            q|Q|quit|exit) exit 0 ;;
            *) echo "Unknown option: $choice"; pause ;;
        esac
    done
}

case "${1:-menu}" in
    menu) interactive_menu ;;
    install) install_service ;;
    start) start_service ;;
    stop) stop_service ;;
    restart) restart_service ;;
    status) status_service ;;
    logs) logs_service ;;
    file-logs) file_logs_service ;;
    linger) enable_linger ;;
    uninstall) uninstall_service ;;
    -h|--help|help) usage ;;
    *)
        usage
        exit 1
        ;;
esac
