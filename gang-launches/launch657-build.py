import subprocess, json

cmd = [
    "gang", "create",
    "--name", "SYUYUNAI",
    "--symbol", "SYUYUNAI",
    "--buy-tax", "2",
    "--sell-tax", "2",
    "--grad", "15",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--logo-uri", "ipfs://bafkreie6au6dt7lhsfiecjgzs7zhf2h46ong3uufxyykhtgsgbi4wlkr34",
    "--description", "SYUYUNAI — the friendly agent with the golden spark. 2% tax.",
    "--note", "SYUYUNAI. 2% tax.",
    "--json",
]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch657-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("success:", d.get("success"))
    print("name:", dd.get("name"))
    print("symbol:", dd.get("symbol"))
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenIfNext:", dd.get("tokenIfNext"))
    print("error:", d.get("error"))
except Exception as e:
    print("PARSE_FAIL:", e)
    print((r.stdout + r.stderr)[:1500])
