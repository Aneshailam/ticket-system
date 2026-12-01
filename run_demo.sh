#!/usr/bin/env bash
# Generates the test evidence in tests_evidence/ (server must NOT already be running).
set -u
cd "$(dirname "$0")"
E=tests_evidence; mkdir -p $E; : > $E/evidence.md
U=http://127.0.0.1:8000
call() { # title, method, path, [json]
  local title="$1" m="$2" p="$3" d="${4:-}"
  { echo "### $title"; echo '```'; echo "$m $p"; [ -n "$d" ] && echo "Body: $d"
    if [ -n "$d" ]; then out=$(curl -s -w '\nHTTP %{http_code}' -X $m "$U$p" -H 'Content-Type: application/json' -d "$d")
    else out=$(curl -s -w '\nHTTP %{http_code}' -X $m "$U$p"); fi
    echo "$out" | python3 -c "import sys,json
t=sys.stdin.read().rsplit('\nHTTP ',1)
try: print(json.dumps(json.loads(t[0]),indent=2))
except Exception: print(t[0])
print('HTTP status:',t[1].strip())"
    echo '```'; echo; } >> $E/evidence.md
}
start() { python -m uvicorn app.main:app --port 8000 >/dev/null 2>&1 & PID=$!; sleep 2; }
stop() { kill $PID; wait $PID 2>/dev/null; }

start
call "1. Health check" GET /health
call "2a. Create ticket (High)" POST /tickets '{"customer_name":"Anita Kumar","email":"anita@example.com","subject":"Unable to log in","description":"Password reset link is not working.","priority":"High"}'
call "2b. Create ticket (Medium)" POST /tickets '{"customer_name":"Ravi Shankar","email":"ravi@example.com","subject":"Invoice amount incorrect","description":"October invoice shows a duplicate charge.","priority":"Medium"}'
call "2c. Create ticket (Low)" POST /tickets '{"customer_name":"Meena Iyer","email":"meena@example.com","subject":"Change profile photo","description":"Profile photo upload button is greyed out.","priority":"Low"}'
call "3a. List all tickets" GET /tickets
call "3b. Get one ticket by ID" GET /tickets/TCK-1001
call "4a. Update status to In Progress" PATCH /tickets/TCK-1002 '{"status":"In Progress"}'
call "4b. Update priority to High" PATCH /tickets/TCK-1003 '{"priority":"High"}'
call "4c. Update status to Resolved" PATCH /tickets/TCK-1003 '{"status":"Resolved"}'
call "5a. Filter by status=In Progress" GET "/tickets?status=In%20Progress"
call "5b. Filter by priority=High" GET "/tickets?priority=High"
call "5c. Search by email" GET "/tickets?email=anita@example.com"
call "5d. Search by ticket ID" GET "/tickets?ticket_id=TCK-1002"
call "6. Summary report" GET /reports/summary
call "7a. INVALID: bad email" POST /tickets '{"customer_name":"Test","email":"not-an-email","subject":"x","description":"y","priority":"High"}'
call "7b. INVALID: priority 'Urgent'" POST /tickets '{"customer_name":"Test","email":"t@example.com","subject":"x","description":"y","priority":"Urgent"}'
call "7c. INVALID: missing fields" POST /tickets '{"subject":"only subject"}'
call "7d. INVALID: status 'Closed'" PATCH /tickets/TCK-1001 '{"status":"Closed"}'
call "7e. NOT FOUND: unknown ticket" GET /tickets/TCK-9999
stop
echo "### 8. Server stopped and restarted... (persistence check)" >> $E/evidence.md; echo >> $E/evidence.md
start
call "8a. List tickets after restart" GET /tickets
call "8b. Summary after restart" GET /reports/summary
stop
echo "Evidence written to $E/evidence.md"
