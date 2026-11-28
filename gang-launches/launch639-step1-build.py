import subprocess, json
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

# Convert BNB-denominated countdown amounts to GANG at the current ref-pool rate
w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
pair_abi = [
  {"constant":True,"inputs":[],"name":"getReserves","outputs":[{"name":"reserve0","type":"uint112"},{"name":"reserve1","type":"uint112"},{"name":"blockTimestampLast","type":"uint32"}],"type":"function"},
]
pair = w3.eth.contract(address=Web3.to_checksum_address("0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D"), abi=pair_abi)
r0, r1, _ = pair.functions.getReserves().call()
gang_res, wbnb_res = r0, r1  # token0=GANG, token1=WBNB (verified)
def bnb_to_gang(bnb):
    amt_in = int(bnb * 1e18)
    out = gang_res * amt_in // (wbnb_res + amt_in)
    return out / 1e18
min_buy = bnb_to_gang(0.1)
min_pot = bnb_to_gang(0.1)
max_payout = bnb_to_gang(0.1)
print("min_buy_gang:", min_buy)
print("min_pot_gang:", min_pot)
print("max_payout_gang:", max_payout)

cmd = ["gang", "create",
    "--name", "Capydotai",
    "--symbol", "CapyAI",
    "--description", "Capydotai - the chillest capybara on chain. 2% tax, GANG quote, countdown rewards live.",
    "--note", "Capydotai. 2% tax. Countdown rewards live. Chill with Capy.",
    "--logo-uri", "ipfs://bafkreiakaezjkaq265qpzd2l64fzsza2dsojmhcjewelnsomwsxhdecct4",
    "--buy-tax", "2",
    "--sell-tax", "2",
    "--grad", "15",
    "--quote", "0x0c6302401aa5325C2E36F170f52C00B1d220B405",
    "--ref-pool", "0x0bd5dEd695d61C2db15C703c345D57e039FD0b6D",
    "--website", "https://capy.ai/",
    "--twitter", "https://x.com/capydotai",
    "--countdown-reward",
    "--cd-max-payout", str(max_payout),
    "--cd-window", "60m",
    "--cd-max-round", "6h",
    "--cd-idle", "30d",
    "--cd-payout", "30",
    "--cd-last", "20",
    "--cd-dev", "0",
    "--cd-entries", "10",
    "--cd-min-buy", str(min_buy),
    "--cd-min-pot", str(min_pot),
    "--restart",
    "--json"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("STDOUT:", r.stdout)
print("STDERR:", r.stderr)
try:
    d = json.loads(r.stdout)
    with open("launch639-step1-preview.json", "w") as f:
        json.dump(d, f, indent=2)
    dd = d.get("data", d)
    print("requestId:", dd.get("requestId"))
    print("expiresAt:", dd.get("expiresAt"))
    print("tokenWillBe:", dd.get("tokenWillBe"))
    print("symbol_echo:", dd.get("symbol"))
    print("step:", dd.get("step"))
    print("module:", dd.get("countdownModule") or dd.get("module") or dd.get("recipient"))
    cd = dd.get("countdown", {}).get("rules", {})
    print("cd_rules:", cd)
except Exception as e:
    print("parse error:", e)
