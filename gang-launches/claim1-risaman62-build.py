import subprocess, json
cmd = ["gang", "creator-fee", "--token", "0xB691C1Fd76eF241C3245e4F1CBC526991724ABCD", "--claim", "--json"]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("claim1-risaman62-preview.json", "w") as f:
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
