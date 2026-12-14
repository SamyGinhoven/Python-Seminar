#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

case "${1:-01}" in
    01) exercise=01-karel-the-robot ;;
    05) exercise=05-karel-the-robot ;;
    *)
        echo "Usage: bash .devcontainer/launch-karel.sh [01|05]" >&2
        exit 2
        ;;
esac
runner="$exercise/run_world.py"

# Wait for the desktop feature before opening Karel's Tkinter window.
export DISPLAY=:1
for _ in {1..30}; do
    if xdpyinfo -display "$DISPLAY" >/dev/null 2>&1; then
        break
    fi
    sleep 1
done

if ! xdpyinfo -display "$DISPLAY" >/dev/null 2>&1; then
    echo "Karel desktop did not start. Reconnect and run the task again." >&2
    exit 1
fi

if pgrep -f "[p]ython3 $exercise/run_world[.]py" >/dev/null; then
    echo "Karel is already running for exercise ${1:-01}."
else
    nohup /usr/bin/python3 "$runner" \
        >"/tmp/python-seminar-$exercise.log" 2>&1 </dev/null &
fi
