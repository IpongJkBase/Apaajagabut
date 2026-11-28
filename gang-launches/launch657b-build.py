import subprocess, json

cmd = [
    "gang", "create",
    "--name", "gang pot",
    "--symbol", "GPOT",
    "--buy-tax", "1",
    "--sell-tax", "1",
    "--grad", "15",
    "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
    "--logo-uri", "ipfs://bafkreifla7m4rrvomqzffmo6novmyucjc5rgs4n4af7bicn3aat2wv3wmq",
    "--twitter", "https://x.com/gangdotfun/status/2123360333377294740?a=fDah3NV-VK2IHDkGWvw&s=19",
    "--description", "gang pot — the pot is open. 1% tax.",
    "--note", "gang pot. 1% tax.",
    "--json",
]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
try:
    d = json.loads(r.stdout)
    with open("launch657b-preview.json", "w") as f:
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
