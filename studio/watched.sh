#!/bin/bash
# bash studio/watched.sh DIR : how long people watch, from YouTube Analytics. The answer crosses the public log encrypted for a key
# made here, so give a private folder OUTSIDE the repository: DIR/key.json holds the numbers, which never belong in git.
R=repos/rimurukingdemon313/echoes-studio; [ -d "$1" ] || { echo "give a private folder"; exit 1; }
case "$(realpath "$1")" in "$(realpath "$(dirname "$0")/..")"*) echo "not inside the repository"; exit 1;; esac
K=$(realpath "$1")/key; umask 077; [ -e "$K.pem" ] && [ -e "$K.crt" ] || openssl req -x509 -newkey rsa:3072 -nodes -keyout "$K.pem" -out "$K.crt" -days 400 -subj /CN=reader 2>/dev/null
python3 -c "import base64,json,sys;print(json.dumps({'ref':'main','inputs':{'reader':base64.b64encode(open(sys.argv[1],'rb').read()).decode()}}))" "$K.crt" | gh api -X POST $R/actions/workflows/watched.yml/dispatches --input -
sleep 10; ID=$(gh api "$R/actions/workflows/watched.yml/runs?per_page=1" --jq '.workflow_runs[0].id'); for i in $(seq 14); do [ "$(gh api $R/actions/runs/$ID --jq .status)" = completed ] && break; sleep 4; done
J=$(gh api $R/actions/runs/$ID/jobs --jq '.jobs[0].id'); gh api $R/actions/jobs/$J/logs | cut -c30- | grep -v "36;1m" > "$K.log"; grep -E "^answered|Error|##\[error" "$K.log" | cut -c1-900
grep "^SEALED" "$K.log" | cut -d' ' -f2 | tr -d '\r\n' | base64 -d | openssl cms -decrypt -inform DER -inkey "$K.pem" -recip "$K.crt" > "$K.json" && ls -la "$K.json"
