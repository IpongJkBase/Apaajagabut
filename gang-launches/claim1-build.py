import subprocess, json
cmd = ["gang", "creator-fee", "--token", "0x069d46Fc6C36E1311d5c27778266E807c699aBCD", "--claim", "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("claim1-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("step:", dd.get("step"))
    print("error:", d.get("error"))
    print(json.dumps(dd, indent=1)[:1200])
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
