#!/bin/sh
# End-to-end: real brain (fake provider) + hypernous-client in background mode + FixtureApp.
# Types "Jev" into FixtureApp's search field and presses Search through the
# brain's command path, then reads the result back over AX. Injects input
# only into FixtureApp; never moves the real pointer.
#
#   PYTHON=/path/to/venv/python app/scripts/e2e_background.sh
#
# Needs: Python with the brain's deps (websockets, pillow), a debug build
# (swift build --product hypernous-client) and build/FixtureApp.app (scripts/bundle.sh).
set -eu
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
APP="$ROOT/app"
PY="${PYTHON:-$ROOT/.venv/bin/python}"
HYPERNOUS_CLIENT="${HYPERNOUS_CLIENT:-$APP/.build/debug/hypernous-client}"
LOG="${E2E_LOG:-$ROOT/.scratch/e2e}"
mkdir -p "$LOG"
cleanup() {
  [ -n "${CLIENTPID:-}" ] && kill "$CLIENTPID" 2>/dev/null || true
  [ -n "${BRAINPID:-}" ] && kill "$BRAINPID" 2>/dev/null || true
  pkill -x FixtureApp 2>/dev/null || true
}
trap cleanup EXIT INT TERM

echo "== brain: hypernous serve --provider fake:scripted --decider local"
PYTHONPATH="$ROOT/src" "$PY" -c 'import sys; from hypernous.cli import main; sys.exit(main())' \
  serve --port 8765 --provider fake:scripted --decider local >"$LOG/brain.log" 2>&1 &
BRAINPID=$!
sleep 2

echo "== FixtureApp (background during test)"
pkill -x FixtureApp 2>/dev/null || true
# On some macOS versions SwiftUI exposes controls only after first activation.
if [ "${E2E_WARM_FIXTURE:-0}" = 1 ]; then
  open -n "$APP/build/FixtureApp.app"
  sleep 2
  open -a Finder
else
  open -g -n "$APP/build/FixtureApp.app"
fi
sleep 2
FIELD="$("$HYPERNOUS_CLIENT" locate --app FixtureApp --id search-field --in-app-frame)"
BUTTON="$("$HYPERNOUS_CLIENT" locate --app FixtureApp --id search-button --in-app-frame)"
echo "   search-field at frame px $FIELD, search-button at $BUTTON"
FRONT_BEFORE="$(osascript -e 'tell application "System Events" to get name of first process whose frontmost is true')"

echo "== hypernous-client connect --mode background --target-app FixtureApp --capture app (Private mode)"
"$HYPERNOUS_CLIENT" connect --brain ws://127.0.0.1:8765 --mode background --target-app FixtureApp --capture app --confirm yes --once 40 \
  >"$LOG/hypernous-client.log" 2>&1 &
CLIENTPID=$!
sleep 4

echo "== frame guard: frames must show only FixtureApp"
SEND="$("$HYPERNOUS_CLIENT" locate --app FixtureApp --id send-button --in-app-frame)"
SIZE="$(osascript -e 'tell application "System Events" to tell process "FixtureApp" to get size of window "FixtureApp"')"
PYTHONPATH="$ROOT/src" "$PY" "$APP/scripts/frame_guard.py" --window-size "$SIZE" "$FIELD" "$BUTTON" "$SEND"

echo "== brain act (through the safety gate and computer.commands)"
"$PY" "$APP/scripts/brain_ctl.py" act "click $FIELD" 'type "Jev"' "click $BUTTON" | tee "$LOG/act.json"
sleep 1

FRONT_AFTER="$(osascript -e 'tell application "System Events" to get name of first process whose frontmost is true')"
VALUE="$("$HYPERNOUS_CLIENT" read --app FixtureApp --id search-field)"
RESULT="$("$HYPERNOUS_CLIENT" read --app FixtureApp --id result-label)"
echo "== client log"
grep -E "session.created|cmd |nack|error|safety" "$LOG/hypernous-client.log" || true
echo "== AX read-back: field=[$VALUE] result=[$RESULT]"
echo "== frontmost before=[$FRONT_BEFORE] after=[$FRONT_AFTER]"
if [ "$RESULT" = "Results for Jev" ] && [ "$FRONT_AFTER" != "FixtureApp" ]; then
  echo "PASS"
else
  echo "FAIL"
  exit 1
fi
